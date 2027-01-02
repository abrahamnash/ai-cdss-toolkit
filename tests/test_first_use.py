"""A newcomer's first five minutes, and the connection to a hospital record. Each test is a snag someone hit."""
import json, pathlib, shutil, subprocess, sys, threading, tomllib, urllib.request
import pytest
from cdss.__main__ import main
from cdss.starter import atlas, find, finished
from scaffolds import project

ROOT = pathlib.Path(__file__).resolve().parents[1]; A = {r["id"]: r for r in atlas()}

def test_new_uses_the_finished_settings(tmp_path):
    for i in ("cardio-176", "infect-027"): c = json.loads((project.make(A[i], tmp_path / i) / "config.json").read_text()); assert c["never_if"] and c["moment"]["where"] and all(f["unit"] or f["name"].startswith("number") for f in c["facts"])
    assert len(finished()) == 10 and finished() <= set(A)

def test_no_option_or_fact_is_cut():
    for r in atlas(): c = project.config(r, r["scaffold"]); assert len(c["options"]) >= len({o.strip().rstrip(".").lower() for o in r["options"].split("/") if o.strip()}) and len(c["facts"]) >= len({f.strip().rstrip(".") for f in r["facts"].split(";") if f.strip()})

def test_all_four_options_reach_the_screen(tmp_path):
    to = project.make(A["cardio-003"], tmp_path / "t"); project.run(to); d = json.loads((to / "results/screen.html").read_text().split("const D=")[1].split(",$=i=>")[0].replace("<\\/", "</")); assert set(d["people"][0]["answer"]["options"]) | set(d["people"][0]["answer"].get("ruled_out", [])) == {"Cardiovert now", "Image left atrium then cardiovert", "Anticoagulate three weeks first", "Rate control only"}
    assert d["placeholder"] and all(f["scale"] == "made up, 0 to 10" for f in d["facts"])

def test_find_lists_what_people_then_use(): ids = [r["id"] for r in find("cardioversion")]; assert {"cardio-003", "cardio-176", "cardio-413"} <= set(ids[:5])

def test_tools_are_made_outside_the_toolkit(monkeypatch, tmp_path):
    monkeypatch.chdir(ROOT); assert (project.place("x").resolve().parent == ROOT.parent / "my-tools") == (ROOT / ".git").exists(); assert project.toolkit(ROOT / "a") == (ROOT / ".git").exists(); monkeypatch.chdir(tmp_path); assert project.place("x").resolve() == tmp_path / "x"

def test_the_first_commands_from_start_to_finish(monkeypatch, tmp_path, capsys):
    monkeypatch.chdir(tmp_path); assert main(["find", "cardioversion"]) == 0; assert main(["new", "emerge-092"]) == 0; said = capsys.readouterr().out; assert "python -m cdss train emerge-092 --data yours.csv" in said and "Warning" not in said
    (tmp_path / "emerge-092/data/private").mkdir(); shutil.copy(tmp_path / "emerge-092/data/example.csv", tmp_path / "emerge-092/data/private/yours.csv"); assert main(["train", "emerge-092", "--data", "yours.csv"]) == 0; assert "NOT READY" not in capsys.readouterr().out.upper().split("THE TESTS")[0]
    assert main(["drift", "emerge-092", "--data", "yours.csv"]) == 0 and "look like those it learned from" in capsys.readouterr().out
    assert main(["train", "emerge-092", "--data", "missing.csv"]) == 1 and "data/private" in capsys.readouterr().out; assert main(["train", "nowhere"]) == 1 and "Make one first" in capsys.readouterr().out; assert main(["new", "nope-1"]) == 1

def test_drift_is_noticed(tmp_path):
    to = project.make(A["cardio-176"], tmp_path / "t"); c = json.loads((to / "config.json").read_text()); c["made_up"]["people"] = 1500; (to / "config.json").write_text(json.dumps(c)); project.refresh(to); project.run(to); R = project.read_table(to / "data/example.csv")[:400]
    for r in R: r["age"] = min(110, r["age"] + 25)
    project.write_table(R, tmp_path / "new.csv"); assert "changed since it learned: age" in project.drift(to, tmp_path / "new.csv")

def test_the_test_tools_come_with_the_extra(): p = tomllib.loads((ROOT / "pyproject.toml").read_text()); assert "pytest" in p["project"]["optional-dependencies"]["test"] and "showcase.json" in p["tool"]["setuptools"]["package-data"]["scaffolds"]
def test_the_full_set_runs_on_github(): w = (ROOT / ".github/workflows/check.yml").read_text(); assert '-m "slow or not slow"' in w and '".[test]"' in w

def test_the_dose_tool_answers_a_hospital_record(tmp_path):
    """Found by the sources builder: it crashed, because a record never says 'setting' and 'past' by those names."""
    to = project.make(A["endocr-283"], tmp_path / "t"); c = json.loads((to / "config.json").read_text()); [f.update(fhir=f"f{i}") for i, f in enumerate(c["facts"])]; c.update(reading_fhir="glucose", setting_fhir="step"); (to / "config.json").write_text(json.dumps(c)); project.run(to); h = project.serve(to, 0); threading.Thread(target=h.serve_forever, daemon=True).start(); base = f"http://127.0.0.1:{h.server_port}"
    obs = lambda code, v, unit="", day=1: {"resource": {"resourceType": "Observation", "status": "final", "code": {"coding": [{"code": code}]}, "valueQuantity": {"value": v, "unit": unit}, "effectiveDateTime": f"2027-01-{day:02d}"}}
    try:
        s = json.load(urllib.request.urlopen(base + "/cds-services"))["services"][0]; assert "glucose" in s["prefetch"]["facts"] and "step" in s["prefetch"]["facts"]
        ask = lambda E: json.load(urllib.request.urlopen(urllib.request.Request(f"{base}/cds-services/{s['id']}", json.dumps({"prefetch": {"facts": {"entry": E}}}).encode(), {"Content-Type": "application/json"})))["cards"][0]
        body = [obs("f0", 80, "mL/min"), obs("f1", 80, "kg"), obs("f2", 10, "years")]; assert "What step" in ask(body)["summary"]
        low = ask(body + [obs("step", 3), obs("glucose", 120, "mg/dL", 2), obs("glucose", 60, "mg/dL", 3)]); assert "Go down one step" in low["summary"] and low["indicator"] == "warning"; assert "Too little is known" in ask(body + [obs("step", 3), obs("glucose", 6.6, "mmol/L", 2)])["summary"]       # a reading in another unit is left out, never guessed
    finally: h.shutdown()

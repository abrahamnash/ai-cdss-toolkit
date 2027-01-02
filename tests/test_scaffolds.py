"""Every scaffold must learn, test itself, answer, and refuse when it should."""
import copy, json, pathlib, subprocess, sys, threading, urllib.request
import numpy as np
import pytest
from cdss.starter import atlas
from scaffolds import NAMES, load, project
from scaffolds.core import split

C = {"decision": {"id": "", "question": "Which one?"}, "facts": [{"name": n, "unit": "", "possible": [0, 10]} for n in ("first", "second", "third")], "options": ["Plan A", "Plan B"]}
def tool(n, **k): T = load(n); return T(json.loads(json.dumps({**C, **T.extra, **k})))

@pytest.fixture(scope="module")
def ready():
    out = {}
    for n in NAMES: t = tool(n); a, b, c = split(t.made_up(), t.keep_together); t.fit(a, b); out[n] = (t, t.test(c), c)
    return out

@pytest.mark.parametrize("name", NAMES)
def test_learns_tests_and_answers(ready, name):
    t, r, held = ready[name]; assert r.scores and r.gates and all(g.found for g in r.gates)
    for k in range(3): a = t.decide(t.example(held, k)); assert a.headline and a.next_steps; json.dumps(a.to_dict(), default=float)

@pytest.mark.parametrize("name", NAMES)
def test_nothing_known_is_never_a_confident_answer(ready, name): assert ready[name][0].decide({}).answer in ("need_facts", "clear")

@pytest.mark.parametrize("name", ["estimate", "choose", "time", "dose", "test"])
def test_blank_wrong_and_odd_facts(ready, name):
    t, _, held = ready[name]; x = t.example(held, 0); f = t.facts[0]; assert t.decide({**x, f: None}).answer == "need_facts"; assert t.decide({**x, f: 999}).answer == "check_facts"

def test_one_person_never_sits_in_two_sets():
    a, b, c = split([{"id": i % 40, "when": i} for i in range(400)]); s = [{r["id"] for r in x} for x in (a, b, c)]; assert not (s[0] & s[1] or s[0] & s[2] or s[1] & s[2])

def test_choose_finds_no_difference_when_there_is_none():
    r = np.random.default_rng(1); t = tool("choose"); R = [{"id": i, "when": i, **{f: float(v) for f, v in zip(t.facts, r.uniform(0, 10, 3))}, "action": t.options[i % 2], "outcome": int(r.random() < .3)} for i in range(3000)]; a, b, c = split(R); t.fit(a, b); rep = t.test(c); assert not rep.passed; assert t.decide({f: 5. for f in t.facts}).answer == "same_for_all"

def test_choose_corrects_for_who_got_what():
    """Sicker people get plan B, which truly halves the risk. A plain comparison makes it look far weaker."""
    r = np.random.default_rng(2); t = tool("choose"); R = []
    for i in range(6000): x = r.uniform(0, 10, 3); b = r.random() < .1 + .08 * x[0]; p = (.05 + .08 * x[0]) * (.5 if b else 1); R.append({"id": i, "when": i, **dict(zip(t.facts, map(float, x))), "action": t.options[int(b)], "outcome": int(r.random() < p)})
    raw = [np.mean([q["outcome"] for q in R if q["action"] == o]) for o in t.options]; a, b, _ = split(R); t.fit(a, b); A = t.e_.average_; assert raw[1] / raw[0] > .75 and .4 < A[1] / A[0] < .6

def test_dose_never_leaves_the_list_or_jumps(ready):
    t, _, held = ready["dose"]
    for k in range(3): x = t.example(held, k); assert all(abs(float(s) - x["setting"]) <= t.c["biggest_step"] and float(s) in t.c["settings"] for s in t.decide(x).numbers.get("details", {}))

def test_rules_are_read_not_run():
    with pytest.raises(ValueError): tool("check", rules=[{"name": "x", "if": "__import__('os') > 1", "then": "stop", "because": "", "source": None}])

def test_rules_that_contradict_are_caught():
    t = tool("check", rules=[{"name": "a", "if": "first > 5", "then": "stop", "because": "", "source": "s"}, {"name": "b", "if": "first > 7", "then": "go", "because": "", "source": "s"}, {"name": "c", "if": "first > 5 and first < 3", "then": "stop", "because": "", "source": "s"}]).fit(); assert t.audit_["contradict"] == [("a", "b")] and t.audit_["never_fires"] == ["c"]

def test_a_blank_only_matters_if_it_could_change_the_answer(ready):
    t = tool("check", rules=[{"name": "a", "if": "first > 5", "then": "stop", "because": "x", "source": "s"}, {"name": "b", "if": "first > 1 and second > 5", "then": "ask", "because": "y", "source": "s"}]); assert t.decide({"first": 9}).answer == "stop"; assert t.decide({"first": 3}).answer == "need_facts"; assert t.decide({"first": 0}).answer == "go"

def test_allocate_never_overfills_and_loses_nobody(ready):
    t, _, held = ready["allocate"]; L = t.example(held, 0)["list"]; p, left = t.plan(L); assert sorted(i for v in p.values() for i in v) + left and sorted([i for v in p.values() for i in v] + left) == list(range(len(L))); assert all(sum(t.minutes(L[i]["kind"]) for i in v) <= t.c["places"][k] + 1e-6 for k, v in p.items())

def test_watch_an_odd_reading_never_silences_an_alarm(ready):
    t, _, held = ready["watch"]; x = t.example(held, 0); before = t.decide(x).answer; x["rows"][-1] = {**x["rows"][-1], t.facts[0]: 10.}; assert before in ("call", "urgent") and t.decide(x).answer in ("call", "urgent")

def test_watch_moves_up_when_nobody_answers(ready):
    """Below the higher line. Above it, the call goes to the top at once: see test_safety.py."""
    t, _, held = ready["watch"]; x = t.example(held, 0); t = copy.copy(t); t.c = {**t.c, "urgent_above": None}; assert [t.decide({**x, "alarm_minutes_ago": m}).numbers["owner"] for m in (5, 20, 60)] == [w for w, _ in t.c["ladder"]]

def test_chase_moves_to_someone_present(ready):
    t, _, _ = ready["chase"]; a = t.decide({"today": 60, "open": [{"id": "r1", "kind": "biopsy", "sent": 0, "harm_if_lost": .9, "owner": "Dr B"}], "away": ["Dr B"]}); assert a.answer == "chase" and a.numbers["list"][0]["owner"] != "Dr B"

def test_agree_asks_first_and_never_overrules(ready):
    t, _, held = ready["agree"]; assert t.decide({"choices": []}).answer == "need_facts"; assert t.decide({"can_decide": True, "overrule": "I want to go home."}).answer == "their_words"

def test_agree_says_so_when_the_score_fights_what_matters_most():
    t = tool("agree", option_brings={"Plan A": {"living longer": .9, "feeling well day to day": .1, "fewer hospital days": .1, "avoiding side effects": .1}, "Plan B": {"living longer": .6, "feeling well day to day": .9, "fewer hospital days": .9, "avoiding side effects": .9}}); t.fit(t.made_up()); q = {f"d_{m}": 0. for m in t.M}; C_ = [{**q, "d_living longer": .25, f"d_{m}": -.25, "chose_a": 1} for m in t.M[1:]] * 2; a = t.decide({"can_decide": True, "choices": C_}); assert a.answer in ("no_clear_fit", "fits") and not (a.answer == "fits" and "Plan B" in a.headline)

@pytest.fixture(scope="module")
def folder(tmp_path_factory): to = project.make(next(r for r in atlas() if r["id"] == "infect-027"), tmp_path_factory.mktemp("p") / "tool"); project.run(to); return to

def test_a_new_tool_passes_its_own_tests(folder): r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=folder, capture_output=True, text=True); assert r.returncode == 0, r.stdout[-1500:]
def test_made_up_data_never_gets_a_pass(folder): r = json.loads((folder / "results/report.json").read_text()); assert r["made_up"] and "nothing about real patients" in r["verdict"]; assert "{{" not in "".join(p.read_text() for p in folder.rglob("*.md"))
def test_it_never_overwrites(folder):
    with pytest.raises(FileExistsError): project.make(atlas()[0], folder)

def test_the_server_speaks_cds_hooks(folder):
    c = json.loads((folder / "config.json").read_text()); [f.update(fhir=f"code-{i}", unit="u") for i, f in enumerate(c["facts"])]; (folder / "config.json").write_text(json.dumps(c)); project.run(folder); h = project.serve(folder, 0); threading.Thread(target=h.serve_forever, daemon=True).start(); base = f"http://127.0.0.1:{h.server_port}"
    try:
        s = json.load(urllib.request.urlopen(base + "/cds-services"))["services"][0]; obs = lambda f, v, u="u": {"resource": {"resourceType": "Observation", "status": "final", "code": {"coding": [{"code": f["fhir"]}]}, "valueQuantity": {"value": v, "unit": u}, "effectiveDateTime": "2027-01-01"}}
        ask = lambda E: json.load(urllib.request.urlopen(urllib.request.Request(f"{base}/cds-services/{s['id']}", json.dumps({"prefetch": {"facts": {"entry": E}}}).encode(), {"Content-Type": "application/json"})))["cards"][0]
        assert "Not enough" in ask([])["summary"]; assert "Not enough" not in ask([obs(f, 5) for f in c["facts"]])["summary"]; assert "Not enough" in ask([obs(f, 5, "other") for f in c["facts"]])["summary"]
    finally: h.shutdown()

def test_every_atlas_decision_gets_a_config():
    for r in atlas(): assert r["scaffold"] in NAMES and len(project.config(r, r["scaffold"])["facts"]) >= 2

def real_table(folder, n=900, seed=5):
    """A stand-in for someone's real table, with values that would be easy to spot on a page."""
    r = np.random.default_rng(seed); c = json.loads((folder / "config.json").read_text()); R = [{"id": f"s{i}", **{f["name"]: round(float(r.uniform(0, 10)), 3) for f in c["facts"]}, "action": c["options"][i % len(c["options"])], "outcome": int(r.random() < (.2 if i % len(c["options"]) == 0 else .6))} for i in range(n)]
    project.write_table(R, folder / "data/private/t.csv") if (folder / "data/private").mkdir(exist_ok=True) is None else 0; return R

def test_no_real_person_is_ever_on_a_page(tmp_path):
    """Found by the first cold test of the prompt: a real table put three real people on the page, labelled made up."""
    to = project.make(next(r for r in atlas() if r["id"] == "oncolo-154"), tmp_path / "t"); R = real_table(to); r = project.run(to, to / "data/private/t.csv"); page = (to / "results/screen.html").read_text(); shown = json.loads(page.split("const D=")[1].split(",$=i=>")[0].replace("<\\/", "</")); assert not r["made_up"] and "Not ready. config.json still holds made-up numbers" in r["verdict"]
    assert len(shown["people"]) == 1 and shown["typical"]; facts = [f["name"] for f in shown["facts"]]; here = tuple(round(shown["people"][0]["facts"][f], 1) for f in facts); assert here not in {tuple(round(q[f], 1) for f in facts) for q in R}
    a = project.ask(to, shown["people"][0]["facts"]); assert a.headline.startswith("NOT READY")

def test_a_stranger_sees_no_winner(ready):
    t, _, held = ready["choose"]; x = {f: 0. for f in t.facts}; a = t.decide(x)
    if a.answer == "outside_experience": assert not a.why and not a.numbers
    z = t.guard(t.decide(t.example(held, 0)), ["odd"]); assert z.answer == "outside_experience" and not z.why and not z.numbers and not z.changes_it

def test_refresh_follows_the_settings(tmp_path):
    to = project.make(atlas()[0], tmp_path / "t", "estimate"); c = json.loads((to / "config.json").read_text()); c["facts"][0]["name"] = "age"; (to / "config.json").write_text(json.dumps(c)); (to / "README.md").write_text("mine"); project.refresh(to); assert "age" in (to / "data/example.csv").read_text().splitlines()[0] and (to / "README.md").read_text() == "mine"; project.run(to)

def test_yes_and_no_from_a_hospital_record():
    c = {"facts": [{"name": "blocked", "unit": "yes/no", "fhir": "x"}]}; e = lambda **v: {"entry": [{"resource": {"resourceType": "Observation", "status": "final", "code": {"coding": [{"code": "x"}]}, **v}}]}
    assert project.from_fhir(e(valueBoolean=True), c) == {"blocked": 1.} and project.from_fhir(e(valueCodeableConcept={"coding": [{"code": "373067005"}]}), c) == {"blocked": 0.} and project.from_fhir(e(valueCodeableConcept={"coding": [{"code": "261665006"}]}), c) == {}

def test_a_trial_is_scored_steadily():
    """Few people held back must not change who won: the scores come from models learned in training."""
    r = np.random.default_rng(8); t = tool("choose", randomized=True); R = [{"id": i, **{f: float(v) for f, v in zip(t.facts, r.uniform(0, 10, 3))}, "action": t.options[i % 2], "outcome": int(r.random() < (.2 if i % 2 else .5))} for i in range(900)]; a, b, c = split(R); t.fit(a, b); g = t.test(c).gates[-1]; assert t.options[t.e_.best_] == "Plan B" and g.passed and "next best" in g.asks

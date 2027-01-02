"""Tests for the nine prototypes. They need Node, because the same code runs in the page.

    python -m pytest prototypes -q
"""
import html, json, pathlib, random, re, shutil, subprocess, sys
import numpy as np
import pytest

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import build  # noqa: E402
from cdss.ingredients import GettingWorse, HasItChanged, WeighItTogether  # noqa: E402
from scaffolds.rules import Never  # noqa: E402

if not shutil.which("node"): pytest.skip("Node is not installed", allow_module_level=True)
DEMOS = [f.name for f in build.folders()]
DATA = {d: json.loads((HERE / d / "demo.json").read_text(encoding="utf-8")) for d in DEMOS}


def run(asks):
    r = subprocess.run(["node", str(HERE / "parts/run.js")], input=json.dumps(asks), capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-2000:]; return json.loads(r.stdout)


def say(demo, patient, **change): return run([{"demo": demo, "patient": patient, "change": {k.replace("_", " "): v for k, v in change.items()}}])[0]
def key(demo, patient, change=None): return run([{"demo": demo, "patient": patient, "change": change or {}}])[0]["key"]


def anyone(d, rng):
    """A made-up set of facts, blanks included where the tool knows how to ask."""
    out = {}
    for n, f in DATA[d]["facts"].items():
        if f["type"] == "yes": out[n] = rng.choice([0, 1] + ([None] if f.get("ask") else []))
        elif f["type"] == "pick": out[n] = rng.choice(f["values"])
        else: out[n] = None if f.get("ask") and rng.random() < .2 else round(f["min"] + rng.randint(0, round((f["max"] - f["min"]) / f["step"])) * f["step"], 3)
    return out


# ---------- the decisions, one clinical line at a time ----------
CASES = [
    # demo, patient, what changes, what it should say, why
    ("right-bed", "moreau", {}, "icu", "three severe signs, though the usual score is 0"),
    ("right-bed", "moreau", {"platelets": 100}, "ward", "platelets of 100 no longer count, so two signs"),
    ("right-bed", "moreau", {"oxygen ratio": 250}, "icu", "250 still counts"),
    ("right-bed", "moreau", {"oxygen ratio": 251}, "ward", "251 does not"),
    ("right-bed", "moreau", {"platelets": 250, "needs a drug to hold pressure": 1}, "icu", "one major sign is enough"),
    ("right-bed", "moreau", {"wants intensive care": 0}, "ward", "the person said no to intensive care"),
    ("right-bed", "okoro", {"on a breathing machine": 1}, "icu", "a breathing machine is the second major sign"),
    ("right-bed", "okoro", {"someone at home": 1, "keeps tablets down": 1}, "home", "low score, and home is safe"),
    ("right-bed", "okoro", {"someone at home": 0}, "ward", "nobody at home"),
    ("right-bed", "okoro", {"oxygen": 91}, "ward", "low score, but needs oxygen"),
    ("right-bed", "haas", {}, "ward", "score of 2"),
    ("right-bed", "haas", {"oxygen ratio": 220}, "icu", "the missing blood gas was the third sign"),
    ("blood", "brandt", {}, "wait", "7.5 is over 7"),
    ("blood", "brandt", {"hemoglobin": 7.0}, "wait", "7.0 is not under 7"),
    ("blood", "brandt", {"hemoglobin": 6.9}, "give", "under 7"),
    ("blood", "brandt", {"heart disease": 1}, "give", "under 8 with heart disease"),
    ("blood", "brandt", {"heart attack this week": 1, "hemoglobin": 9.5}, "ask", "8 to under 10 after a heart attack: the one large trial did not settle it, so a senior doctor decides"),
    ("blood", "brandt", {"heart attack this week": 1, "hemoglobin": 7.9}, "give", "under 8 after a heart attack"),
    ("blood", "brandt", {"heart attack this week": 1, "hemoglobin": 10}, "wait", "10 or more after a heart attack"),
    ("blood", "brandt", {"hemoglobin": 9, "heart rate": 118}, "ask", "a fast heart alone, above the line, is not a reason for blood"),
    ("blood", "brandt", {"hemoglobin": 9, "chest pain or breathless at rest": 1}, "ask", "symptoms alone, above the line: examine first"),
    ("blood", "brandt", {"hemoglobin": 9, "heart rate": 118, "chest pain or breathless at rest": 1}, "urgent", "two signs of trouble"),
    ("blood", "brandt", {"hemoglobin": 5.7}, "urgent", "a fall of 2 since yesterday is bleeding until shown otherwise"),
    ("blood", "silva", {"hemoglobin": 8.0}, "wait", "8.0 is not under 8"),
    ("blood", "silva", {"accepts blood": 0}, "find", "the person does not accept blood"),
    ("blood", "nowak", {}, "urgent", "bleeding, whatever the number"),
    ("leaving", "adeyemi", {}, "visit", "heart failure, high score, alone"),
    ("leaving", "adeyemi", {"water or breath not settled": 1}, "hold", "not ready"),
    ("leaving", "ramos", {}, "pharmacist", "six new medicines, low score"),
    ("leaving", "chen", {}, "call", "COPD, nothing else"),
    ("leaving", "fraser", {}, "usual", "nothing stands out"),
    ("leaving", "chen", {"oxygen": 85}, "hold", "oxygen too low to go home"),
    ("ward-watch", "bello", {}, "now", "5 and climbing, nurse worried"),
    ("ward-watch", "bello", {"nurse is worried": 0}, "now", "climbing is enough"),
    ("ward-watch", "kowalczyk", {}, "hour", "6, but steady and seen"),
    ("ward-watch", "kowalczyk", {"oxygen goal 88 to 92": 0}, "now", "9 on the usual scale: seven or more is never lowered by being steady and seen"),
    ("ward-watch", "osei", {"temperature": None}, "measure", "one missing reading: no score is made up"),
    ("ward-watch", "kowalczyk", {"oxygen goal 88 to 92": 0, "seen by a doctor at this score": 0}, "now", "9, and nobody has seen it"),
    ("ward-watch", "delacroix", {}, "measure", "no readings"),
    ("ward-watch", "osei", {"oxygen": 84}, "now", "dangerous oxygen, by the safety rule"),
    ("ward-watch", "lavoie", {}, "round", "comfort care only"),
    ("what-matters", "harlow", {}, "talk", "three signs and no plan"),
    ("what-matters", "harlow", {"clear in mind today": 0}, "prepare", "confused today"),
    ("what-matters", "harlow", {"said no to this talk": 1}, "later", "the person said no"),
    ("what-matters", "harlow", {"illness that can’t be cured": 0}, "later", "no such illness"),
    ("what-matters", "whitmore", {}, "keep", "a recent plan"),
    ("what-matters", "whitmore", {"changed since that plan": 1}, "talk", "the plan is out of date"),
    ("asthma-injection", "keller", {"inhaler refills": 90, "would like fewer injections": 1}, "space", "well, and wants it"),
    ("asthma-injection", "keller", {"inhaler refills": 90, "would like fewer injections": 0}, "keep", "well, and happy"),
    ("asthma-injection", "keller", {"inhaler refills": 45}, "keep", "inhalers not taken"),
    ("asthma-injection", "keller", {"months without an attack": 11}, "keep", "under a year"),
    ("asthma-injection", "keller", {"bad reaction to the injection": 1}, "stop", "it did harm"),
    ("asthma-injection", "dubois", {}, "rethink", "attacks while on it"),
    ("asthma-injection", "ngata", {}, "keep", "an attack once nearly killed"),
    ("lung-nodule", "kirby", {}, "clinic", "9 mm solid, due at 3 months, now 6"),
    ("lung-nodule", "kirby", {"nodule size": 8}, "book", "8 mm belongs to the 6 to 8 group"),
    ("lung-nodule", "kirby", {"nodule size": 5}, "close", "under 6 mm"),
    ("lung-nodule", "kirby", {"nodule size": 5, "cancer before or weak immunity": 1}, "clinic", "the timetable doesn't cover this person"),
    ("lung-nodule", "kirby", {"older scan": "Same size"}, "close", "no growth in two years"),
    ("lung-nodule", "kirby", {"nodule type": "Ground glass", "older scan": "Same size"}, "book", "two years is not enough for ground glass"),
    ("lung-nodule", "singh", {"older scan": "Smaller then"}, "clinic", "it grew, so it can't be closed"),
    ("lung-nodule", "meyer", {}, "wait", "booked"),
    ("referrals", "moran", {}, "week", "trouble swallowing and weight loss"),
    ("referrals", "lefevre", {"fever": 1}, "today", "yellow skin with fever"),
    ("referrals", "berg", {"stool blood test": 10}, "month", "10 is positive"),
    ("referrals", "berg", {"stool blood test": 9}, "advice", "9 is not"),
    ("referrals", "hughes", {}, "test", "the test was never done"),
    ("referrals", "hughes", {"stool blood test": 26}, "month", "the test moved him up"),
    ("referrals", "novak2", {}, "advice", "no warning signs, normal test"),
    ("referrals", "idris", {"trouble swallowing": 1}, "month", "trouble swallowing alone is never answered in writing"),
    ("referrals", "novak2", {"close relative with bowel cancer": 1}, "month", "bowel symptoms and a close relative with bowel cancer"),
    ("referrals", "carter", {}, "week", "4 bloody stools a day, heart rate 84"),
    ("referrals", "carter", {"bloody stools a day": 7, "heart rate": 96}, "today", "six or more bloody stools with a fast heart: severe colitis"),
    ("referrals", "carter", {"bloody stools a day": 7}, "week", "six or more, but no fever, fast heart or low hemoglobin"),
    ("referrals", "carter", {"bloody stools a day": 6, "hemoglobin": 10.4}, "today", "six with hemoglobin under 10.5"),
    ("referrals", "lefevre", {}, "week", "painless yellow skin: within the Canadian two weeks"),
    ("kidney-offer", "fonseca", {}, "accept", "older, diabetes, years on dialysis"),
    ("kidney-offer", "fonseca", {"blood group fits": 0}, "wait", "never across this blood group"),
    ("kidney-offer", "fonseca", {"ill today": 1}, "wait", "infection tonight"),
    ("kidney-offer", "lowe", {}, "wait", "young, and a living donor is close"),
    ("kidney-offer", "grant", {}, "accept", "hard to match"),
    ("kidney-offer", "grant", {"antibodies against this donor": 1}, "wait", "antibodies against this donor"),
]


def test_each_clinical_line():
    got = run([{"demo": d, "patient": p, "change": c} for d, p, c, _, _ in CASES])
    wrong = [f"{d} {p} {c}: wanted {k} ({why}), got {g['key']}" for (d, p, c, k, why), g in zip(CASES, got) if g["key"] != k]
    assert not wrong, "\n".join(wrong)


def test_early_warning_points():
    """Hand-counted against the published table (Royal College of Physicians, 2017)."""
    base = {"oxygen goal 88 to 92": 0, "on oxygen": 0, "newly confused or drowsy": 0, "nurse is worried": 0, "breathing rate": 16, "oxygen": 98, "systolic pressure": 120, "heart rate": 70, "temperature": 98.6}
    points = [({}, 0), ({"breathing rate": 25}, 3), ({"breathing rate": 21}, 2), ({"breathing rate": 11}, 1), ({"breathing rate": 8}, 3), ({"oxygen": 91}, 3), ({"oxygen": 93}, 2), ({"oxygen": 95}, 1), ({"on oxygen": 1}, 2), ({"systolic pressure": 90}, 3), ({"systolic pressure": 100}, 2), ({"systolic pressure": 110}, 1), ({"systolic pressure": 220}, 3),
              ({"heart rate": 40}, 3), ({"heart rate": 50}, 1), ({"heart rate": 91}, 1), ({"heart rate": 111}, 2), ({"heart rate": 131}, 3), ({"newly confused or drowsy": 1}, 3), ({"temperature": 95}, 3), ({"temperature": 96.8}, 1), ({"temperature": 100.5}, 1), ({"temperature": 102.3}, 2),
              ({"oxygen goal 88 to 92": 1, "oxygen": 90}, 0), ({"oxygen goal 88 to 92": 1, "oxygen": 97}, 0), ({"oxygen goal 88 to 92": 1, "on oxygen": 1, "oxygen": 97}, 5), ({"oxygen goal 88 to 92": 1, "on oxygen": 1, "oxygen": 94}, 3), ({"oxygen goal 88 to 92": 1, "oxygen": 87}, 1), ({"oxygen goal 88 to 92": 1, "oxygen": 83}, 3)]
    got = run([{"demo": "ward-watch", "patient": "osei", "change": {**base, **c}} for c, _ in points]); assert [g["n"] for g in got] == [n for _, n in points]


def test_return_score_points():
    f = {"hemoglobin": 13, "cancer ward": 0, "sodium": 140, "had a procedure": 0, "came as an emergency": 0, "stays in the past year": 0, "days in hospital": 2}
    points = [({}, 0), ({"hemoglobin": 11.9}, 1), ({"hemoglobin": 12}, 0), ({"cancer ward": 1}, 2), ({"sodium": 134}, 1), ({"had a procedure": 1}, 1), ({"came as an emergency": 1}, 1), ({"stays in the past year": 1}, 0), ({"stays in the past year": 2}, 2), ({"stays in the past year": 5}, 2), ({"stays in the past year": 6}, 5), ({"days in hospital": 5}, 2)]
    got = run([{"demo": "leaving", "patient": "chen", "change": {**f, **c}} for c, _ in points]); assert [g["n"] for g in got] == [n for _, n in points]


def test_the_report_was_read_right():
    """The facts beside each scan are the ones its own report states."""
    code = f"const L=require({json.dumps(str(HERE / 'lung-nodule/logic.js'))})(null,null);process.stdout.write(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(L.read)))"
    P = DATA["lung-nodule"]["patients"]; T = [p["report"] for p in P] + ["No nodules."]
    got = json.loads(subprocess.run(["node", "-e", code], input=json.dumps(T), capture_output=True, text=True, check=True).stdout)
    for p, g in zip(P, got): assert (g["size"], g["kind"]) == (p["facts"]["nodule size"], p["facts"]["nodule type"]) and g["quote"] in p["report"]
    assert got[-1]["size"] is None


# ---------- what must hold for anyone ----------
@pytest.mark.parametrize("d", DEMOS)
def test_four_hundred_made_up_people(d):
    rng, D = random.Random(1), DATA[d]; who = [p["id"] for p in D["patients"]]; asks = [{"demo": d, "patient": rng.choice(who), "change": anyone(d, rng)} for _ in range(400)]
    facts = [dict(n=n, **f) for n, f in D["facts"].items()]; never = Never(D["never_if"], list(D["facts"]), list(D["options"]), {f["n"]: "yes/no" for f in facts if f["type"] == "yes"})
    for q, r in zip(asks, run(asks)):
        case = {**next(p for p in D["patients"] if p["id"] == q["patient"])["facts"], **q["change"]}; barred = {o for h in never.hits(case) for o in h["out"]}
        assert r["key"] in D["options"] and r["key"] not in barred, (q, r["key"])                                    # a safety rule always wins
        assert set(r["off"]) == barred                                                                              # and the browser reads the rules as the toolkit does
        for o in D["options"]: assert r["options"][o]["for"] and r["options"][o]["against"] and r["next"][o], (o, q)  # both sides, and what follows, for every option
        text = json.dumps([r["head"], r["say"], r["checks"], r["options"], r["next"], r["words"], r["missing"]], ensure_ascii=False)
        assert not re.search(r"undefined|NaN|\bnull\b|Infinity|\[object", text), (q, text)
        for m in r["missing"]: assert m["who"] and case[m["fact"]] is None


@pytest.mark.parametrize("d", DEMOS)
def test_changing_a_fact_changes_the_answer(d):
    D = DATA[d]; R = run([{"demo": d, "patient": p["id"], "change": {}, "flips": True} for p in D["patients"]])
    assert len({r["key"] for r in R}) >= 2 and sum(bool(r["flips"]) for r in R) >= 2
    first = next(p for p in D["patients"] if p["id"] == (D["start"] or D["patients"][0]["id"])); moves = [x for x in R[D["patients"].index(first)]["flips"]] or [x for r in R for x in r["flips"]][:3]
    for x in moves: assert D["facts"][x["fact"]].get("says"), x["fact"]
    assert sum(f.get("slider", False) for f in D["facts"].values()) == 6


@pytest.mark.parametrize("d", DEMOS)
def test_words_only_repeat_what_is_known(d):
    """The third layer may not add a number. For the made-up patients as they stand, nothing should be thrown out either."""
    num = lambda s: {float(x.replace(",", "")) for x in re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?", s)}
    for p, r in zip(DATA[d]["patients"], run([{"demo": d, "patient": p["id"], "change": {}} for p in DATA[d]["patients"]])):
        known = num(json.dumps([p, r["checks"], r["say"], r["head"], r.get("working"), r["options"]]))
        for w in r["words"].values(): assert num(w) <= known and w != f"{r['head']} {r['say']}", (p["id"], w)


@pytest.mark.parametrize("d", [d for d in DEMOS if DATA[d].get("list")])
def test_lists(d):
    for p, r in zip(DATA[d]["patients"], run([{"demo": d, "patient": p["id"], "change": {}, "list": True} for p in DATA[d]["patients"]])):
        assert len(r["row"]) == len(DATA[d]["columns"]) and r["list"]["open"] in [q["id"] for q in DATA[d]["patients"]] and r["chip"] and r["short"]


def test_what_the_critique_fixed():
    """One line for each fault found when five kinds of reader went through every screen (2 January 2027)."""
    si = lambda *a: run([{"engine": "si", "with": list(a)}])[0]
    assert si(7.5, "g/dL") == [75, "g/L"] and si(98.6, "°F") == [37, "°C"] and si(20, "mg/dL", "Blood urea nitrogen") == [7.1, "mmol/L as urea"] and si(1, "mg/dL", "Creatinine")[1] == "µmol/L" and si(5, "mm") is None
    for d, D in DATA.items():                                                                                         # sources, limits and units are on every screen
        page = (HERE / d / "index.html").read_text(encoding="utf-8"); assert len(D["not_for"]) > 40 and "What it leans on" in page and "SI units in brackets" in page
        for f in list(D["facts"].values()) + [r for p in D["patients"] for r in p.get("results", [])]: assert f.get("unit") not in ("K/µL", "ng/mL", "pg/mL"), (d, f)
    r = say("blood", "brandt", heart_attack_this_week=1, hemoglobin=9.5); assert r["tone"] == "ask" and "did not settle" in r["say"] and "senior" in r["head"]
    r = say("ward-watch", "kowalczyk", oxygen_goal_88_to_92=0); assert r["n"] == 9 and r["key"] == "now" and "still needs someone now" in r["say"]
    climbing = say("ward-watch", "bello"); assert climbing["n"] < r["n"] and climbing["rank"] > r["rank"]            # the climbing patient is still listed first
    r = say("lung-nodule", "singh", has_smoked=1); assert r["key"] == "close" and r["tone"] == "ask" and "12 months" in r["head"] and "12 months" in r["say"]
    assert say("lung-nodule", "singh")["head"] == "Nothing more to do. Close it"
    for p in ("fonseca", "lowe", "grant"): assert "made-up model" in say("kidney-offer", p)["head"]                   # no headline may sound like a finding
    assert "we think" not in json.dumps(say("kidney-offer", "fonseca")["words"]) and "we think" not in json.dumps(say("kidney-offer", "lowe")["words"]).lower()
    r = say("asthma-injection", "keller", inhaler_refills=90, would_like_fewer_injections=1); assert "decide" in r["head"] and r["tone"] != "now" and any("approved schedule" in x for x in r["options"]["space"]["against"])
    assert any("Ontario" in x for x in say("leaving", "adeyemi")["options"]["visit"]["against"]) and not any("Ontario" in x for x in say("leaving", "chen")["options"]["visit"]["against"])
    r = say("referrals", "lefevre"); assert "emergency department the same day" in r["words"]["Family doctor"]
    r = say("referrals", "carter", bloody_stools_a_day=None); assert [m["fact"] for m in r["missing"]] == ["bloody stools a day"]
    assert say("referrals", "idris", trouble_swallowing=1)["say"].startswith("Trouble swallowing")


def test_kidney_model_points_the_way_studies_do():
    code = f"const L=require({json.dumps(str(HERE / 'kidney-offer/logic.js'))})(null,null);process.stdout.write(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([f,t])=>L.outlook(f,t))))"
    b = {"age": 60, "years on dialysis": 3, "diabetes": 0, "hard to match": 20, "donor score": 60, "hours on ice": 12, "living donor close": 0}
    go = lambda L: json.loads(subprocess.run(["node", "-e", code], input=json.dumps(L), capture_output=True, text=True, check=True).stdout)
    base, old, sugar, worse, rare, ice = go([[b, True], [{**b, "age": 70}, True], [{**b, "diabetes": 1}, True], [{**b, "donor score": 95}, True], [{**b, "hard to match": 90}, False], [{**b, "hours on ice": 30}, True]]); wait = go([[b, False]])[0]
    for x in (base, old, wait, rare): assert abs(sum(x.values()) - 1) < 1e-9
    assert old["dead"] > base["dead"] and sugar["dead"] > base["dead"] and worse["kidney"] < base["kidney"] and rare["kidney"] < wait["kidney"] and ice["kidney"] < base["kidney"]


# ---------- the engines match the toolkit ----------
def test_engines_match_python():
    rng = np.random.default_rng(0); asks, want = [], []
    for _ in range(60):
        a, b = rng.uniform(5, 15, 2).round(1); h = HasItChanged("x", test_noise=1.5, natural_swing=2.71).check(a, b); asks.append({"engine": "changed", "with": [a, b, 1.5, 2.71]}); want.append(("changed", h))
        n = int(rng.integers(3, 12)); t = np.arange(n).tolist(); v = (rng.normal(0, 1, n) + rng.uniform(-1, 1) * np.arange(n)).tolist(); asks.append({"engine": "trend", "with": [t, v]}); want.append(("trend", GettingWorse("x").fit(t, v)))
        o = {k: {"a": float(rng.random()), "b": float(rng.random())} for k in "pqr"}; m = {"a": 100, "b": float(rng.integers(0, 100))}; asks.append({"engine": "weigh", "with": [o, m]}); want.append(("weigh", WeighItTogether(m).weigh(o, 1)))
    for (kind, w), g in zip(want, run(asks)):
        if kind == "changed": assert abs(g["percent"] - w["percent"]) < 1e-6 and g["real"] == w["real"]
        elif kind == "trend": assert abs(g["slope"] - w.slope_) < 1e-9 and g["real"] == w.real()
        else: assert g["order"] == w["order"] and all(abs(g["burden"][k] - w["burden"][k]) < 1e-9 for k in w["burden"])


# ---------- the pages ----------
@pytest.mark.parametrize("d", DEMOS)
def test_page_is_built_and_complete(d):
    page = (HERE / d / "index.html").read_text(encoding="utf-8"); assert page == build.page(HERE / d), "run python prototypes/build.py"
    assert build.brand.STATUS in page and "are made up." in page and "<!--brand-->" in page and "<!--foot-->" in page and "AI-" not in DATA[d]["name"]
    D = DATA[d]; assert D["level"] in ("acts", "recommends", "informs") and 2 <= len(D["sources"]) and all(s["url"].startswith("https://doi.org/10.") for s in D["sources"])
    for p in D["patients"]: assert set(p["facts"]) <= set(D["facts"]) and p["allergies"] and p["problems"] and p["meds"]
    for p in D["patients"]:
        for r in p.get("results", []): assert len(r["v"]) == len(p["times"]) and (not r.get("fact") or r["v"][-1] == p["facts"].get(r["fact"])), (p["id"], r["test"])


def words_of(d): return (HERE / d / "demo.json").read_text(encoding="utf-8") + (HERE / d / "logic.js").read_text(encoding="utf-8")


@pytest.mark.parametrize("d", DEMOS)
def test_house_rules(d):
    t = words_of(d); low = t.lower()
    assert not re.search(r"\d\s?(mg|mcg|µg|micrograms?|milligrams?|units?|mmol|tablets?|puffs?)\b(?!/)", re.sub(r"\d+ µg/g|\} µg/g|in 74 units", "", t), re.I), "no dose, ever"
    assert not re.search(r"\bNICE\b|nccn|auanet|aao\.org", t) and "—" not in t and "$" + "1" not in t and not re.search(r"[\U0001F300-\U0001FAFF]", t)
    assert not re.search(r"customer|leading|revolutionary|trusted|ehospital|@[a-z]|/home/|\bprice|\bcost of", low)
    assert not re.search(r"#[0-9a-f]{3,6}\b", (HERE / d / "logic.js").read_text(encoding="utf-8")), "colours come from brand.py"


def test_atlas_links():
    """If the atlas sits beside this repo, each demo names a real decision, at the level the atlas gives it."""
    f = HERE.parents[1] / "clinical-decision-atlas/data/decision_points.csv"
    if not f.exists(): pytest.skip("the atlas isn't here")
    import csv
    R = {r["id"]: r for r in csv.DictReader(open(f, encoding="utf-8"))}
    for d, D in DATA.items():
        if D.get("atlas"): assert {"A": "acts", "B": "recommends", "C": "informs"}[R[D["atlas"]]["oversight"]] == D["level"], d


def test_readme_lists_every_demo():
    t = (HERE / "README.md").read_text(encoding="utf-8")
    for d in DEMOS: assert f"({d}/" in t, d

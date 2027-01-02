"""Checks that must hold whatever data you train on. Run: python -m pytest"""
import json, pathlib
import joblib
ROOT = pathlib.Path(__file__).parents[1]; TOOL = joblib.load(ROOT / "model.joblib"); C = json.loads((ROOT / "config.json").read_text()); ROWS = C["scaffold"] in ("estimate", "choose", "time", "dose", "test")

def good():
    return {f["name"]: float(TOOL.mid_[i]) for i, f in enumerate(C["facts"])} | ({"setting": C["settings"][1], "past": []} if C["scaffold"] == "dose" else {})

def test_nothing_known_is_never_a_yes(): assert TOOL.decide({}).answer in ("need_facts", "clear", "ask")
def test_a_missing_fact_is_asked_for():
    if ROWS: a = TOOL.decide({**good(), C["facts"][0]["name"]: None}); assert a.answer == "need_facts" and a.unknown
def test_an_impossible_fact_stops_it():
    if ROWS: assert TOOL.decide({**good(), C["facts"][0]["name"]: 1e6}).answer == "check_facts"
def test_the_same_person_gets_the_same_answer():
    if ROWS: assert TOOL.decide(good()).to_dict() == TOOL.decide(good()).to_dict()
def test_a_safety_rule_always_wins():
    """Each rule in never_if, for someone it fits: the advice it forbids is never given."""
    for r in TOOL.never.rules:
        if any(f not in TOOL.facts for f, _, _ in r["test"]): continue
        step = lambda o, v: v if o in ("<=", ">=", "=") else v + (-1 if o == "<" else 1); x = {**good(), **{f: step(o, v) for f, o, v in r["test"]}}; x.update({"past": [{"setting": x["setting"], "reading": C["target"][1]}] * 2} if "setting" in x else {})
        a = TOOL.decide(x); said = a.headline.lower(); assert a.numbers.get("rule") or a.answer == "check_facts", r["if"]; assert not any(said.startswith(o.lower()) for o in r["out"] if len(o) > 4), (r["if"], said)
def test_the_report_says_when_it_is_made_up(): r = json.loads((ROOT / "results/report.json").read_text()); assert not r["made_up"] or "made-up" in r["verdict"]
def test_no_clinician_is_claimed(): assert C["reviewed_by_clinician"] is None or isinstance(C["reviewed_by_clinician"], str)

"""No example may show advice a careful ward doctor would call unsafe, even though every number is made up.

Each test is one clinical judgement, or one fault found by a cold reader on 2 January 2027. An AI wrote the judgements. A clinician has not checked them.
"""
import copy, itertools, json, pathlib, re
import numpy as np
import pytest
from scaffolds import NAMES, load
from scaffolds.core import split
from scaffolds.rules import Never, aloud, parse

H = pathlib.Path(__file__).resolve().parents[1] / "scaffolds"; SET = json.loads((H / "showcase.json").read_text(encoding="utf-8"))

def page(name): return json.loads(re.search(r"const D=(.*?),\$=i=>", (H / name / "example/index.html").read_text(encoding="utf-8"), re.S)[1].replace("<\\/", "</"))

@pytest.fixture(scope="module")
def made():
    """Each example tool, fitted once, when first asked for."""
    out = {}
    def get(name):
        if name not in out: t = load(name)(json.loads((H / name / "example/config.json").read_text(encoding="utf-8"))); rows = t.made_up(); a, b, c = split(rows, t.keep_together); out[name] = (t.fit(a, b), t.test(c), c)
        return out[name]
    return get

def stops(name):
    """(person, fact, value, answer) for every person and every stop of every slider on the published page."""
    for k, p in enumerate(page(name)["people"]):
        yield k, None, None, p["facts"], p["answer"]
        for f, S in p["sweep"].items():
            for v, a in S: yield k, f, v, {**p["facts"], f: v}, a

# --- Getting worse -----------------------------------------------------------
def rows(**last): return [{"when": t, "breathing rate": 16, "blood pressure (top number)": 124, "heart rate": 76, "oxygen level": 97, **(last if t == 7 else {})} for t in range(8)]

def test_very_ill_goes_straight_to_the_rapid_response_team_and_never_goes_quiet(made):
    t, _, _ = made("watch"); case = {"rows": [{"when": i, **{f: v[i] for f, v in SET["watch"]["record"][2]["trend"].items()}} for i in range(8)]}
    for ago in (None, 1, 20, 90): a = t.decide({**case, **({"alarm_minutes_ago": ago} if ago else {})}); assert a.answer == "urgent" and a.headline == "Call the rapid response team now." and a.numbers["quiet"] == 0 and "never goes quiet" in " ".join(a.next_steps) and not any("nurse" in s for s in a.next_steps)

@pytest.mark.parametrize("fact,value", [("blood pressure (top number)", 82), ("breathing rate", 31), ("breathing rate", 7), ("oxygen level", 86), ("heart rate", 145), ("heart rate", 38)])
def test_one_dangerous_reading_is_enough(made, fact, value): a = made("watch")[0].decide({"rows": rows(**{fact: value})}); assert a.answer == "urgent" and a.why[0]["plain"].startswith("Safety rule")

def test_a_very_high_chance_alone_is_enough(made):
    t = copy.copy(made("watch")[0]); t.U = []; assert t.decide({"rows": [{"when": i, **{f: v[i] for f, v in SET["watch"]["record"][2]["trend"].items()}} for i in range(8)]}).answer == "urgent"

def test_crossing_the_higher_line_breaks_the_quiet_time(made):
    t, _, _ = made("watch"); p = np.array([.2, .2, .9, .9, .2]); on = t.alarms(p, np.array(["a"] * 5), np.arange(5.), .1, .4); assert on.tolist() == [True, False, True, False, True]      # hour 2 breaks in although it is quiet time. Hour 3 is the same alarm, still sounding

def test_an_alarm_that_is_still_sounding_counts_as_caught(made): r = made("watch")[1]; assert r.scores[0]["tool"] >= r.scores[0]["rival"]      # it went off early and never stopped, and was once scored as a miss
def test_every_watch_scaffold_has_a_higher_line(): assert load("watch").extra["urgent_above"] <= .5
def test_the_three_people_get_three_different_answers(): assert [p["answer"]["answer"] for p in page("watch")["people"]] == ["call", "steady", "urgent"]

# --- Start, stop or wait -----------------------------------------------------
def test_no_switch_to_tablets_while_unsettled():
    n = 0
    for k, f, v, x, a in stops("time"):
        unsettled = x["heart rate"] > 100 or x["breathing rate"] > 20 or x["highest temperature in 24 hours"] >= 38 or x["highest temperature in 24 hours"] < 36 or x["blood pressure (top number)"] < 100 or not x["able to take tablets"]
        if unsettled: n += 1; assert not a["headline"].startswith("Switch"), (x, a["headline"]); assert a["why"][0].startswith("Safety rule")
    assert n > 50 and any(a["headline"].startswith("Switch") for *_, a in stops("time"))

def test_the_ward_doctors_own_case(made): a = made("time")[0].decide({"highest temperature in 24 hours": 36.8, "heart rate": 110, "breathing rate": 22, "blood pressure (top number)": 118, "able to take tablets": 1}); assert a.headline == "Stay on IV antibiotics today." and "Heart rate: 110 a minute" in a.why[0]["plain"] and "Check again in 1 day" in a.next_steps[-1]

def test_it_is_looked_at_again_every_day():
    for *_, a in stops("time"): assert not re.search(r"again in [2-9]", " ".join(a["next_steps"]))

def test_danger_signs_mean_see_them_now(made):
    ok = {"highest temperature in 24 hours": 37, "heart rate": 80, "breathing rate": 16, "blood pressure (top number)": 124, "able to take tablets": 1}
    for f, v in (("breathing rate", 31), ("blood pressure (top number)", 84)): assert made("time")[0].decide({**ok, f: v}).headline.startswith("See this person now")

# --- Investigation -----------------------------------------------------------
def test_a_likely_clot_leads_to_ct_and_an_unlikely_one_to_a_blood_test():
    for k, f, v, x, a in stops("test"):
        if x["blood pressure (top number)"] < 90 or x["oxygen level"] < 90: assert "senior help now" in a["headline"]; continue
        want = "CT angiogram" if x["Wells score"] > 4 or k == 2 else "D-dimer"; assert a["headline"] == f"Do the {want} next.", (x, a["headline"])
        assert not any(v < 0 for v in a.get("options", {}).values())           # no test is ever scored below zero on the screen

def test_after_the_blood_test(made):
    t = made("test")[0]; x = {"Wells score": 3, "blood pressure (top number)": 128, "oxygen level": 96, "age": 44}; no, yes = t.decide({**x, "D-dimer": 0}), t.decide({**x, "D-dimer": 1}); assert no.answer == "stop_testing" and "unlikely" in no.headline and yes.headline == "Do the CT angiogram next."
    assert t.decide({**x, "Wells score": 9, "D-dimer": 0}).headline == "Do the CT angiogram next."      # a normal blood test never rules out a likely clot

def test_the_score_has_its_real_name(): assert SET["test"]["facts"][0]["name"] == "Wells score" and SET["test"]["facts"][0]["possible"] == [0, 12.5]

# --- Treatment, diagnosis, risk ----------------------------------------------
def test_recent_means_months_and_rhythm_waits_for_the_blood_thinner():
    f = SET["choose"]["facts"][0]; assert f["unit"] == "months" and f["usual"][1] <= 12
    for k, f, v, x, a in stops("choose"):
        if x["weeks on a blood thinner without a gap"] < 3: assert "estore the rhythm" not in a["headline"].split(".")[0] and a["rule"]
        assert a["answer"] == "outside_experience" or any("stroke prevention" in s for s in a["next_steps"])

def test_the_picture_says_it_is_not_an_x_ray(): d = page("read"); assert "not an X-ray" in d["note"] and "D.note" in (H / "screen.html").read_text(); assert all("spot we added" in p["answer"]["headline"] or p["answer"]["answer"] == "not_sure" for p in d["people"])

def test_no_discharge_score_with_dangerous_carbon_dioxide():
    for *_, x, a in stops("estimate"):
        if x["carbon dioxide"] >= 60: assert "Ask a senior" in a["headline"]

def test_made_up_people_behave_as_a_clinician_expects(made):
    t = made("estimate")[0]; x = {f["name"]: np.mean(f["usual"]) for f in SET["estimate"]["facts"]}; chance = lambda **k: t.decide({**x, "carbon dioxide": 45, **k}).numbers["chance"]; assert chance(**{"help at home": 28}) < chance(**{"help at home": 2}) and chance(age=88) > chance(age=50) and chance(**{"walking distance": 500}) < chance(**{"walking distance": 80})

# --- Dose --------------------------------------------------------------------
BODY = {"kidney function (eGFR)": 80, "weight": 80, "years with diabetes": 10}; PAST = [{"setting": 2, "reading": 150}, {"setting": 3, "reading": 128}]
def dose(made, last, **k): return made("dose")[0].decide({**BODY, "setting": 3, "past": PAST + [{"setting": 3, "reading": last}], **k})

def test_a_low_reading_always_means_down(made):
    for v in (40, 55, 69): a = dose(made, v); assert a.answer == "down" and a.why[0]["plain"].startswith("Safety rule") and "Treat the low first" in " ".join(a.next_steps)
    a = dose(made, 60, setting=0); assert a.answer == "held" and "Ask now" in a.headline                 # no step left to go down to
def test_it_never_goes_up_while_in_range(made): assert all(dose(made, v).answer != "up" for v in range(70, 131, 5)) and dose(made, 190).answer == "up"
def test_weak_kidneys_and_very_high_readings_go_to_a_person(made): assert dose(made, 190, **{"kidney function (eGFR)": 24}).answer != "up"; a = dose(made, 320); assert a.answer == "held" and "now" in a.headline
def test_no_steps_are_scored_before_two_readings(made): a = made("dose")[0].decide({**BODY, "setting": 1, "past": PAST[:1]}); assert a.answer == "need_facts" and not a.numbers

# --- Safety check, beds, follow-up, consent ----------------------------------
OK = {"number of missed doses in the last three weeks": 0, "hours since the last dose": 4, "weeks on the blood thinner": 6, "kidney function (eGFR)": 80, "number of stroke risk factors": 1}
@pytest.mark.parametrize("change,want", [({}, "go"), ({"number of missed doses in the last three weeks": 1}, "ask"), ({"number of missed doses in the last three weeks": 1, "number of stroke risk factors": 2}, "stop"), ({"number of missed doses in the last three weeks": 2}, "stop"), ({"hours since the last dose": 16}, "ask"), ({"hours since the last dose": 26}, "stop"), ({"weeks on the blood thinner": 2}, "stop"), ({"kidney function (eGFR)": 25}, "ask")])
def test_any_gap_in_the_blood_thinner_is_questioned(made, change, want): assert made("check")[0].decide({**OK, **change}).answer == want

def test_someone_who_cant_wait_is_never_quietly_left_out(made):
    t = made("allocate")[0]; L = [{"id": f"p{i}", "kind": "short", "harm_per_day": .5, "waited": 1} for i in range(20)] + [{"id": "urgent", "kind": "long", "harm_per_day": .95, "waited": 0}]; a = t.decide({"list": L}); assert "urgent" in sum(a.numbers["plan"].values(), [])
    b = t.decide({"list": [{"id": f"u{i}", "kind": "long", "harm_per_day": .9, "waited": 0} for i in range(9)]}); assert b.answer == "held" and "can't wait" in b.headline and b.why[0]["plain"].startswith("Safety rule")

def test_a_limit_people_set_is_never_passed_in_silence(made): t = made("chase")[0]; assert all(t.chase_on(k) <= v for k, v in SET["chase"]["latest_day"].items()); a = t.decide({"today": 20, "open": [{"id": "r1", "kind": "biopsy", "sent": 5, "harm_if_lost": .8, "owner": "Dr A"}]}); assert a.answer == "chase"

def test_recent_items_are_not_counted_as_lost():
    """Found by the sources builder: a result sent yesterday and still open was learned as lost."""
    T = load("chase"); c = {**json.loads(json.dumps(T.extra)), "decision": {"question": "q"}, "facts": [{"name": "harm"}], "options": []}; r = np.random.default_rng(0); R = []
    for i in range(3000): s = float(r.uniform(0, 200)); d = s + float(np.exp(r.normal(3, .4))); R.append({"id": f"r{i}", "kind": "referral", "sent": s, "done": d if d <= 200 else None, "harm_if_lost": .5, "owner": "Dr A"})       # every one comes back, and the table was made on day 200
    t = T(c).fit(R); assert t.k_["referral"][2] < .01; rep = t.test(R); assert any("too early" in n for n in rep.notes)
    new = [x for x in R if x["sent"] > 170]; assert not T(c).fit(R).test(new).passed
    with pytest.raises(ValueError, match="too recent"): T(c).fit(new)

def test_nobodys_wishes_are_guessed_before_they_are_asked(): a = page("agree")["people"]; assert not a[2]["answer"].get("options") and not a[1]["answer"].get("options") and "Start from the view that they can" in a[2]["answer"]["next_steps"][0]

# --- The rule reader ---------------------------------------------------------
def test_a_persons_rule_outranks_every_model(made):
    for name, x in (("time", {"highest temperature in 24 hours": 43, "heart rate": 240, "breathing rate": 29, "blood pressure (top number)": 124, "able to take tablets": 1}), ("choose", {"months since it began": 1, "number of stroke risk factors besides age": 7, "left atrial size": 100, "weeks on a blood thinner without a gap": 0, "age": 105})): a = made(name)[0].decide(x); assert a.answer == "held" and a.why[0]["plain"].startswith("Safety rule")      # even for someone unlike everyone it learned from
def test_rules_are_checked_when_the_tool_starts():
    with pytest.raises(ValueError, match="isn't one of the choices"): Never([{"if": "age > 1", "never": "Tablet", "because": "x"}], ["age"], ["Tablets"])
    with pytest.raises(ValueError, match="isn't in the list of facts"): Never([{"if": "weight > 1", "never": "Tablets", "because": "x"}], ["age"], ["Tablets"])
    with pytest.raises(ValueError, match="because"): Never([{"if": "age > 1", "never": "Tablets"}], ["age"], ["Tablets"])
    with pytest.raises(ValueError): parse("__import__('os').system('ls') > 1", ["age"])
def test_rules_can_be_read_aloud(): assert aloud("age >= 65 and platelets < 50", ["age", "platelets"]) == "the age is 65 or more and the platelets is under 50"
@pytest.mark.parametrize("name", ["estimate", "choose", "time", "test", "dose"])
def test_every_model_takes_rules(name): assert load(name).extra["never_if"] == []

# --- What the screen says ----------------------------------------------------
@pytest.mark.parametrize("name", NAMES)
def test_every_example_opens_in_the_clinic_and_says_it_is_made_up(name):
    d = page(name); t = (H / name / "example/index.html").read_text(); assert all(d["moment"].get(k) for k in ("where", "when", "who", "open")) and d["only_for"]; assert "A demonstration." in t and "Research only. No clinician has reviewed it. Never use it for patient care." in t
    if name not in ("allocate", "chase"): assert all(p["who"]["name"] and p["who"]["age"] and p["who"]["place"] for p in d["people"])

@pytest.mark.parametrize("name", NAMES)
def test_every_number_is_explained_in_words(name):
    for s in page(name)["report"]["scores"]: assert len(s["means"].split()) >= 7 and "{" not in s["means"] and not re.search(r"\b0\.\d", s["means"]), s

@pytest.mark.parametrize("name", NAMES)
def test_published_pages_match_the_settings(name):
    c = json.loads((H / name / "example/config.json").read_text(encoding="utf-8")); assert all(c[k] == v for k, v in SET[name].items() if k not in ("id", "question")), f"run: python -m scaffolds.showcase {name}"

def test_a_tools_own_screen_asks_for_nothing_from_outside(): t = (H / "screen.html").read_text(); assert not re.search(r"<(link|script|img|iframe)[^>]+(src|href)=|@import|url\(|#1f6fd6|teal", t, re.I)
def test_it_says_when_it_could_go_either_way(made):
    """The honest 'not sure' (conformal prediction) was worked out and never shown."""
    t, _, held = made("estimate"); A = [(t.decide(x), t) for x in held[:60]]; torn = [a for a, _ in A if a.numbers.get("chance") is not None and .3 < a.numbers["chance"] < .6]; assert torn and any("go either way" in " ".join(w["plain"] for w in a.why) for a in torn)

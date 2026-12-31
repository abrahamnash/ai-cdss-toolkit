"""The five decisions: right answers in easy cases, honest answers in hard ones, and safety rules that always win."""
import numpy as np, pytest
import pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[1]), str(pathlib.Path(__file__).resolve().parents[1] / "examples")]
from cdss import *
from cdss.translate import check_statements
import five_decisions as f

W = f.what_is_wrong(); S = f.survival(); T = f.which_treatment(S); H = f.how_much_when(); P = f.where_how_fast(S)

def test_what_is_wrong_is_usually_right_and_says_when_unsure():
    X, y = f.people(600, 21); A = [W.risk.still_possible(x) for x in X]; assert np.mean([t in a for t, a in zip(y, A)]) > .86
    assert W([103, 45, 0, 700]).answer == "one_answer" and "condition A" in W([103, 45, 0, 700]).headline and W([110, 45, 0, 700]).answer == "outside_experience"
    between = next(a for a in (W(x) for x in X) if a.answer == "between"); assert len(between.numbers["still_possible"]) > 1 and between.next_steps[0].startswith("Do the")

def test_missing_facts_are_asked_for_never_guessed(): a = W([101, 45, np.nan, 500]); assert a.answer == "need_facts" and "a recent fall" in a.unknown[0]
def test_the_note_and_the_picture_fill_in_facts():
    x, why = W.fill([101, 45, np.nan, np.nan], "He tripped on the stairs.", {"fluid on the scan": f.scan(600)}); assert x[2] == 1 and x[3] == pytest.approx(600, rel=.05) and why
def test_best_test_is_the_one_that_separates_them(): assert W.best_test({"condition A": .5, "condition B": 0, "condition C": .5})[0] == "joint fluid test" and W.best_test({"condition A": 0, "condition B": .5, "condition C": .5})[0] == "X-ray"

def test_treatment_rules_outrank_the_sums():
    x = [105, 92, 75]; assert T(x, {"past_bleed": True}).numbers["best"] != "medicine one" and "ruled out" in T(x, {"past_bleed": True}).text() and T(x).answer == "need_facts"
def test_low_risk_people_gain_little_from_treatment(): assert T([60, 101, 35], {"past_bleed": False}).numbers["best"] == "watchful waiting"
def test_what_they_mind_can_change_the_answer():
    x = [96, 93, 70]; a = T(x, {"past_bleed": False}); t = {h: T.weigh.tipping_point(a.numbers["options"], h) for h in T.weigh.minds}; h, v = next((h, v) for h, v in t.items() if v); assert WeighItTogether({**T.weigh.minds, h: v["minds"]}).weigh(a.numbers["options"], 1)["best"] == v["then"] != a.numbers["best"]

@pytest.mark.parametrize("v,want", [([36, 39, 43, 47], "check_sooner"), ([30, 31, 30, 31], "keep_going"), ([40, 41, 40, 52], "repeat"), ([40, 46, 53, 58], "change_now"), ([40, 41], "need_facts")])
def test_how_much_when(v, want): assert H(range(0, 3 * len(v), 3), v).answer == want

def test_another_test_matches_the_long_way_round():
    a = f.another_test(); lo, hi, t = a.limits(); s, sp, b, h, k = a.sensitivity, a.specificity, a.benefit, a.harm, a.test_harm
    for p in np.linspace(.001, .999, 400):          # expected good of: nothing, treat everyone, test then treat positives
        good = {"skip_dont_treat": 0, "skip_treat": p * b - (1 - p) * h, "do_test": p * s * b - (1 - p) * (1 - sp) * h - k}
        if min(abs(p - lo), abs(p - hi)) > .003: assert a(p).answer == max(good, key=good.get), p
    x, y = a.after(.3); assert x == pytest.approx(.27 / (.27 + .105)) and y == pytest.approx(.03 / (.03 + .595)); assert AnotherTest("coin toss", "it", .5, .5, 1, 1, .1)(.5).answer == "never_worth_it"

def test_where_and_who_first():
    assert P([62, 100, 40], {"someone_home": True}).answer == "home" and P([62, 100, 40], {"someone_home": False}).answer == "ward" and P([62, 100, 40]).answer == "need_facts" and P([120, 88, 80], {}).answer == "intensive_care"
    up = GettingWorse("heart rate", "", 110).fit(range(6), [70, 76, 81, 88, 93, 99]); assert P([82, 96, 60], {"someone_home": True}, up).numbers["getting_worse"]
    assert [n for n, _ in P.queue({"calm": ([62, 100, 40], {"someone_home": True}, None), "ill": ([115, 89, 80], {}, None)})] == ["ill", "calm"]

def test_every_answer_is_explained_checked_and_saves_as_data():
    import json
    for a in f.all_five():
        assert a.headline and a.next_steps and json.dumps(a.to_dict(), default=float) and a.why and check_statements(" ".join(s["plain"] for s in a.why), a.why) == [], a.headline
        assert a.note(lambda p: "Everything is fine. You should start treatment.")["source"] == "fixed sentences"   # a language model that makes things up is ignored

"""Faults found in the engine by running it on invented people (job D, 1 January 2027). Each test failed before its fix. Keep them."""
import pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[1]), str(pathlib.Path(__file__).resolve().parents[1] / "examples")]
import numpy as np, pytest
from cdss import *
from cdss.translate import _s, check_statements
import five_decisions as f

S = f.survival(); P = f.where_how_fast(S); T = f.which_treatment(S); W = f.what_is_wrong(); H = f.how_much_when(); A = f.another_test(); nan = float("nan")
HOME = {"someone_home": True}
def blood(possible=True):
    """Low hemoglobin is the danger. 14 g/dL is 140 g/L: the same blood, two units."""
    r = np.random.default_rng(0); X = np.column_stack([r.normal(13, 2, 2500), r.normal(60, 12, 2500)]); t = r.exponential(24 / (.1 * np.exp(-.7 * (X[:, 0] - 13)))); k = dict(possible={"hemoglobin": (3, 25)}, other_units={"hemoglobin": [{"unit": "g/L", "times": .1}]}) if possible else {}
    return WhereHowFast(RiskLater(["hemoglobin", "age"], {"hemoglobin": "g/dL", "age": "years"}, **k).fit(X, np.minimum(t, 24), t <= 24), "getting worse", 24, [("home", .1), ("ward", .5), ("intensive care", 1.)])

# --- 1. Facts are checked before anything is worked out ---
def test_a_wrong_unit_never_means_home():
    a = blood()([70, 60]); assert a.answer == "check_facts" and "looks like g/L" in a.unknown[0] and "chance" not in a.numbers       # 70 g/L is a dangerous 7 g/dL
    b = blood(False)([70, 60]); assert b.answer != "home" and "outside almost everyone" in b.text()                                  # even when nobody set the limits
@pytest.mark.parametrize("tool,x,facts", [(P, [82, nan, 60], HOME), (T, [96, nan, 70], {"past_bleed": False}), (P, [82, None, 60], HOME)])
def test_a_blank_fact_is_asked_for(tool, x, facts): a = tool(x, facts); assert a.answer == "need_facts" and "oxygen level" in a.unknown[0]
def test_impossible_facts_stop_both(): assert P([82, 140, 60], HOME).answer == T([82, 140, 60], {"past_bleed": False}).answer == "check_facts"
def test_a_word_where_a_number_belongs_is_questioned():
    for tool, x in ((W, ["high", 45, 0, 500]), (P, ["high", 96, 60]), (T, ["high", 96, 60])): a = tool(x); assert a.answer == "check_facts" and "not a number" in a.unknown[0]
def test_treatment_wont_guess_about_someone_unlike_the_rest(): assert T([190, 93, 70], {"past_bleed": False}).answer == "outside_experience"
def test_a_very_ill_person_is_never_held_up_by_being_unusual(): a = P([190, 75, 90], HOME); assert a.answer == "intensive_care" and "outside almost everyone" in a.text()

# --- 2. Where, and how fast ---
UP = GettingWorse("heart rate", "a minute", 110).fit(range(6), [70, 76, 81, 88, 93, 99])
def test_getting_worse_cant_hide_a_safety_rule():
    a = P([62, 99, 40], {"someone_home": False}, UP); assert a.answer == "ward" and "someone at home" in a.text()
    b = P([62, 99, 40], {}, UP); assert b.answer == "ward" and "someone at home" in b.unknown[0]
def test_a_full_ward_is_said_and_never_means_a_lower_place():
    x = [86, 96, 60], HOME; assert P(*x).answer == "ward"; a = P(*x, beds={"ward": 0, "intensive care": 1}); assert a.answer == "ward" and "no free place" in a.text() and "Intensive care has room" in a.text() and a.numbers["place_held"] == "intensive care"
    b = P(*x, beds={"ward": 0, "intensive care": 0}); assert b.answer == "ward" and b.numbers["place_held"] is None and "Don't send this person home" in b.text()
def test_the_last_bed_goes_to_the_person_at_most_risk():
    q = P.queue({"a": ([84, 95, 60], HOME), "b": ([88, 95, 60], HOME), "c": ([62, 99, 40], HOME)}, beds={"ward": 1, "intensive care": 0}); assert [n for n, _ in q] == ["b", "a", "c"] and q[0][1].numbers["bed_free"] and not q[1][1].numbers["bed_free"] and q[2][1].answer == "home"
def test_someone_it_cant_rank_is_seen_first_not_last(): assert P.queue({"ill": ([115, 89, 80], HOME), "blank": ([90, nan, 60], HOME)})[0][0] == "blank"
def test_no_hidden_number_for_urgency(): assert "urgency" not in P([82, 96, 60], HOME, UP).numbers

# --- 3. How much, when, how long ---
def test_climbing_again_after_a_dose_change_is_noticed():
    t, v = [0, 3, 6, 9, 12, 15], [70, 58, 40, 36, 41, 47]                     # the limit is 50. One line through all of it falls
    told = H(t, v, changed_at=[4]); assert told.answer == "check_sooner" and told.numbers["readings_used"] == 4
    guess = H(t, v); assert guess.answer == "check_sooner" and "Did the dose or anything else change?" in guess.unknown[0]
def test_too_early_to_judge_a_change(): a = H([0, 3, 6, 9], [60, 62, 61, 44], changed_at=[7]); assert a.answer == "too_soon" and a.next_steps
def test_still_past_the_limit_twice_after_a_change(): assert H([0, 3, 6, 9], [70, 72, 60, 58], changed_at=[4]).answer == "change_now" and H([0, 3, 6], [70, 72, 60], changed_at=[4]).answer == "repeat"
def test_steady_people_arent_alarmed_often():
    r = np.random.default_rng(5); a = [H(range(0, 18, 3), 30 + r.normal(0, 2, 6)).answer for _ in range(400)]; assert np.mean([x != "keep_going" for x in a]) < .06
def test_bad_readings_stop_it(): assert H([0, 3, 6], [40, nan, 42]).answer == "need_facts"

# --- 4. Has it changed ---
def test_nobody_guesses_how_much_a_test_swings():
    with pytest.raises(ValueError, match="swing"): HasItChanged("anything")
    with pytest.raises(ValueError, match="your own lab"): HasItChanged.from_table("creatinine-serum")
    with pytest.raises(ValueError, match="ferritin"): HasItChanged.from_table("ferritin", test_noise=3)
def test_the_open_table_gives_each_test_its_own_swing():
    c, t = HasItChanged.from_table("creatinine-serum", "mg/dL", test_noise=3), HasItChanged.from_table("TSH", "", test_noise=3); assert c.natural_swing < 6 < t.natural_swing and "10." in c.source
    assert c.check(1., 1.25)["real"] and not t.check(1., 1.25)["real"]
def test_a_big_fall_can_be_real_even_when_a_test_swings_a_lot(): c = HasItChanged("x", "", 5, 40); assert c.check(100, 20)["real"] and c.check(20, 100)["real"] and c.check(100, 20)["needed"] == pytest.approx(66.2, abs=1)
def test_zero_to_begin_with_is_not_a_crash(): assert HasItChanged("x", "", 5, 5).check(0, 3)["real"] is None

# --- 5. Is another test worth it ---
@pytest.mark.parametrize("p,want", [(nan, "need_facts"), (None, "need_facts"), ("", "need_facts"), (30, "check_facts"), (-.1, "check_facts"), ("high", "check_facts"), (True, "check_facts")])
def test_a_blank_chance_never_says_do_the_test(p, want): a = A(p); assert a.answer == want and a.unknown
def test_certain_chances_dont_crash(): t = AnotherTest("scan", "it", .9, 1., 4, 1); assert t(0.).answer == "skip_dont_treat" and t(1.).answer == "skip_treat"
def test_impossible_tests_are_refused():
    for s in (1.2, nan, -.1):
        with pytest.raises(ValueError): AnotherTest("scan", "it", s, .9, 4, 1)
def test_a_person_with_a_blank_fact_isnt_given_a_chance(): X, y = f.people(1500, 1); C, d = f.people(800, 2); m = RiskNow(f.NAMES, f.UNITS).fit(X, y == "condition A", C, d == "condition A"); assert A.for_person(m, [101, nan, 0, 500], answer=True).answer == "need_facts" and A.for_person(m, [101, 50, 0, 500], answer=True).answer in ("do_test", "skip_treat")

# --- 6 and 7. What is wrong ---
def test_a_test_that_changes_nothing_isnt_suggested():
    w = WhatIsWrong(W.risk, tests={"reassuring test": {"condition A": .95, "condition B": .6, "condition C": .6}}); assert w.best_test({"condition A": .9, "condition B": .05, "condition C": .05}) is None      # it removes doubt, but A leads either way
def test_what_a_mistake_costs_can_make_a_test_worth_it():
    p = {"condition A": .2, "condition B": .8, "condition C": 0.}; t = {"a test": {"condition A": .9, "condition B": .4, "condition C": .4}}; assert WhatIsWrong(W.risk, t).best_test(p) is None
    m = {"treat as A": {"condition A": 0, "condition B": 1, "condition C": 1}, "treat as B": {"condition A": 10, "condition B": 0, "condition C": 1}}; assert WhatIsWrong(W.risk, t, mistakes=m).best_test(p)[0] == "a test"      # missing A is ten times worse
def test_one_blank_doesnt_stop_everything():
    a = W([103, 45, 0, nan]); assert a.answer == "one_answer" and "condition A" in a.headline and "fluid" in a.unknown[0]
    b = W([99.5, 52, nan, 380]); assert b.answer == "need_facts" and "could be" in b.headline and len(b.numbers["still_possible"]) > 1
def test_answers_with_a_blank_still_keep_the_promise():
    X, y = f.people(500, 33); r = np.random.default_rng(1); ok = []
    for x, t in zip(X, y): x = x.copy(); x[r.integers(4)] = np.nan; ok.append(t in W(x).numbers["still_possible"] or not W.risk.fits(np.nan_to_num(x, nan=50))) if "still_possible" in W(x).numbers else None
    assert np.mean(ok) > .88
def test_none_of_these_is_an_answer():
    """An invented fourth illness it was never taught: no fever, young, no fall, yet a lot of fluid."""
    r = np.random.default_rng(4); n = 200; D = np.column_stack([r.normal(97.8, .5, n), r.normal(32, 8, n), np.zeros(n), r.normal(680, 50, n)]); a = [W(x) for x in D]; assert np.mean([v.answer in ("none_fit", "outside_experience") for v in a]) > .6      # it notices about two in three, not all
    assert "none of" in next(v for v in a if v.answer == "none_fit").headline
    X, _ = f.people(1000, 8); assert np.mean([not any(W.risk.fits(x).values()) for x in X]) < .02                  # and rarely said of people who do have one of the three
def test_two_at_once():
    r = np.random.default_rng(3); n = 6000; a, b = r.random(n) < .3, r.random(n) < .3; X = np.column_stack([r.normal(98.6 + 3 * a, .7), r.normal(10 + 8 * b, 2)]); k = 4000
    one = lambda y: RiskNow(["temperature", "marker"]).fit(X[:k], y[:k].astype(int), X[k:], y[k:].astype(int)); y = np.where(a, "A", np.where(b, "B", "neither")); w = WhatIsWrong(RiskNow(["temperature", "marker"]).fit(X[:k], y[:k], X[k:], y[k:]), separate={"A": one(a), "B": one(b)})
    both = w([101.9, 18.5]); assert both.answer == "more_than_one" and "A and B" in both.headline; assert w([101.9, 10]).answer == "one_answer"
    assert "two illnesses at once" in " ".join(W([103, 45, 0, 700]).next_steps)                                  # without `separate` it can't see two, and says so

# --- 8. The words ---
TWO = [_s("attribution", "The age of 81 years raises the risk.", ["age"], "raises"), _s("attribution", "The creatinine of 2.1 mg raises the risk.", ["creatinine"], "raises")]
@pytest.mark.parametrize("bad", ["The age of 2.1 years raises the risk. The creatinine of 81 mg raises the risk.", "The age of 81 years raises the risk. The creatinine of 2.1 mg raises the risk. The diabetes is poorly controlled.", "The age of 81 years raises the risk. The creatinine of 2.1 mg hardly raises the risk."])
def test_swapped_numbers_and_added_facts_are_caught(bad): assert check_statements(bad, TWO) and write_checked(TWO, lambda p: bad)["source"] == "fixed sentences"
def test_another_order_is_fine(): g = "The creatinine of 2.1 mg raises the risk, and the age of 81 years raises the risk."; assert check_statements(g, TWO) == [] and write_checked(TWO, lambda p: g)["source"] == "language model"
def test_the_first_example_is_just_as_strict():
    e = {"outcome": "Chance of it", "risk_percent": 42.0, "answer": "yes", "error_rate_percent": 10, "factors": [{"name": "age", "value": 81.0, "unit": "years", "direction": "raises"}, {"name": "creatinine", "value": 2.1, "unit": "mg", "direction": "raises"}], "unusual": []}
    good = "The model puts the chance at 42.0%. The age of 81.0 years raises the risk. The creatinine of 2.1 mg raises the risk."; assert check_note(good, e) == [] and check_note(good.replace("81.0", "X").replace("2.1", "81.0").replace("X", "2.1"), e) and check_note(good + " The patient has diabetes.", e)
def test_a_follow_up_cant_bring_in_a_new_fact():
    import json; q = "Why?"; say = lambda n: lambda p: json.dumps({"note": n, "used": TWO[0]["plain"]})
    assert answer_question(q, TWO, say("The age pushed it up."))["source"] == "language model"; assert all(answer_question(q, TWO, say(n))["source"] == "fixed sentences" for n in ("The age and the diabetes pushed it up.", "The age of 2.1 pushed it up."))

"""The kit: right when we know the truth, honest when it can't help, and never ahead of a safety rule. All people are invented."""
import json, pathlib, re, sys
import numpy as np, pytest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from load import load
K = load("which-treatment"); M, L1, L2, L3, P = K.make_patients, K.layer1_base, K.layer2_xai, K.layer3_words, K.proof
CLEAR = ([71, 150, 14.0, 1, 150], {"allergy_a": False, "brain_bleed": False})


@pytest.fixture(scope="module")
def kit(): k = K.Kit().fit(M.cohort(), M.trial_one()); P.prove(k, M.trial_two()); return k
@pytest.fixture(scope="module")
def same(): k = K.Kit(copies=10).fit(M.cohort(world="same"), M.trial_one(world="same")); P.prove(k, M.trial_two(world="same")); return k
def asked(k, **over): return {**k.spec["minds"], **over}


# --- Step 1: facts ---
@pytest.mark.parametrize("i,v,want", [(2, 140, "check_facts"), (0, -5, "check_facts"), (3, 2, "check_facts"), (1, None, "need_facts"), (4, float("nan"), "need_facts"), (1, "high", "check_facts"), (0, 19, "outside_experience"), (4, 399, "outside_experience")])
def test_bad_facts_stop_everything(kit, i, v, want):
    x = list(CLEAR[0]); x[i] = v; a = kit(x, CLEAR[1]); assert a.answer == want and a.unknown and "best" not in a.numbers and "leans" not in a.text()
def test_wrong_units_are_named_but_never_converted(kit): a = kit([71, 150, 140, 1, 150], CLEAR[1]); assert "looks like g/L" in a.text() and "14.0" in a.text() and "chances" not in a.numbers
def test_an_odd_mix_of_ordinary_facts_is_noticed():
    r = np.random.default_rng(0); a = r.normal(size=5000); S = np.column_stack([50 + 10 * a, 50 + 10 * a + r.normal(size=5000)]); spec = [{"name": n, "unit": "units", "possible": [0, 100]} for n in ("one", "two")]
    assert not L1.check_facts(spec, [65, 65], S) and L1.check_facts(spec, [65, 35], S)[0]["kind"] == "unlike"

# --- Step 2: safety rules ---
def test_rules_win_and_silence_is_not_a_no(kit):
    a = kit(CLEAR[0], {"allergy_a": False, "brain_bleed": True}); assert a.numbers["best"] != "medicine B" and "Medicine B is ruled out" in a.text()
    b = kit(CLEAR[0], {"allergy_a": False}); assert b.answer == "need_facts" and "bleed in the brain" in b.unknown[0]; assert "ahead" not in b.text() and "%" not in b.text() and "Out of 100" not in b.text()      # no hint of a winner yet
def test_everything_else_ruled_out_leaves_one(kit): a = kit(CLEAR[0], {"allergy_a": True, "brain_bleed": True}); assert a.answer == "one_option" and a.numbers["best"] == "no new medicine"

# --- Steps 3 to 6: the sums, against the hidden truth ---
def test_risk_is_right_even_though_some_die_of_something_else_first(kit):
    X = M.people(4000, 77, trial=False)["X"]; t = M.true_chance(X, 0, "a serious event"); p = kit.risks.model_["a serious event"].by(X, 24.); assert abs(p.mean() - t.mean()) < .02 and abs(p - t).mean() < .03
def test_many_deaths_from_something_else_dont_inflate_the_risk():
    """If half the people die of something else, counting them as "left early" would call the risk 51%. The truth is 32%."""
    r = np.random.default_rng(4); n = 5000; X = r.normal(size=(n, 1)); t, d = r.exponential(1 / .03, n), r.exponential(1 / .05, n); T = np.minimum(np.minimum(t, d), 24.); what = np.where(t <= np.minimum(d, 24), 1, np.where(d <= 24, 2, 0)); truth = .03 / .08 * (1 - np.exp(-.08 * 24))
    R = L1.Risks(["k"], {}, 24., copies=0).fit({"X": X, "outcomes": {"it": (T, what)}}, ["it"]); y, w = L1.known_by((T, what), 24.); assert R.model_["it"].by(X, 24.).mean() == pytest.approx(truth, abs=.02) and np.average(y, weights=w) == pytest.approx(truth, abs=.02)
def test_the_range_on_the_card_is_the_95_percent_one(kit):
    a = kit(*CLEAR); W = kit.worlds(np.array(CLEAR[0], float))
    for o in kit.options:
        for h in kit.measured: _, lo, hi = a.numbers["chances"][o][h]; assert np.mean((W[o][h] >= lo) & (W[o][h] <= hi)) == pytest.approx(.95, abs=.003)
def test_finds_a_real_difference_and_sizes_it(kit):
    e = kit.effects[kit.main]; assert e.by_facts and not e.by_risk; hi, lo = (L2.benefit_reason(kit, [68, 142, 13.4, 0, k], "medicine B") for k in (150, 60)); t = lambda k: 1 - .62 * np.exp(-.42 * (k - 100) / 30)
    assert hi["low"] < t(150) < hi["high"] and lo["low"] < t(60) < lo["high"] and hi["here"] > lo["here"] + .3 and L2.benefit_reason(kit, CLEAR[0], "medicine A") is None
def test_it_picks_well_for_people_it_never_saw(kit):
    X = M.people(3000, 78)["X"]; m = kit.spec["minds"]; B = np.array([m["a serious event"] * M.true_chance(X, k, "a serious event") + m["a major bleed"] * M.true_chance(X, k, "a major bleed") + 5 * [0, .05, .10][k] for k in range(3)]); c = kit.choose(X); lost = B[c, np.arange(3000)] - B.min(0); assert lost.mean() < 1. and B[2].mean() - B[c, np.arange(3000)].mean() > 2      # within 1 point of perfect, and well ahead of medicine B for all
def test_no_false_alarms_when_everyone_gains_the_same():
    """The main guard against invented personal benefit: 300 trials with no difference in them."""
    r = np.random.default_rng(5); hits = 0
    for _ in range(300):
        n = 1500; X = r.normal(size=(n, 1)); lp = -1.2 + .6 * X[:, 0]; arm = r.integers(0, 3, n); y = r.random(n) < L1.to_p(lp + np.array([0, -.3, -.5])[arm]); hits += L1.Effect(["none", "A", "B"], ["k"], [("B", "k")]).fit(lp, X, arm, (np.full(n, 24.), y * 1), 24.).differs()
    assert hits / 300 < .09      # aims for 5 in 100
def test_people_who_leave_early_are_stood_in_for():
    r = np.random.default_rng(3); n = 40000; t = r.exponential(50, n); c = r.exponential(40, n); y, w = L1.known_by((np.minimum(t, c), (t <= c) * 1), 24.); assert np.average(y, weights=w) == pytest.approx(1 - np.exp(-24 / 50), abs=.01) and y.mean() < .36
def test_a_paper_is_enough_but_claims_less():
    s = json.loads((pathlib.Path(K.__file__).parent / "kit.json").read_text()); s["published_effects"] = {"a serious event": {"medicine A": [.75, .66, .85], "medicine B": [.62, .54, .71]}, "a major bleed": {"medicine A": [1.5, 1.1, 2.0], "medicine B": [2.6, 2.0, 3.4]}}
    k = K.Kit(s, copies=10).fit(M.cohort()); a = k(*CLEAR, asked(k)); assert "from a paper" in a.text() and not a.numbers["differs"] and "Nobody has checked" in " ".join(a.numbers["cautions"]); c = a.numbers["chances"]; assert np.log1p(-c["medicine A"][k.main][0]) / np.log1p(-c["no new medicine"][k.main][0]) == pytest.approx(.75, abs=.001)
def test_what_they_mind_can_change_the_answer(kit): a = kit(*CLEAR, asked(kit)); b = kit(*CLEAR, asked(kit, **{"a serious event": 10, "a major bleed": 100})); assert a.numbers["best"] == "medicine B" and b.numbers["best"] != "medicine B" and "Nobody has asked" not in " ".join(a.numbers["cautions"])
def test_a_lead_too_small_to_matter_is_a_close_call(kit): a = kit(*M.EXAMPLES["K low, easy to bleed"]); assert a.answer == "close_call" and a.numbers["lead"] < .01 and a.headline.startswith("Little to choose")

def test_sure_is_the_share_of_worlds_it_wins_in():
    r = np.random.default_rng(1); a = r.normal(.30, .02, 4000); W = {"one": {"it": a}, "two": {"it": a + np.where(np.arange(4000) < 1000, -.05, .05)}}; w = L1.Weigh({"it": 100}, W).weigh({"one": {"it": .30}, "two": {"it": .325}}); assert w["sure"] == .75 and w["close"] and w["why_close"] == "unsure"; assert not L1.Weigh({"it": 100}, W, sure_enough=.7).weigh({"one": {"it": .30}, "two": {"it": .325}})["close"]

# --- Is it worth using? ---
def test_what_was_seen_matches_the_hidden_truth(kit):
    T = M.trial_two(); p = kit.chances(T["X"], "no new medicine")[kit.main] - kit.chances(T["X"], "medicine B")[kit.main]; cut = np.quantile(p, [0, 1 / 3, 2 / 3, 1]); g = np.clip(np.searchsorted(cut, p, side="right") - 1, 0, 2); t = lambda k: M.true_chance(T["X"], k, kit.main, higher=1.25)
    for j, r in enumerate(kit.proof_["promised_and_seen"]["medicine B"]): true = (t(0) - t(2))[g == j].mean(); wide = r["high"] - r["low"]; assert abs(r["seen"] - true) < .8 * wide      # about three standard errors
    assert kit.proof_["promised_and_seen"]["medicine B"][2]["seen"] > .1
def test_it_must_beat_giving_everyone_the_same(kit, same):
    assert kit.proof_["verdict"] == "clear gain" and kit.proof_["against"] == "medicine B" and same.proof_["verdict"] == "no clear gain"
    a = same(*CLEAR, asked(same)); assert "no better than giving everyone medicine B" in " ".join(a.numbers["cautions"]) and "checked" not in a.numbers
def test_no_personal_benefit_is_claimed_without_proof(same): assert not same.effects[same.main].differs() and all("take away" not in s["plain"] for x, f in M.EXAMPLES.values() for s in same(x, f).why)
def test_it_notices_a_place_where_it_underestimates(kit): assert kit.proof_["groups"]["everyone"]["low"] > 1 and "Adjust it to the local rate" in " ".join(kit(*CLEAR).numbers["cautions"])
def test_bad_data_shows_up_in_the_unrelated_outcome(kit):
    T = M.trial_two(); assert P.nothing_where_nothing_should_be(kit, T, "a broken wrist") > .05; r = np.random.default_rng(0); T["arm"] = np.where((T["outcomes"]["a broken wrist"][1] == 1) & (r.random(6000) < .5), 2, T["arm"]); assert P.nothing_where_nothing_should_be(kit, T, "a broken wrist") < .001      # records that leak the outcome into the choice

# --- Layer 2 ---
def test_reasons_are_about_risk_and_say_so(kit): R = [s for s in kit(*CLEAR).why if s["kind"] == "attribution"]; assert R and all(s["plain"].endswith("the risk of a serious event.") for s in R)
def test_the_flip_really_flips(kit):
    x = list(CLEAR[0]); c = L2.what_flips_it(kit, x, kit.options, kit.spec["minds"]); i = kit.names.index(c["name"]); x[i] = c["to"]; assert kit.options[int(kit.choose(x)[0])] == c["then"] != "medicine B"
def test_reasons_survive_a_refit(kit): r = L2.report(kit, M.trial_two()["X"]); assert r["SHAP values add up (largest gap)"] < 1e-9 and r["Top reason survives a refit on resampled people"] > .6

# --- Layer 3 ---
def S(k): return k(*CLEAR, asked(k)).why, k.names + k.options + [k.main] + k.harms
def test_honest_rewording_passes(kit):
    w, n = S(kit); plain = " ".join(s["plain"] for s in w); assert L3.strict_check(plain, w, n) == []; assert L3.strict_check(plain.replace("Out of 100 people like this, about", "Of 100 people like this, roughly").replace("raises the risk", "increases the risk").replace(". The marker", ", and the marker"), w, n) == []; assert L3.strict_check(" ".join(s["plain"] for s in w[::-1]), w, n) == []      # another order is fine
@pytest.mark.parametrize("old,new", [("about {none} have", "about {b} have"), ("medicine A and about {b} with medicine B", "medicine B and about {b} with medicine A"), ("raises the risk", "lowers the risk"), ("150 units raises", "{none} units raises"), ("Having a past event", "Poorly controlled diabetes"), ("is likely to", "will not"), ("The marker K of 150 units raises the risk of a serious event.", ""), ("of a serious event.", "of a serious event, so start medicine B today."), ("medicine B is likely", "medicine A is likely"),
    # a looser checker let these through: every one is built from our own words
    ("with no new medicine, about {a} with medicine A and about {b}", ". With no new medicine, about {a}. With medicine A, about {b}"), ("likely to take away {cut}% of the risk", "likely to have {cut}% of the risk"), ("about {none} have", "over {none} have"), ("about {none} have", "about 4,8 have"), ("150 units", "15,0 units"), ("{lo}% to {hi}%", "{hi}% to {lo}%"), ("The marker K", "现在开始用药物B。The marker K"), ("about {none} have", "about {none}½ have"), ("24 months", "48 months"), ("raises the risk", "raises and lowers the risk"), ("of a serious event.", "of a serious event")])
def test_false_notes_are_caught(kit, old, new):
    c = kit(*CLEAR).numbers; r = lambda v: round(100 * v); f = dict(none=r(c["chances"]["no new medicine"][kit.main][0]), a=r(c["chances"]["medicine A"][kit.main][0]), b=r(c["chances"]["medicine B"][kit.main][0]), cut=r(c["benefit_reason"]["here"]), lo=r(c["benefit_reason"]["low"]), hi=r(c["benefit_reason"]["high"])); old, new = old.format(**f), new.format(**f)
    w, n = S(kit); plain = " ".join(s["plain"] for s in w); assert old in plain; bad = plain.replace(old, new, 1); assert L3.strict_check(bad, w, n); assert L3.say(w, n, lambda p: bad)["source"] == "fixed sentences"
def test_a_silent_or_broken_language_model_changes_nothing(kit): w, n = S(kit); assert all(L3.say(w, n, lambda p, v=v: v)["source"] == "fixed sentences" for v in ("", None, 7))
def test_swapped_numbers_are_caught():
    w = L3._s("x", "The age of 81 years raises the risk.", []), L3._s("x", "The creatinine of 2.1 mg raises the risk.", []); n = ["age", "creatinine"]; assert L3.strict_check("The age of 2.1 years raises the risk. The creatinine of 81 mg raises the risk.", w, n) and not L3.strict_check("The creatinine of 2.1 mg raises the risk, and the age of 81 years raises the risk.", w, n)

def test_no_sentence_can_lose_its_meaning(kit):
    a = kit(CLEAR[0], {"allergy_a": False, "brain_bleed": True}); plain = a.note()["note"]; assert all(a.note(lambda p, o=o, n=n: plain.replace(o, n))["source"] == "fixed sentences" for o, n in (("is ruled out", "is in"), ("was yes", "was no"), ("is ruled out", "is for this person")))
def test_harm_from_a_medicine_is_said_out_loud(kit):
    b = {"option": "medicine B", "facts": ["marker K"], "average": .35}; w = lambda **v: L3._benefit(kit, [60, 140, 13, 0, 25], {**b, **v})["plain"]
    assert "likely to add 30% to the risk" in w(here=-.3, low=-.6, high=-.05) and "could also add 10%" in w(here=.1, low=-.1, high=.3) and "likely to take away 50%" in w(here=.5, low=.4, high=.6)
def test_the_average_it_quotes_is_the_trial_average(kit):
    X = kit.seen_; true = 1 - M.true_chance(X, 2, kit.main).mean() / M.true_chance(X, 0, kit.main).mean(); got = L2.benefit_reason(kit, CLEAR[0], "medicine B")["average"]; assert abs(got - true) < .08
def test_the_sentence_and_the_table_agree(kit):
    a = kit(*CLEAR); b, c = a.numbers["benefit_reason"], a.numbers["chances"]; assert b["here"] == pytest.approx(1 - c["medicine B"][kit.main][0] / c["no new medicine"][kit.main][0])


# --- Settings and answers that could switch safety off in silence ---
@pytest.mark.parametrize("v", ["yes", "Yes", "true", "1", 1, 2, 0, "", "no", [], [True], {"value": True}, float("nan"), None])
def test_only_a_real_yes_or_no_answers_a_safety_question(kit, v): a = kit(CLEAR[0], {"allergy_a": False, "brain_bleed": v}); assert a.answer == "need_facts" and "best" not in a.numbers
def test_numpy_answers_count(kit): assert "medicine B" in kit(CLEAR[0], {"allergy_a": np.False_, "brain_bleed": np.True_}).numbers["barred"]
def spec(**over): return {**json.loads((pathlib.Path(K.__file__).parent / "kit.json").read_text()), **over}
@pytest.mark.parametrize("over", [{"rules": {"Medicine B": [{"ask": "?", "fact": "brain_bleed", "stops_when": True}]}}, {"rules": {"medicine B": [{"ask": "?", "fact": "brain_bleed", "stops_when": "yes"}]}}, {"minds": {"a serious event": 100}}, {"minds": {"a serious event": -5, "a major bleed": 70, "tiredness from the medicine": 5}}, {"options": [{"name": "no new medicine"}, {"name": "medicine A", "harms": {"tiredness from the medicine": .05}}, {"name": "medicine B"}]}, {"may_differ_by": [{"option": "medicine B", "fact": "marker K"}]}])
def test_slips_in_the_settings_stop_the_kit(over):
    with pytest.raises(ValueError, match="needs fixing"): K.Kit(spec(**over))
@pytest.mark.parametrize("m", [{"a serious event": -50}, {"a serious event": float("nan")}, {"a serious event": 1000}, {"a serious event": True}, {"major bleed": 100}])
def test_wishes_must_make_sense(kit, m):
    with pytest.raises(ValueError, match="minds"): kit(*CLEAR, m)
def test_half_asked_is_not_asked(kit): assert "how much they mind a major bleed" in " ".join(kit(*CLEAR, {"a serious event": 100}).numbers["cautions"]) and "Nobody has asked this person what" in " ".join(kit(*CLEAR, {}).numbers["cautions"])
def test_a_missing_figure_is_never_read_as_no_effect():
    with pytest.raises(ValueError, match="No published effect for medicine B"): K.Kit(spec(published_effects={"a serious event": {"medicine A": [.75, .66, .85]}, "a major bleed": {"medicine A": [1, 1, 1], "medicine B": [1, 1, 1]}}), copies=2).fit(M.cohort(800))
def test_it_wont_look_further_ahead_than_anyone_was_followed():
    with pytest.raises(ValueError, match="nobody was followed past"): K.Kit(spec(horizon=60), copies=2).fit(M.cohort(800), M.trial_one(800))

# --- Honest sums ---
def test_no_false_alarms_through_the_whole_pipeline():
    """The earlier test hands over the true risk. This one learns it, from a cohort where K matters MORE than in the trial. Without the named fact's own column, this failed most of the time."""
    hits = 0
    for s in range(60):
        C = M.cohort(1500, 900 + s, "same"); r = np.random.default_rng(s); C["X"][:, 4] = np.clip(C["X"][:, 4] + 0, 5, 230); t, e = C["outcomes"]["a serious event"]; keep = ~((e == 1) & (C["X"][:, 4] < 100) & (r.random(1500) < .5)); C = {"X": C["X"][keep], "outcomes": {"a serious event": (t[keep], e[keep])}}
        T = M.trial_one(3000, 5000 + s, "same"); R = L1.Risks(M.NAMES, {}, 24., copies=0).fit(C, ["a serious event"]); hits += L1.Effect(["a", "b", "c"], M.NAMES, [("c", "marker K")]).fit(R.lp(T["X"], "a serious event"), T["X"], T["arm"], T["outcomes"]["a serious event"], 24.).differs()
    assert hits <= 9      # 5 in 100 is the aim, so about 3
def test_the_ranges_hold_the_truth(kit):
    inside, wide = [], []
    for x in M.people(40, 79)["X"]:
        W = kit.worlds(x, 400); wide.append(np.ptp(np.percentile(W["medicine B"][kit.main], [2.5, 97.5]))); inside += [lo <= M.true_chance(x, k, h)[0] <= hi for k, o in enumerate(kit.options) for h in kit.measured for lo, hi in [np.percentile(W[o][h], [2.5, 97.5])]]
    assert .8 < np.mean(inside) and .03 < np.mean(wide) < .25      # one trial, so its errors are shared between people
def test_the_flip_still_flips_as_printed(kit):
    n = 0
    for x in M.people(30, 80)["X"]:
        c = L2.what_flips_it(kit, x, kit.options, kit.spec["minds"])
        if c: z = x.copy(); z[kit.names.index(c["name"])] = float(c["shown"]); n += 1; assert kit.options[int(kit.choose(z)[0])] == c["then"]
    assert n > 10
def test_failed_checks_reach_the_doctor(kit):
    import copy; P = kit.proof_
    try:
        kit.proof_ = {**P, "unrelated_p": 1e-9}; a = kit(*CLEAR); assert "checked" not in a.numbers and "don't look right" in " ".join(a.numbers["cautions"])
        kit.proof_ = {**P, "groups": {**P["groups"], "group two": {"ratio": 2.5, "low": 2.2, "high": 2.9}}}; assert "missed more people in group two" in " ".join(kit(*CLEAR).numbers["cautions"])
        kit.proof_ = {**P, "verdict": "worse"}; assert "worse than giving everyone" in " ".join(kit(*CLEAR).numbers["cautions"])
        kit.proof_ = {**P, "promised_and_seen": {"medicine B": [{"missed": True}]}}; assert "didn't do what this tool promised" in " ".join(kit(*CLEAR).numbers["cautions"])
    finally: kit.proof_ = P
def test_the_check_is_only_claimed_for_the_wishes_it_used(kit): assert "starting wishes, not this person's" in " ".join(kit(*CLEAR, asked(kit, **{"a major bleed": 90})).numbers["cautions"])
def test_the_proof_matches_the_hidden_truth(kit):
    T = M.trial_two(); c = kit.choose(T["X"]); i = np.arange(len(c)); f = lambda what: np.array([M.true_chance(T["X"], k, what, higher=1.25) for k in range(3)]); m = {"a serious event": 1., "a major bleed": .7}; true = sum(w * (f(h)[2] - f(h)[c, i]).mean() for h, w in m.items()) + .05 * (.10 - np.array([0, .05, .10])[c].mean()); assert kit.proof_["low"] < true < kit.proof_["high"] and sum(m[h] * v for h, v in kit.proof_["fewer"].items()) == pytest.approx(kit.proof_["gain"] - .05 * (.10 - np.array([0, .05, .10])[c].mean()), abs=1e-6)

# --- Screen and connection ---
CTX = {"patientId": "p1"}
def obs(code, when="2026-11-01", status="final", who="p1", **v): return {"resource": {"resourceType": "Observation", "status": status, "subject": {"reference": f"Patient/{who}"}, "effectiveDateTime": when, "code": {"coding": [{"code": code}]}, **v}}
def q(v, u, **k): return {"valueQuantity": {"value": v, "unit": u, **k}}
NO = obs("brain_bleed", valueBoolean=False); FACTS = [obs("example-age", **q(71, "years")), obs("example-sbp", **q(150, "mmHg")), obs("example-hb", **q(14, "g/dL")), obs("example-past", valueBoolean=True), obs("example-k", **q(150, "units")), obs("allergy_a", valueBoolean=False)]
NOW = K.connect.datetime(2026, 12, 31, tzinfo=K.connect.timezone.utc)
def read(k, rows): return K.connect.facts_from(k, {"entry": rows}, "p1", NOW)
def ask(k, rows, ctx=CTX): return K.connect.respond(k, {"hook": "order-select", "context": ctx, "prefetch": {"facts": {"resourceType": "Bundle", "entry": rows}}})["cards"][0]
def without(code): return [r for r in FACTS if r["resource"]["code"]["coding"][0]["code"] != code]
def test_a_record_system_gets_a_card(kit):
    c = ask(kit, FACTS + [NO]); assert c["summary"] == "This leans towards medicine B." and len(c["summary"]) <= 140 and c["indicator"] == "info" and c["source"]["label"] and "suggestions" not in c and "Be careful" in c["detail"]; d = K.connect.discovery(kit)["services"][0]; assert d["id"] == "which-treatment" and "brain_bleed" in d["prefetch"]["facts"]; json.dumps(c)
def test_a_card_that_says_stop_looks_like_a_warning(kit): assert all(K.connect.to_card(kit, kit(x, CLEAR[1]))["indicator"] == "warning" for x in ([71, 150, 140, 1, 150], [71, 150, 14, 1, 399]))
def test_a_disagreement_between_methods_is_said(kit):
    keep = kit.second_
    try: kit.second_ = lambda Z: np.array([[.1], [.5], [.9]]) * np.ones(len(np.atleast_2d(Z))); assert "A second way of doing the sums leans towards no new medicine" in " ".join(kit(*CLEAR).numbers["cautions"])
    finally: kit.second_ = keep
def test_silence_in_the_record_is_asked_about(kit): assert "safety questions" in ask(kit, FACTS)["summary"] and "Not enough" in ask(kit, [])["summary"] and "didn't say which patient" in ask(kit, FACTS + [NO], {})["detail"]
def test_the_newest_finished_reading_wins(kit): assert read(kit, FACTS + [obs("example-k", "2026-12-01", **q(90, "units")), obs("example-k", "2026-12-20T10:00:00+00:00", "entered-in-error", **q(20, "units"))])[0][4] == 90
@pytest.mark.parametrize("row", [obs("example-hb", **q(140, "g/L")), obs("example-hb", **q(14, "g/dL", code="g/L")), obs("example-hb", **q(14, "g/dL", comparator=">")), obs("example-hb", "1994-01-01", **q(14, "g/dL")), obs("example-hb", "2099-01-01", **q(14, "g/dL")), obs("example-hb", "", **q(14, "g/dL")), obs("example-hb", "2026-12-01", "preliminary", **q(14, "g/dL")), obs("example-hb", who="someone-else", **q(14, "g/dL")), obs("example-hb", **q(14, "<img onerror=x> [Click](https://evil)"))])
def test_a_doubtful_reading_is_left_blank_with_a_reason(kit, row): x, _, bad = read(kit, without("example-hb") + [row, NO]); assert np.isnan(x[2]) and bad and "<" not in " ".join(bad) and "evil" not in " ".join(bad)
def test_two_readings_at_once_are_not_chosen_between(kit): x, _, bad = read(kit, FACTS + [obs("example-hb", **q(9, "g/dL"))]); assert np.isnan(x[2]) and "two different readings" in " ".join(bad)
@pytest.mark.parametrize("old", [obs("brain_bleed", "2019-01-01", valueBoolean=True), obs("brain_bleed", "", valueBoolean=True), obs("brain_bleed", "2026-12-01", "preliminary", valueBoolean=True)])
def test_one_yes_to_a_bleed_is_never_erased(kit, old): assert read(kit, FACTS + [NO, old])[1]["brain_bleed"] is True and "medicine A" in ask(kit, FACTS + [NO, old])["summary"]
def test_broken_messages_dont_crash_it(kit): [K.connect.respond(kit, {"context": CTX, "prefetch": p}) for p in (None, {}, {"facts": None}, {"facts": {"entry": None}}, {"facts": {"entry": [None, {}, {"resource": None}]}}, {"facts": {"entry": [obs("example-hb", None, valueQuantity=None)]}})]
def test_the_result_can_be_saved_without_ruled_out_options(kit):
    r = K.connect.risk_assessment(kit, kit(*CLEAR)); assert r["resourceType"] == "RiskAssessment" and len(r["prediction"]) == 9 and json.dumps(r); b = json.dumps(K.connect.risk_assessment(kit, kit(CLEAR[0], {"allergy_a": False, "brain_bleed": True}))); assert "with medicine B" not in b and "with medicine A" in b
def test_nothing_hints_at_a_winner_while_a_question_is_open(kit): a = kit(CLEAR[0], {"allergy_a": False}); h = K.card.page(kit, [("one", CLEAR[0], a)]); assert K.connect.risk_assessment(kit, a)["prediction"] == [] and 'data-lean=""' in h and not {"best", "order", "lead", "chances"} & set(a.to_dict()["numbers"])
def test_the_card_shows_the_same_numbers_as_the_answer(kit):
    a = kit(*CLEAR); h = K.card.page(kit, [("one", CLEAR[0], a)]); cells = re.findall(r'class="n">([^<]+)</span><span class="soft">([^<]*)', h); want = [K.card.num(a.numbers["chances"][o][t][0]) for t in [kit.main] + kit.harms for o in kit.options]; assert [c[0] for c in cells] == want and len(cells) == 9 and "<svg" not in h
    top, a1, b1 = (int(c[0]) for c in cells[:3]); assert cells[1][1] == f"{top - a1} fewer" and cells[2][1] == f"{top - b1} fewer" and "more" in cells[5][1] and cells[0][1] == ""
def test_ruled_out_options_cant_be_picked_and_the_answer_waits(kit):
    x, f = M.EXAMPLES["Safety rule"]; h = K.card.page(kit, [("one", x, kit(x, f))]); assert "data-first" in h and re.search(r"<section[^>]*data-answer[^>]*hidden", h) and re.search(r'data-pick="medicine B" disabled', h) and "(ruled out)" in h and 'data-o="Medicine B"' not in h and "Not for patients" in h
def test_the_page_opens_for_every_kind_of_answer(kit): h = K.card.page(kit, [(n, x, kit(x, f)) for n, (x, f) in [*M.EXAMPLES.items(), ("text", (["?", 1, 2, 3, None], {})), ("none safe", CLEAR)]]); assert h.count("data-person=") == 8
def test_nothing_safe_says_why():
    s = spec(); s["rules"]["no new medicine"] = [{"ask": "Is doing nothing unsafe?", "fact": "must_treat", "stops_when": True}]; k = K.Kit(s, copies=2).fit(M.cohort(800), M.trial_one(1500)); a = k(CLEAR[0], {"allergy_a": True, "brain_bleed": True, "must_treat": True}); assert a.answer == "none_safe" and len(a.why) == 3 and "chances" not in a.numbers and "Ruled out" in K.card.page(k, [("one", CLEAR[0], a)])
def test_nothing_typed_can_run_as_code(kit): s = kit.spec["title"]; kit.spec["title"] = "<script>alert(1)</script>"; h = K.card.page(kit, [("<b>", CLEAR[0], kit(*CLEAR))]); kit.spec["title"] = s; assert "<script>alert" not in h
def test_it_is_invented_and_says_so(kit): assert kit.spec["invented"] and all("invented" in " ".join(kit(x, f).numbers.get("cautions", ["invented"])) for x, f in M.EXAMPLES.values())

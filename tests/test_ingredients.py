"""Each ingredient, checked against an answer worked out another way."""
import numpy as np, pytest
from sklearn.metrics import roc_auc_score
import pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[1]), str(pathlib.Path(__file__).resolve().parents[1] / "examples")]
from cdss import *
from cdss.ingredients import black_box
import five_decisions as f

R = lambda s: np.random.default_rng(s)

def world(n, seed):  # one simple rule: risk rises with the first column, the second is noise
    r = R(seed); X = r.normal(size=(n, 3)); return X, (r.random(n) < 1 / (1 + np.exp(-(1.5 * X[:, 0] - 1)))).astype(int)

def test_risk_now_is_calibrated_and_keeps_its_promise():
    m = RiskNow(["a", "b", "c"]).fit(*world(4000, 1), *world(3000, 2)); X, y = world(6000, 3); p = m.chance(X)
    for a, b in ((0, .2), (.2, .5), (.5, 1)): k = (p >= a) & (p < b); assert abs(p[k].mean() - y[k].mean()) < .05
    for c in (0, 1): assert np.mean([c not in m.still_possible(x) for x in X[y == c][:800]]) < .14
    assert m.unusual([9, 0, 0]) == ["a"] and m.unusual([0, 0, 0]) == []

def test_the_black_box_has_to_earn_its_place():
    r = R(4); X = r.normal(size=(6000, 2)); y = (X[:, 0] * X[:, 1] > 0).astype(int); names = ["a", "b"]; A = X[:3000], y[:3000], X[3000:4000], y[3000:4000]   # no straight line can learn this
    s, b = RiskNow(names).fit(*A), RiskNow(names, {}, black_box()).fit(*A); assert choose_model(s.chance, b.chance, X[4000:], y[4000:])["use"] == "black box"
    s, b = RiskNow(["a", "b", "c"]).fit(*world(3000, 1), *world(1000, 2)), RiskNow(["a", "b", "c"], {}, black_box()).fit(*world(3000, 1), *world(1000, 2)); X, y = world(2000, 5); assert choose_model(s.chance, b.chance, X, y)["use"] == "readable"

def test_risk_later_counts_people_who_left_early():
    X, T, E, _ = f.later(6000, 11); m = RiskLater(["hr", "o2", "age"]).fit(X, T, E); Xn, _, _, h = f.later(6000, 12)
    for t in (6, 12, 24): assert abs(m.by(Xn, t).mean() - (1 - np.exp(-h * t)).mean()) < .03, t          # against the true answer
    assert roc_auc_score(1 - np.exp(-h * 24) > .3, m.by(Xn, 24)) > .95
    p = [m.by(Xn[:50], t) for t in (3, 6, 12, 24)]; assert all((b >= a - 1e-12).all() for a, b in zip(p, p[1:]))   # risk never falls with time

def test_trend_margin_is_honest():
    from scipy import stats
    r = R(6); inside = []
    for _ in range(3000): g = GettingWorse("x").fit(np.arange(7.), 10 + .8 * np.arange(7.) + r.normal(0, 1, 7)); m, s = g.at(9); inside.append(abs(17.2 + r.normal() - m) < stats.t.ppf(.95, 5) * s)
    assert .88 < np.mean(inside) < .92          # a 90% range should hold 9 new readings in 10
    g = GettingWorse("x", limit=20).fit([0, 1, 2, 3], [10, 12, 14, 16]); assert g.crosses(5) == pytest.approx(5) and g.real() and g.chance_past_limit(6) > .99
    assert GettingWorse("x", limit=20, bad="below").fit([0, 1, 2, 3], [30, 28, 26, 24]).crosses(5) == pytest.approx(5)
    assert GettingWorse("x", limit=20).fit([0, 1, 2, 3], [16, 14, 12, 10]).crosses(50) is None
    with pytest.raises(ValueError): GettingWorse("x").fit([0, 1], [1, 2])

def test_change_is_called_real_only_5_percent_of_the_time_when_nothing_changed():
    r = R(7); c = HasItChanged("x", "", 5, 5); s = np.hypot(.05, .05); a, b = 100 * r.normal(1, s, 8000), 100 * r.normal(1, s, 8000)
    assert .03 < np.mean([c.check(p, q)["real"] for p, q in zip(a, b)]) < .08 and c.check(100, 150)["real"]

def test_measures_a_circle():
    m = SeeAndMeasure("spot", (.5, .5)).measure(f.scan(700)); assert m["area_mm2"] == pytest.approx(175, rel=.06) and m["longest_mm"] == pytest.approx(2 * np.sqrt(175 / np.pi), rel=.08) and m["steady"]

@pytest.mark.parametrize("note,value", [("She fell at home.", True), ("No recent fall.", False), ("Denies any fall. Feels well.", False), ("Knee pain for a week.", None), ("No fever, but she tripped on Sunday.", True), ("Had no fall in May. Then fell yesterday.", True)])
def test_reads_facts_with_their_quote(note, value):
    g = ReadTheRecord({"fall": ["fell", "fall", "tripped"]}).read(note)["fall"]; assert g["value"] is value and (value is None or g["quote"] in note)

def test_language_model_answers_need_a_real_quote():
    r = ReadTheRecord({"fall": ["fall"], "fever": ["fever"]}); n = "She fell at home."
    ok = r.read(n, lambda p: '{"fall": {"value": true, "quote": "She fell at home"}, "fever": {"value": true, "quote": "temperature of 102"}}'); assert ok["fall"]["value"] is True and ok["fever"]["value"] is None
    for bad in ("not json", "[]", '{"fall": true}', '{"fall": {"value": "yes", "quote": "She fell"}}'): assert r.read(n, lambda p: bad)["fall"]["value"] is None

def test_weighing_follows_what_the_person_minds():
    o = {"tablet": {"stroke": .05, "bleed": .01}, "nothing": {"stroke": .10, "bleed": 0}}
    assert WeighItTogether({"stroke": 100, "bleed": 50}).weigh(o)["best"] == "tablet" and WeighItTogether({"stroke": 10, "bleed": 100}).weigh(o)["best"] == "nothing"
    t = WeighItTogether({"stroke": 30, "bleed": 100}).tipping_point(o, "stroke"); assert t["then"] == "nothing" and t["minds"] in (19, 20)   # .05 s = .01 x 100 gives s = 20
    assert WeighItTogether({"a": 100}).weigh({"x": {"a": (.10, .02, .18)}, "y": {"a": (.11, .03, .19)}})["close"]

"""The XAI methods, checked where the right answer is known. Then the tests of explanations, checked against explanations that are deliberately false."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import numpy as np, pytest
from cdss import Explainer, trust
from cdss.xai import concept_test, occlusion_map

r = np.random.default_rng(0); B = r.normal(size=(400, 4)); N = ["a", "b", "c", "d"]
line = lambda X: .2 * X[:, 0] - .1 * X[:, 1] + .5
sig = lambda X: 1 / (1 + np.exp(-(X[:, 0] + 3 * X[:, 1] - 2)))

def test_shap_matches_the_formula_for_a_straight_line():
    e = Explainer(line, B, N); x = np.array([2., 1, 5, -3]); s = e.shap(x); want = np.array([.2, -.1, 0, 0]) * (x - e.bg_.mean(0)); assert np.allclose(s["values"], want) and s["exact"] and s["answer"] == pytest.approx(line(x[None])[0])

def test_shap_shares_credit_equally_when_two_facts_only_work_together():
    s = Explainer(lambda X: (X[:, 0] > 0) * (X[:, 1] > 0) * 1., np.array([[-1., -1]]), ["a", "b"]).shap([1, 1]); assert np.allclose(s["values"], [.5, .5])

def test_shap_with_many_facts_still_adds_up_and_agrees_with_exact():
    B2 = r.normal(size=(60, 12)); w = np.arange(12) / 10; g = lambda X: np.tanh(X @ w / 3) + X[:, 0] * X[:, 11] / 5; x = r.normal(size=12); s = Explainer(g, B2, list("abcdefghijkl")).shap(x); assert not s["exact"] and s["answer"] == pytest.approx(g(x[None])[0])
    e = Explainer(sig, B, N); full = e.shap(B[0])["values"]; e2 = Explainer(lambda X: sig(X[:, :4]), np.hstack([B, np.zeros((400, 7))]), N + list("tuvwxyz")); assert np.allclose(e2.shap(np.r_[B[0], np.zeros(7)], 200)["values"][:4], full, atol=.03)

def test_lime_finds_the_slopes(): l = Explainer(line, B, N).lime([1, 1, 1, 1]); sd = B.std(0); assert np.allclose(l["slope_per_sd"], [.2 * sd[0], -.1 * sd[1], 0, 0], atol=.003) and l["fit"] > .99

def test_counterfactual_is_smallest_and_really_flips():
    e = Explainer(sig, B, N); c = e.counterfactual([0, 0, 0, 0]); assert [q["name"] for q in c["changes"]] == ["b"] and c["changes"][0]["to"] == pytest.approx(2 / 3, abs=.01) and sig(c["patient"][None])[0] >= .5
    assert [q["name"] for q in Explainer(sig, B, N, can_change=["a"]).counterfactual([0, .4, 0, 0])["changes"]] == ["a"]
    assert Explainer(lambda X: X[:, 0] * 0 + .1, B, N).counterfactual([0, 0, 0, 0]) is None and Explainer(sig, B, N, can_change=["c"]).counterfactual([0, 0, 0, 0]) is None

def test_rules_recover_a_rule(): q = Explainer(lambda X: np.where(X[:, 2] > .4, .9, .1), B, N).rules([0, 0, 1, 0]); assert q["agrees"] > .95 and q["path"][0]["name"] == "c" and q["path"][0]["over"] == pytest.approx(.4, abs=.15)
def test_importance_and_curve():
    e = Explainer(line, B, N); assert list(e.importance(B, line(B)))[:2] == ["a", "b"] and e.importance(B, line(B))["c"] == pytest.approx(0); c = e.curve("a"); assert np.allclose(np.diff(c["effect"]) / np.diff(c["at"]), .2)
def test_similar_ignores_facts_the_model_ignores(): e = Explainer(lambda X: X[:, 0], B, N); i = e.similar([1, 0, 0, 0], 5)["rows"]; assert set(i) == set(np.argsort(abs(B[:, 0] - 1))[:5])
def test_occlusion_finds_the_bright_spot():
    I = np.zeros((40, 40)); I[24:32, 8:16] = 1; H = occlusion_map(lambda q: q[24:32, 8:16].mean(), I, 8); assert H[24:32, 8:16].mean() > 10 * max(H[:16].mean(), 1e-9) and np.unravel_index(H.argmax(), H.shape)[0] >= 20
def test_concepts_that_matter_and_that_do_not():
    P = r.normal(size=(200, 16)); u, v = np.eye(16)[0], np.eye(16)[1]; head = lambda Z: np.tanh(Z[:, 0]) + .3 * np.sin(Z[:, 5]); S = lambda d: (r.normal(size=(80, 16)) + 3 * d, r.normal(size=(80, 16)))
    a, b = concept_test(*S(u), head, P), concept_test(*S(v), head, P); assert a["real"] and a["push"] > 0 and a["share_pushed_up"] > .95 and not b["real"]

def test_the_tests_catch_a_false_explanation():
    e = Explainer(sig, B, N); lie = lambda x: np.array([0, 0, 1., .5]); assert trust.adds_up(e, B[:10]) < 1e-9 and trust.deletion_test(e, B[:30])["passes"] and not trust.deletion_test(e, B[:30], lie)["passes"]
    assert trust.steadiness(e, B[:20]) > .8 and trust.steadiness(e, B[:20], lambda x: r.normal(size=4)) < .6
    assert trust.scrambled_model_test(e, lambda X: X[:, 2] * .1, B[:20]) < .5 and trust.scrambled_model_test(e, sig, B[:20]) > .99
def test_sentences_pass_the_checker():
    from cdss.translate import check_statements
    e = Explainer(sig, B, ["heart rate", "oxygen level", "age", "weight"], {"weight": "kg"})
    for x in B[:20]: s = e.statements(x, past=(sig(B) > .5)); assert check_statements(" ".join(k["plain"] for k in s), s) == []

import pathlib, sys
R = pathlib.Path(__file__).resolve().parents[1]; sys.path[:0] = [str(R), str(R / "examples")]
import numpy as np, pytest
from cdss.translate import *
from cdss.translate import check_statements
from engineer_to_doctor import gallery
G = gallery()

def test_every_kind_says_something():
    assert all(s for _, _, s in G) and len({k["kind"] for _, _, s in G for k in s}) == 5

def test_plain_statements_pass_their_own_check():
    for _, _, s in G: assert check_statements(" ".join(k["plain"] for k in s), s) == []

def test_counterfactual_really_crosses_the_line():
    f = lambda Z: 1 / (1 + np.exp(-(Z @ np.array([1.0, .2])))); x = np.array([1.0, 0.0])
    s = from_counterfactual(f, x, ["a level", "b level"], np.ones(2))[0]
    assert "a level" in s["plain"] and s["numbers"][0] < 0 and "below" in s["plain"]

def test_concept_direction_follows_the_vector():
    r = np.random.default_rng(0); v = np.eye(8)[0]; T = r.normal(size=(300, 8))
    assert from_concept_vectors(3 * v, {"scarring": v}, T)[0]["direction"] == "more"
    assert from_concept_vectors(-3 * v, {"scarring": v}, T)[0]["direction"] == "less"
    assert from_concept_vectors(0 * v, {"scarring": v}, T) == []

def test_looking_in_the_wrong_place_is_flagged():
    assert G[-1][2][0]["plain"].startswith("Warning") and not G[-2][2][0]["plain"].startswith("Warning")

SWAP = [("raises", "lowers"), ("lowers", "raises"), ("more", "less"), ("less", "more"), ("below", "above"), ("above", "below")]
@pytest.mark.parametrize("a,b", SWAP)
def test_flipped_meaning_is_caught(a, b):
    for _, _, s in G:
        t = " ".join(k["plain"] for k in s)
        if f" {a} " in t: assert check_statements(t.replace(f" {a} ", f" {b} ", 1), s), t

def test_changed_number_and_advice_are_caught():
    for _, _, s in G:
        t = " ".join(k["plain"] for k in s); assert check_statements(t + " Start treatment.", s) and check_statements(t + " This happens in 41% of people.", s)
        for n in s[0]["numbers"][:1]: assert check_statements(t.replace(f"{n:g}", f"{n + 3:g}", 1), s)

def test_an_options_own_name_is_not_advice_but_an_order_is():
    from cdss.translate import _s, check_statements
    s = [_s("chance", "With stop the drug and watch, the chance of a bad outcome is 36%.", ["stop the drug and watch", "a bad outcome"])]
    assert check_statements(s[0]["plain"], s) == []
    assert check_statements(s[0]["plain"] + " Stop the drug and watch.", s)          # the same words, now an order
    assert check_statements(s[0]["plain"] + " You should do it.", s) and check_statements(s[0]["plain"] + " Stop now.", s)

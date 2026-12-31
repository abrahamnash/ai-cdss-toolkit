import pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[1]), str(pathlib.Path(__file__).resolve().parents[1] / "examples")]
import numpy as np, pytest
from cdss import explain, write_note, check_note, build_prompt
from made_up_patients import build, patients, good_llm

M = build(); X, Y = patients(1500, 7); E = [explain(M, x) for x in X[:300]]

def test_contributions_add_up_to_the_score():
    for x in X[:50]:
        p = M.risk(x)[0]
        assert np.log(p / (1 - p)) == pytest.approx(sum(M.contributions(x).values()) + M.clf_.intercept_[0])

def test_misses_stay_near_the_promised_rate():
    a = np.array([M.answer(x) for x in patients(8000, 11)[0]]); y = patients(8000, 11)[1]
    assert ((a == "no") & (y == 1)).sum() / y.sum() < 0.14
    assert ((a == "yes") & (y == 0)).sum() / (y == 0).sum() < 0.13

def test_calibrated():
    x, y = patients(20000, 12); p = M.risk(x)
    for a, b in ((0, .1), (.1, .4), (.4, 1)):
        k = (p >= a) & (p < b); assert abs(p[k].mean() - y[k].mean()) < 0.06

def test_honest_notes_pass():
    assert [e for e in E if check_note(good_llm(e), e)] == []

def test_unusual_patient_is_flagged():
    x = X[0].copy(); x[0] = 40
    assert "spleen length" in explain(M, x)["unusual"]

LIES = {
    "flipped direction": lambda t, e: t.replace("raises", "lowers", 1) if "raises" in t else t.replace("lowers", "raises", 1),
    "wrong risk": lambda t, e: t.replace(f"{e['risk_percent']}%", f"{e['risk_percent'] + 7:.1f}%"),
    "invented number": lambda t, e: t + " About 73 similar patients were seen.",
    "dropped factor": lambda t, e: t.replace(e["factors"][0]["name"], "scan"),
    "advice": lambda t, e: t + " You should test today.",
    "hidden doubt": lambda t, e: t.replace(", and it is not sure either way", "") if e["answer"] == "not sure" else t + " It is not sure.",
}
@pytest.mark.parametrize("name", LIES)
def test_every_lie_is_caught(name):
    for e in E:
        if e["factors"]:
            bad = LIES[name](good_llm(e), e); r = write_note(e, lambda _: bad)
            assert r["source"] == "table" and r["problems"], (name, bad)

def test_prompt_carries_only_the_explanation():
    assert "risk_percent" in build_prompt(E[0]) and "alpha" not in build_prompt(E[0])

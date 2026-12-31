"""Can the explanation be trusted? An explanation can look convincing and be wrong, so test it before anyone sees it.

These tests ask whether the explanation is true to the MODEL. They can't show that the model is right about the patient.
"""
import numpy as np


def adds_up(ex, X):
    """Do the SHAP values add up to the model's answer? The largest gap, which should be close to 0."""
    return max(abs(ex.shap(x)["answer"] - ex._f(x)[0]) for x in np.atleast_2d(X))


def deletion_test(ex, X, explain=None, hide=2, seed=0):
    """Replace the `hide` facts called most important with typical values. The answer should move more than for random facts."""
    explain = explain or (lambda x: ex.shap(x)["values"]); r = np.random.default_rng(seed); top, rand = [], []
    def move(x, cols): Z = np.repeat(np.asarray(x, float)[None], len(ex.bg_), 0); Z[:, cols] = ex.bg_[:, cols]; return abs(ex._f(Z).mean() - ex._f(x)[0])
    for x in np.atleast_2d(X):
        top.append(move(x, np.argsort(-abs(np.asarray(explain(x))))[:hide])); rand.append(np.mean([move(x, r.choice(len(x), hide, replace=False)) for _ in range(5)]))
    return {"top": float(np.mean(top)), "random": float(np.mean(rand)), "passes": bool(np.mean(top) > np.mean(rand))}


def steadiness(ex, X, explain=None, nudge=0.05, seed=0):
    """Nudge the facts slightly. How often is the top reason still the same?"""
    explain = explain or (lambda x: ex.shap(x)["values"]); r = np.random.default_rng(seed); top = lambda x: int(np.argmax(abs(np.asarray(explain(x)))))
    return float(np.mean([top(x) == top(x + r.normal(size=len(x)) * nudge * ex.sd_) for x in np.atleast_2d(np.asarray(X, float)) for _ in range(3)]))


def agreement(ex, X, k=2):
    """Do SHAP and LIME name the same top reasons? They often don't, which is worth knowing (Krishna 2022)."""
    t = lambda v: set(np.argsort(-abs(v))[:k]); return float(np.mean([len(t(ex.shap(x)["values"]) & t(ex.lime(x)["values"])) / k for x in np.atleast_2d(X)]))


def scrambled_model_test(ex, scrambled_predict, X):
    """Sanity check (after Adebayo 2018). Give the method a model trained on shuffled answers. Its explanations should change.

    Returns the average correlation between the two explanations. Near 1 is a failure: the method ignores the model.
    """
    from dataclasses import replace
    other = replace(ex, predict=scrambled_predict); c = []
    for x in np.atleast_2d(X):
        a, b = ex.shap(x)["values"], other.shap(x)["values"]
        if a.std() > 0 and b.std() > 0: c.append(np.corrcoef(a, b)[0, 1])
    return float(np.mean(c)) if c else 0.


def report(ex, X):
    """All the tests at once, in plain words."""
    d = deletion_test(ex, X); return {
        "SHAP values add up (largest gap)": round(adds_up(ex, X), 6),
        "Hiding the top 2 facts moves the answer by": round(d["top"], 3), "Hiding 2 random facts moves it by": round(d["random"], 3),
        "Top reason survives a small nudge": round(steadiness(ex, X), 2), "SHAP and LIME share their top 2 reasons": round(agreement(ex, X), 2),
        "The rule list agrees with the model": round(ex.rules()["agrees"], 2)}

"""Layer 2, the reasons. Three different questions, kept apart, because mixing them up misleads people:

    risk_reasons     why is this person's RISK high or low?           Not a reason to pick a medicine
    benefit_reason   does this medicine work better or worse for them? Only answered if the trial showed a real difference
    what_flips_it    which fact, or which wish, would change the answer?

Then the tests: steady(), second_opinion() and report(). Run them before anyone sees a reason.
"""
import numpy as np
from cdss import Explainer, trust
from cdss.translate import from_attributions
from .layer1_base import known_by, regress, to_p


def explainer(kit, outcome=None):
    """Explains the chance of `outcome` with the first option."""
    o = outcome or kit.main; return Explainer(lambda X: kit.effects[o].chance(kit.risks.lp(X, o), X, kit.options[0]), kit.seen_, kit.names, kit.units, can_change=[f["name"] for f in kit.spec["facts"] if f["can_change"]])

def risk_reasons(kit, x, top=2): return from_attributions(explainer(kit).shap(x)["values"], kit.names, np.round(x, 1), kit.units, top)


def benefit_reason(kit, x, option, worlds=None):
    """How much of this person's chance `option` takes away, against the average person. None unless the trial showed that it differs. Worked out from the same chances the card shows, so the two always agree."""
    e = kit.effects[kit.main]; mine = [f for o, f in e.may_differ if o == option]; base = kit.options[0]
    if not e.differs() or option == base or not (e.by_risk or mine): return None
    W = worlds or kit.worlds(x); p = lambda o, **k: kit.chances(x, o, **k)[kit.main][0]; lo, hi = np.percentile(1 - W[option][kit.main] / W[base][kit.main], [2.5, 97.5]); all_ = lambda o: kit.chances(kit.seen_, o, average=True)[kit.main].mean()
    return {"option": option, "here": float(1 - p(option) / p(base)), "low": float(lo), "high": float(hi), "average": float(1 - all_(option) / all_(base)), "facts": mine if e.by_facts else []}


def what_flips_it(kit, x, open_options, minds):
    """The smallest change to a fact that would put another open option ahead. It describes the sums, not a treatment. The number is rounded away from the line, and dropped if the rounded number wouldn't really flip it."""
    if len(open_options) < 2: return None
    o = sorted(open_options, key=lambda o: float(kit.burden(x, o, minds)[0]))[:2]; c = Explainer(lambda X: kit.burden(X, o[1], minds) - kit.burden(X, o[0], minds), kit.seen_, kit.names, kit.units, line=0., can_change=[f["name"] for f in kit.spec["facts"] if f["can_change"]]).counterfactual(x, most=1)
    if c is None: return None
    c = c["changes"][0]; i = kit.names.index(c["name"]); d = 0 if kit.seen_[:, i].std() > 5 else 1; up = c["to"] > c["from"]; to = (np.ceil if up else np.floor)(round(c["to"] * 10 ** d, 6)) / 10 ** d; z = np.array(x, float); z[i] = to; b = {q: float(kit.burden(z, q, minds)[0]) for q in open_options}
    return None if min(b, key=b.get) != o[1] or to == c["from"] else {"name": c["name"], "from": c["from"], "to": float(to), "then": o[1], "unit": kit.units[c["name"]], "shown": f"{to:.{d}f}"}


# --- Tests of the reasons ------------------------------------------------------------------------------------------------
def steady(kit, x):
    """Refit on resampled people many times. How often is the top reason the same? (The best test of an explanation we found. See build_with.md)"""
    top = lambda f: int(abs(Explainer(f, kit.seen_, kit.names, max_background=40).shap(x)["values"]).argmax()); mine = top(lambda X: to_p(kit.risks.lp(X, kit.main)))
    return float(np.mean([top(lambda X, m=m: m.by(X, kit.when)) == mine for m in kit.risks.copies_[kit.main]]))

def second_opinion(kit, trial):
    """A different way to size the benefit: a separate model for each option, from the raw facts. Returns a function: people -> chance with each option.

    If the two ways pick different options for someone, the choice rests on the method, not on the person.
    """
    X = np.asarray(trial["X"], float); m, s = X.mean(0), X.std(0); D = lambda Z: np.column_stack([np.ones(len(Z)), (np.atleast_2d(Z) - m) / s]); y, w = known_by(trial["outcomes"][kit.main], kit.when); B = []
    for k in range(len(kit.options)): i = (np.asarray(trial["arm"]) == k) & (w > 0); B.append(regress(D(X[i]), y[i], w[i])[0])
    return lambda Z: np.array([to_p(D(np.atleast_2d(Z)) @ b) for b in B])

def second_choice(kit, second, X, minds=None, among=None):
    """The option the second method picks for each person, by name."""
    m = minds or kit.spec["minds"]; X = np.atleast_2d(np.asarray(X, float)); P = second(X); T = np.array([m[kit.main] * P[k] + sum(m[h] * p for h, p in kit.chances(X, o).items() if h != kit.main) if o in (among or kit.options) else np.full(len(X), np.inf) for k, o in enumerate(kit.options)]); return np.array(kit.options)[T.argmin(0)]

def report(kit, X):
    """The engine's tests of the risk reasons, plus ours."""
    X = np.atleast_2d(X); return {**trust.report(explainer(kit), X[:25]), "Top reason survives a refit on resampled people": round(float(np.mean([steady(kit, x) for x in X[:8]])), 2)}

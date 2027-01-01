"""Layer 1, the machine learning base. Built on cdss/, which does the risk, the weighing and the safety rules.

    check_facts   stop on a blank, impossible or wrong-unit fact, or a person unlike those it learned from
    Risks         this person's chance of each thing with no new medicine, and how sure we are
    Effect        what each option does to that chance, learned from a randomized trial or copied from a paper
    differs()     does the benefit really differ between people? If not, everyone gets the average effect
    Weigh         which option costs this person least, given what they mind most

Order of steps and why: README.md. Words used below: "lp" is a person's risk on the scale the sums are done on (log of the
cumulative hazard). A "hazard ratio" of 0.75 means the medicine takes away a quarter of the risk at each moment.
"""
from dataclasses import dataclass, field
import numpy as np
from scipy import stats
from cdss import RiskLater, WeighItTogether, choose_model
from cdss.ingredients import black_box

to_lp = lambda p: np.log(-np.log1p(-np.clip(p, 1e-6, 1 - 1e-6))); to_p = lambda z: -np.expm1(-np.exp(np.clip(z, -20, 4)))


# --- Step 1. Are the facts fit to use? ----------------------------------------------------------------------------------
def check_facts(spec, x, seen=None):
    """Returns a list of problems, each {"kind", "fact", "text"}. Nothing is ever corrected silently. seen: the people it learned from."""
    bad = []
    if len(x) != len(spec): raise ValueError(f"Expected {len(spec)} facts, in the order of kit.json, and got {len(x)}.")
    for f, v in zip(spec, x):
        n, u = f["name"], f["unit"]; lo, hi = f["possible"]; say = lambda k, t: bad.append({"kind": k, "fact": n, "text": t})
        try: v = float("nan") if v is None or v == "" else float(v)
        except (TypeError, ValueError): say("impossible", f"The {n} is not a number: {v!r}."); continue
        if np.isnan(v): say("missing", f"What is the {n}?" if u != "yes/no" else f"Has this person had {n}?"); continue
        if u == "yes/no":
            if v not in (0, 1): say("impossible", f"{n[0].upper() + n[1:]} should be yes or no, not {v:g}.")
            continue
        if not lo <= v <= hi:
            fits = [o for o in f.get("other_units", []) if lo <= v * o["times"] <= hi]
            say("unit" if fits else "impossible", f"The {n} of {v:g} {u} isn't possible. " + (f"It looks like {fits[0]['unit']}. In {u} that would be {v * fits[0]['times']:.1f}. Check it, and enter it again." if fits else "Check it, and enter it again."))
    if not bad and seen is not None:
        S = np.asarray(seen, float); z = np.asarray(x, float); lo, hi = np.percentile(S, .5, axis=0), np.percentile(S, 99.5, axis=0)
        odd = [(f, v) for f, v, a, b in zip(spec, z, lo, hi) if f["unit"] != "yes/no" and not a <= v <= b]
        for f, v in odd: bad.append({"kind": "unlike", "fact": f["name"], "text": f"The {f['name']} of {v:g} {f['unit']} is outside almost everyone it learned from."})
        if not odd:            # each fact can be ordinary while the mix is not
            C = np.linalg.pinv(np.cov(S.T)); m = S.mean(0); d = lambda Z: np.einsum("ij,jk,ik->i", Z - m, C, Z - m)
            if d(z[None])[0] > np.percentile(d(S), 99.9): bad.append({"kind": "unlike", "fact": "", "text": "Each fact is ordinary, but this mix of facts is very rare among the people it learned from."})
    return bad


# --- Step 2. This person's risk -----------------------------------------------------------------------------------------
def first_of(out, when):
    """(time, happened) for a risk that allows for other deaths: someone who died of something else can no longer have it, so they count as 'never' to the end."""
    t, e = np.asarray(out[0], float), np.asarray(out[1]); return np.where(e == 2, when, np.minimum(t, when)), (e == 1) & (t <= when)

def known_by(out, when):
    """(y, weight) at `when`. People who left early count as unknown. Those who stayed stand in for them (inverse probability of censoring weights)."""
    t, e = np.asarray(out[0], float), np.asarray(out[1]); end = np.minimum(t, when); left = (e == 0) & (t < when - 1e-9)
    times, n = np.unique(t[left], return_counts=True); risk = np.array([(t >= s).sum() for s in times]); G = np.r_[1., np.cumprod(1 - n / np.maximum(risk, 1))]
    return ((e == 1) & (t <= when)).astype(float), np.where(left, 0., 1 / G[np.searchsorted(times, end, side="left")])


@dataclass
class Risks:
    """Chance of each outcome by the horizon with the first option. `copies` refits on resampled people show how far the answer could have moved."""
    names: list
    units: dict
    when: float
    copies: int = 30
    learner: callable = None     # None keeps the readable model

    def fit(self, cohort, outcomes, seed=0):
        seen = min(float(np.max(cohort["outcomes"][o][0])) for o in outcomes)
        if self.when > seen + 1e-9: raise ValueError(f"The horizon is {self.when:g}, but nobody was followed past {seen:g}. Shorten it in kit.json.")
        X = np.asarray(cohort["X"], float); self.X_ = X; r = np.random.default_rng(seed); new = lambda: RiskLater(self.names, self.units, learner=self.learner() if self.learner else None)
        D = {o: first_of(cohort["outcomes"][o], self.when) for o in outcomes}; self.model_ = {o: new().fit(X, *d) for o, d in D.items()}; self.copies_ = {o: [] for o in outcomes}
        for _ in range(self.copies):
            i = r.integers(0, len(X), len(X))
            for o, (t, e) in D.items(): self.copies_[o].append(new().fit(X[i], t[i], e[i]))
        return self

    def lp(self, X, outcome): return to_lp(self.model_[outcome].by(X, self.when))
    def lp_copies(self, X, outcome): return np.array([to_lp(m.by(X, self.when)) for m in self.copies_[outcome]])


def readable_or_black_box(names, units, cohort, outcome, when, seed=0):
    """Principle 1: the black box has to beat the readable model on people neither has seen."""
    X = np.asarray(cohort["X"], float); i = np.random.default_rng(seed).permutation(len(X)); a, b = i[: 2 * len(i) // 3], i[2 * len(i) // 3:]; t, e = first_of(cohort["outcomes"][outcome], when)
    fit = lambda l=None: RiskLater(names, units, learner=l).fit(X[a], t[a], e[a]); m, k = fit(), fit(black_box()); y, w = known_by(cohort["outcomes"][outcome], when); b = b[w[b] > 0]
    return choose_model(lambda q: m.by(q, when), lambda q: k.by(q, when), X[b], y[b].astype(int))


# --- Steps 3 to 5. What each option does --------------------------------------------------------------------------------
def regress(X, y, w, steps=40):
    """Fits chance = 1 - exp(-exp(X b)), so each number in b is a log hazard ratio. The spread is the robust kind, because of the weights."""
    b = np.zeros(X.shape[1]); b[0] = to_lp(np.average(y, weights=w))
    for _ in range(steps):
        z = np.clip(X @ b, -20, 3); p = np.clip(to_p(z), 1e-9, 1 - 1e-9); d = np.exp(z - np.exp(z)); v = p * (1 - p); s = (w * (y - p) * d / v)[:, None] * X; H = (X * (w * d * d / v)[:, None]).T @ X; step = np.linalg.solve(H + 1e-9 * np.eye(len(b)), s.sum(0)); b = b + np.clip(step, -2, 2)
        if abs(step).max() < 1e-8: break
    I = np.linalg.pinv(H); return b, I @ (s.T @ s) @ I


@dataclass
class Effect:
    """What each option does to one outcome. Starts from the average effect. Adds differences between people only if differs() allows it."""
    options: list
    names: list
    may_differ: list = field(default_factory=list)       # [(option, fact)] with a reason written beforehand
    p_below: float = .05

    def fit(self, lp, X, arm, out, when):
        if when > float(np.max(out[0])) + 1e-9: raise ValueError(f"The horizon is {when:g}, but nobody in the trial was followed past {float(np.max(out[0])):g}. Shorten it in kit.json.")
        y, w = known_by(out, when); k = w > 0; lp, X, arm, y, w = lp[k], np.asarray(X, float)[k], np.asarray(arm)[k], y[k], w[k]; self.mid_, self.sd_, self.lp0_ = X.mean(0), X.std(0), float(lp.mean()); self.how = "trial"
        D = self._table(lp, X, arm, True, True); b, V = regress(D, y, w); K = len(self.options) - 1; n = len(self.may_differ); m = 2 + K + len(self._own()); r, f = range(m, m + K), range(m + K, m + K + n)
        test = lambda c: float(stats.chi2.sf(b[c] @ np.linalg.solve(V[np.ix_(c, c)], b[c]), len(c))) if len(c) else 1.
        self.p_ = {"risk": test(list(r)), "facts": test(list(f))}; share = self.p_below / (2 if n else 1)      # two questions are asked, so each must clear a stricter bar
        self.by_risk, self.by_facts = self.p_["risk"] < share, n > 0 and self.p_["facts"] < share; self.b_, self.V_ = regress(self._table(lp, X, arm), y, w); self.avg_ = regress(self._table(lp, X, arm, False, False), y, w); return self

    @classmethod
    def published(cls, options, names, ratios):
        """From a paper: {option: (hazard ratio, low, high)}. Can't test for differences, so it never claims any. A missing figure is refused: "not reported" must never be read as "no effect"."""
        gone = [o for o in options[1:] if o not in ratios]
        if gone: raise ValueError(f"No published effect for {', '.join(gone)}. Find the figure, or take the option out of kit.json.")
        if any(not (len(v) == 3 and 0 < v[1] <= v[0] <= v[2]) for v in ratios.values()): raise ValueError("Each published effect needs a hazard ratio, then its low and high ends.")
        e = cls(options, names); K = len(options) - 1; e.b_ = np.r_[0., 1., [np.log(ratios[o][0]) for o in options[1:]]]; e.V_ = np.diag(np.r_[0., 0., [((np.log(ratios[o][2]) - np.log(ratios[o][1])) / 3.92) ** 2 for o in options[1:]]])
        e.avg_ = (e.b_, e.V_); e.by_risk = e.by_facts = False; e.p_ = {"risk": None, "facts": None}; e.how = "paper"; e.mid_ = np.zeros(len(names)); e.sd_ = np.ones(len(names)); e.lp0_ = 0.; return e

    def _own(self): return list(dict.fromkeys(f for _, f in self.may_differ))        # each named fact once

    def _table(self, lp, X, arm, risk=None, facts=None):
        """One row per person: 1, risk, which option, the named facts on their own, then the differences.

        The named facts need their own columns. Without them, a cohort that got one fact's weight wrong looks like a medicine that works differently (false alarms in 63 to 85 of 100 trials when we tested it).
        """
        risk, facts = self.by_risk if risk is None else risk, self.by_facts if facts is None else facts; A = np.eye(len(self.options))[np.asarray(arm)][:, 1:]; z = lambda f: (X[:, self.names.index(f)] - self.mid_[self.names.index(f)]) / self.sd_[self.names.index(f)]; cols = [np.ones(len(lp)), lp, *A.T, *[z(f) for f in self._own()]]
        if risk: cols += list((A * (lp - self.lp0_)[:, None]).T)
        if facts: cols += [A[:, self.options.index(o) - 1] * z(f) for o, f in self.may_differ]
        return np.column_stack(cols)

    def chance(self, lp, X, option, average=False):
        """Best guess for each person if everyone got `option`."""
        X = np.atleast_2d(np.asarray(X, float)); arm = np.full(len(X), self.options.index(option)); return to_p(self._table(lp, X, arm, False, False) @ self.avg_[0]) if average else to_p(self._table(lp, X, arm) @ self.b_)

    def worlds(self, lps, x, option, normal):
        """The same for one person, in many equally plausible worlds. `normal` is shared by all options, so they are compared fairly."""
        L = np.linalg.cholesky(self.V_ + 1e-12 * np.eye(len(self.V_))); B = self.b_ + normal[:, : len(self.b_)] @ L.T; X = np.repeat(np.atleast_2d(np.asarray(x, float)), len(lps), 0); return to_p((self._table(lps, X, np.full(len(lps), self.options.index(option))) * B).sum(1))

    def differs(self): return self.by_risk or self.by_facts


# --- Step 6. Weigh it together -------------------------------------------------------------------------------------------
@dataclass
class Weigh(WeighItTogether):
    """The engine's weighing, with two changes: all options are compared inside the same plausible worlds, and a lead too small to matter is a close call."""
    worlds: dict = None          # option -> {harm: one chance per world}
    sure_enough: float = .8
    smallest_gain: float = 0.
    worst: float = 100.

    def weigh(self, options, draws=2000, seed=0):
        w = super().weigh(options, draws, seed)
        if not self.worlds: return w
        T = np.array([sum(self.minds[h] * np.asarray(v) for h, v in self.worlds[o].items()) for o in options]); n = list(options); best = n.index(w["best"]); w["sure"] = float((T.argmin(0) == best).mean())
        rest = [w["burden"][o] for o in n if o != w["best"]]; w["lead"] = (min(rest) - w["burden"][w["best"]]) / self.worst if rest else None
        w["close"] = bool(rest) and (w["sure"] < self.sure_enough or w["lead"] < self.smallest_gain); w["why_close"] = "" if not w["close"] else "small" if w["lead"] < self.smallest_gain else "unsure"; return w

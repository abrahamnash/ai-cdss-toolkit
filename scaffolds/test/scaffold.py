"""Test. Would one more test change the plan?

Table: one row per person. The facts, one column per test result (named in `tests`), and `outcome` (1 they had it, 0 they didn't).
For each test it imagines the results this person might get, taken from real people with a similar chance. If no likely result would change
what you do, the test isn't worth it. It picks one test at a time, and says when to stop.
"""
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from ..core import Report, Scaffold, bootstrap, pc, say


class Tool(Scaffold):
    name, asks = "test", "Would one more test change the plan?"
    bars = ("How much each test would help", "number", "high")
    extra = {"outcome": "the condition", "tests": {"first test": .01, "second test": .04, "third test": .1}, "good_of_treating": 1., "harm_of_treating_for_nothing": .35}

    def demo(self, n=4000, seed=0):
        """Three tests: a cheap weak one, a better one, and a costly one that adds little after the others."""
        r = np.random.default_rng(seed); X = self.people(n, r); y = r.random(n) < 1 / (1 + np.exp(-((X[:, 0] - 5) * .45 + (X[:, 1] - 5) * .25 - .9))); R = []
        for i in range(n):
            t = {k: round(float(v), 1) for k, v in zip(self.c["tests"], (r.normal(3 + 1.6 * y[i], 1.6), r.normal(3 + 3. * y[i], 1.5), r.normal(3 + 3.1 * y[i], 1.5)))}; R.append({"id": f"p{i}", "when": i, **{f: round(float(v), 1) for f, v in zip(self.facts, X[i])}, **t, "outcome": int(y[i])})
        return R

    def grid(self, rows): return np.hstack([self.fill(self.X(rows)), np.array([[np.nan if r.get(t) is None else float(r[t]) for t in self.c["tests"]] for r in rows])])

    def fit(self, rows, tune=None):
        self.learn_facts(rows); self.T = list(self.c["tests"]); self.Z_, self.y_ = self.grid(rows), np.array([int(r["outcome"]) for r in rows]); self.nf = len(self.facts); self.models_ = {}; self.P_ = {}; return self

    def model(self, have):
        """One model per set of results in hand, made when first needed."""
        k = tuple(sorted(have))
        if k not in self.models_:
            c = list(range(self.nf)) + [self.nf + self.T.index(t) for t in k]; ok = ~np.isnan(self.Z_[:, c]).any(1); m = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(self.Z_[ok][:, c], self.y_[ok]); self.models_[k] = (c, m, ok); self.P_[k] = np.where(ok, 0, np.nan); self.P_[k][ok] = m.predict_proba(self.Z_[ok][:, c])[:, 1]
        return self.models_[k]

    def chance(self, z, have): c, m, _ = self.model(have); return float(m.predict_proba(z[c][None])[0, 1])
    def good(self, p): return np.maximum(0, p * self.c["good_of_treating"] - (1 - p) * self.c["harm_of_treating_for_nothing"])
    @property
    def line(self): h = self.c["harm_of_treating_for_nothing"]; return h / (h + self.c["good_of_treating"])

    def worth(self, z, have, near=150):
        """For each test not done yet: how much better the plan gets on average, minus what the test costs the person."""
        p = self.chance(z, have); c, _, ok = self.model(have); W = {}
        for t in self.T:
            if t in have: continue
            j = self.nf + self.T.index(t); use = ~np.isnan(self.Z_[:, j]) & ~np.isnan(self.P_[tuple(sorted(have))]); d = abs(self.P_[tuple(sorted(have))] - p); d[~use] = np.inf; who = np.argsort(d)[:near]; Zs = np.repeat(z[None], len(who), 0); Zs[:, j] = self.Z_[who, j]; c2, m2, _ = self.model(list(have) + [t]); q = m2.predict_proba(Zs[:, c2])[:, 1]; w = np.full(len(q), 1 / len(q))
            if q.mean() > 0: q = np.clip(q * p / max(q.mean(), 1e-6), 0, 1)          # on average, a test can't change the chance
            W[t] = {"gain": float(w @ self.good(q) - self.good(p)) - self.c["tests"][t], "changes_plan": float(np.mean((q >= self.line) != (p >= self.line))), "results": (float(np.percentile(q, 10)), float(np.percentile(q, 90)))}
        return p, W

    def walk(self, row):
        z = self.grid([row])[0]; have = []
        while True:
            p, W = self.worth(z, have); t = max(W, key=lambda k: W[k]["gain"]) if W else None
            if t is None or W[t]["gain"] <= 0 or np.isnan(z[self.nf + self.T.index(t)]): return p, have
            have.append(t)

    def test(self, rows):
        rows = [r for r in rows if all(r.get(t) is not None for t in self.T)][:400]; y = np.array([int(r["outcome"]) for r in rows]); g, h = self.c["good_of_treating"], self.c["harm_of_treating_for_nothing"]; real = lambda p: np.where(np.asarray(p) >= self.line, np.where(y == 1, g, -h), 0.); W = [self.walk(r) for r in rows]; cost = self.c["tests"]; mine = real([w[0] for w in W]) - np.array([sum(cost[t] for t in w[1]) for w in W]); all_ = real([self.chance(self.grid([r])[0], self.T) for r in rows]) - sum(cost.values()); none = real([self.chance(self.grid([r])[0], []) for r in rows])
        R = Report(self.name, len(rows)); used = np.mean([len(w[1]) for w in W]); R.score("Tests per person", "How many it asks for", used, len(self.T), "every test for everyone", "lower"); R.score("Good done", "Right treatment, minus harm and the cost of testing, per 100 people", 100 * mine.mean(), 100 * max(all_.mean(), none.mean()), "every test for everyone" if all_.mean() >= none.mean() else "no tests")
        a, b = bootstrap(100 * (mine - all_)), bootstrap(100 * (mine - none)); miss = lambda P: float(np.mean((np.asarray(P) < self.line)[y == 1])) if y.any() else 0.; m1, m2 = miss([w[0] for w in W]), miss([self.chance(self.grid([r])[0], self.T) for r in rows])
        R.gate("At least 100 people had the condition?", self.y_.sum() >= 100, f"{int(self.y_.sum())} in the training set"); R.gate("At least as good as testing everyone for everything?", a[1] > -1, f"{a[0]:+.1f} per 100 people (95% range {a[1]:+.1f} to {a[2]:+.1f})"); R.gate("Better than no tests at all?", b[1] > 0, f"{b[0]:+.1f} per 100 people (95% range {b[1]:+.1f} to {b[2]:+.1f})"); R.gate("Does testing less miss many more people?", m1 - m2 <= .05, f"It misses {100 * m1:.0f}% of people with it. Every test for everyone misses {100 * m2:.0f}%")
        R.notes.append("The costs and harms in config.json decide this. Agree them with clinicians and patients first."); return R

    def decide(self, case):
        """case: the facts, plus any test results already back."""
        x, stop, odd = self.check(case)
        if stop: return stop
        z = np.concatenate([x, [np.nan if case.get(t) is None else float(case[t]) for t in self.T]]); have = [t for t in self.T if case.get(t) is not None]; p, W = self.worth(z, have); o = self.c["outcome"]; t = max(W, key=lambda k: W[k]["gain"]) if W else None; act = "Treat" if p >= self.line else "Don't treat, and watch"
        why = [say("chance", f"The chance of {o} is {pc(p)} now. The line for treating is {pc(self.line)}.", ["now"])]; n = {"chance": p, "line": self.line, "options": {k: round(100 * v["gain"], 2) for k, v in W.items()}}
        if t is None: return self.guard(self.answer("no_tests_left", f"Every test is back. {act}.", why, next_steps=["If this doesn't fit what you see, think again."], **n), odd)
        w = W[t]; why.append(say("plan", f"The {t} would change the plan in {100 * w['changes_plan']:.0f} of 100 people like this. Its result would put the chance between {pc(w['results'][0])} and {pc(w['results'][1])}.", [t]))
        if w["gain"] <= 0: return self.guard(self.answer("stop_testing", f"No more tests. {act}.", why, "a new symptom or a changed fact.", next_steps=["Say what would make you come back to this."], **n), odd)
        return self.guard(self.answer("do_test", f"Do the {t} next.", why, f"above {pc(self.line)}, treat. Below it, don't.", next_steps=["Ask again with the result. One test at a time."], **n), odd)

    def example(self, rows, k): r = dict(rows[[3, 11, 42][k]]); return {f: v for f, v in r.items() if f in self.facts or (k == 2 and f == self.T[0])}

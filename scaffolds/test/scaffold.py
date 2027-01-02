"""Test. Would one more test change the plan?

Table: one row per person. The facts, one column per test result (named in `tests`), and `outcome` (1 they had it, 0 they didn't).
For each test it imagines the results this person might get, taken from real people with a similar chance. If no likely result would change
what you do, the test isn't worth it. It picks one test at a time, and says when to stop. `steps_ahead: 2` also counts what a test saves you
later, such as a blood test that spares most people a scan. In `never_if`, rule out a test by its name, or "stop" to forbid stopping here.
"""
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from ..core import Report, Scaffold, bootstrap, pc, say


class Tool(Scaffold):
    name, asks = "test", "Would one more test change the plan?"
    bars = ("How much each test would help now", "words", "high")
    extra = {"outcome": "the condition", "tests": {"first test": .01, "second test": .04, "third test": .1}, "good_of_treating": 1., "harm_of_treating_for_nothing": .35, "steps_ahead": 1, "yes_no_tests": [], "never_if": []}

    def choices(self): return list(self.c["tests"]) + ["stop"]
    def also(self): return list(self.c["tests"])
    def also_units(self): return {t: "yes/no" for t in [*(self.c.get("yes_no_tests") or []), *self.world("tests", {})]}

    def demo(self, n=4000, seed=0):
        """A cheap weak test, a better one, and costly ones that add little after the others. Or tests with the accuracy named in `made_up`, answered yes or no."""
        n = self.world("people", n); r = np.random.default_rng(seed); X = self.people(n, r); w = self.pushes([.45, .25] + [0] * (len(self.facts) - 2)); y = r.random(n) < 1 / (1 + np.exp(-((X - 5) @ w + self.world("base", -.9)))); R = []; T = list(self.c["tests"]); good = self.world("tests")
        for i in range(n):
            if good: t = {k: float(r.random() < (good[k]["finds"] if y[i] else 1 - good[k]["clears"])) for k in T}
            else: t = {k: round(float(r.normal(3 + (1.6 if j == 0 else 3. if j == 1 else 3.1) * y[i], 1.6 if j == 0 else 1.5)), 1) for j, k in enumerate(T)}
            R.append({"id": f"p{i}", "when": i, **{f: round(float(v), 1) for f, v in zip(self.facts, X[i])}, **t, "outcome": int(y[i])})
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

    def worth(self, z, have, near=150, ahead=None):
        """For each test not done yet: how much better the plan gets on average, minus what the test costs the person."""
        ahead = self.c.get("steps_ahead", 1) if ahead is None else ahead; p = self.chance(z, have); c, _, ok = self.model(have); W = {}
        for t in self.T:
            if t in have: continue
            j = self.nf + self.T.index(t); use = ~np.isnan(self.Z_[:, j]) & ~np.isnan(self.P_[tuple(sorted(have))]); d = abs(self.P_[tuple(sorted(have))] - p); d[~use] = np.inf; who = np.argsort(d)[:near]; Zs = np.repeat(z[None], len(who), 0); Zs[:, j] = self.Z_[who, j]; c2, m2, _ = self.model(list(have) + [t]); q = m2.predict_proba(Zs[:, c2])[:, 1]; w = np.full(len(q), 1 / len(q)); res = Zs[:, j]; kinds = np.unique(res); told = {}
            if t in self.also_units():   # a yes or no test: work out how often it says yes from everyone, which is steadier than from a few neighbours
                y = self.y_[use] == 1; r = self.Z_[use, j]; a, b = r[y].mean(), r[~y].mean(); yes = p * a + (1 - p) * b; told = {1.: p * a / yes, 0.: p * (1 - a) / (1 - yes)}; w = np.where(res == 1, yes / (res == 1).sum(), (1 - yes) / (res == 0).sum()); q = np.where(res == 1, told[1.], told[0.])
            elif q.mean() > 0: q = np.clip(q * p / max(q.mean(), 1e-6), 0, 1)          # on average, a test can't change the chance
            then = self.good(q)
            if ahead > 1 and len(kinds) <= 12:       # what the next test would add, once this result is in
                for v in kinds: z2 = z.copy(); z2[j] = v; _, W2 = self.worth(z2, list(have) + [t], near, ahead - 1); then = then + (res == v) * max([0.] + [x["gain"] for x in W2.values()])
            W[t] = {"gain": float(w @ then - self.good(p)) - self.c["tests"][t], "changes_plan": float(w @ ((q >= self.line) != (p >= self.line))), "results": (float(np.percentile(q, 10)), float(np.percentile(q, 90))), "told": told}
        return p, W

    def best(self, W, off, have):
        """The test to do next, or None to stop. A safety rule can take a test away, or forbid stopping while a test is left."""
        left = {t: w for t, w in W.items() if t not in off}; t = max(left, key=lambda k: left[k]["gain"]) if left else None
        return None if t is None or (left[t]["gain"] <= 0 and "stop" not in off) else t

    def walk(self, row):
        z = self.grid([row])[0]; have = []; seen = {f: row.get(f) for f in self.facts}
        while True:
            off = {o for r in self.never.hits(seen) for o in r["out"]}; p, W = self.worth(z, have); t = self.best(W, off, have)
            if t is None or np.isnan(z[self.nf + self.T.index(t)]): return p, have
            have.append(t); seen[t] = row.get(t)

    def test(self, rows):
        rows = [r for r in rows if all(r.get(t) is not None for t in self.T)][:400]; y = np.array([int(r["outcome"]) for r in rows]); g, h = self.c["good_of_treating"], self.c["harm_of_treating_for_nothing"]; real = lambda p: np.where(np.asarray(p) >= self.line, np.where(y == 1, g, -h), 0.); W = [self.walk(r) for r in rows]; cost = self.c["tests"]; mine = real([w[0] for w in W]) - np.array([sum(cost[t] for t in w[1]) for w in W]); all_ = real([self.chance(self.grid([r])[0], self.T) for r in rows]) - sum(cost.values()); none = real([self.chance(self.grid([r])[0], []) for r in rows])
        R = Report(self.name, len(rows)); used = np.mean([len(w[1]) for w in W]); R.score("Tests per person", "How many it asks for", used, len(self.T), "Every test for everyone", "lower", "tests", "It asks for about {tool} tests for each person."); R.score("Good done", "Right treatment, minus harm and the cost of testing, per 100 people", 100 * mine.mean(), 100 * max(all_.mean(), none.mean()), "Every test for everyone" if all_.mean() >= none.mean() else "No tests", show="per 100", means="For every 100 people, it does as much good as treating {tool} sick people correctly, after taking away the harm of needless treatment and testing.")
        a, b = bootstrap(100 * (mine - all_)), bootstrap(100 * (mine - none)); miss = lambda P: float(np.mean((np.asarray(P) < self.line)[y == 1])) if y.any() else 0.; m1, m2 = miss([w[0] for w in W]), miss([self.chance(self.grid([r])[0], self.T) for r in rows])
        R.gate("At least 100 people had the condition?", self.y_.sum() >= 100, f"{int(self.y_.sum())} in the training set"); R.gate("At least as good as testing everyone for everything?", a[1] > -1, f"{a[0]:+.1f} per 100 people (95% range {a[1]:+.1f} to {a[2]:+.1f})"); R.gate("Better than no tests at all?", b[1] > 0, f"{b[0]:+.1f} per 100 people (95% range {b[1]:+.1f} to {b[2]:+.1f})"); R.gate("Does testing less miss many more people?", m1 - m2 <= .05, f"It misses {100 * m1:.0f}% of people with it. Every test for everyone misses {100 * m2:.0f}%")
        R.notes.append("The costs and harms in config.json decide this. Agree them with clinicians and patients first."); self.rule_notes(R); return R

    def decide(self, case):
        """case: the facts, plus any test results already back."""
        x, stop, odd = self.check(case)
        if stop: return stop
        off, rules, halt, H = self.ruled(case)
        if halt: return halt
        z = np.concatenate([x, [np.nan if case.get(t) is None else float(case[t]) for t in self.T]]); have = [t for t in self.T if case.get(t) is not None]; p, W = self.worth(z, have); o = self.c["outcome"]; t = self.best(W, off, have); act = self.c.get("if_high", "Treat") if p >= self.line else self.c.get("if_low", "Don't treat, and watch"); left = {k: v for k, v in W.items() if k not in off}; top = max([v["gain"] for v in left.values()] + [1e-9])
        words = {k: "Do this next" if k == t else "Would help, but less" if v["gain"] > 0 else "Not worth it now" for k, v in left.items()}; do = [r["do"] for r in H if r.get("do")]
        why = rules + [say("chance", f"The chance of {o} is {pc(p)} now. The treatment threshold, where treating does more good than harm, is {pc(self.line)}.", ["now"])]; n = {"chance": p, "line": self.line, "options": {k: max(0., v["gain"] / top) if k != t else 1. for k, v in left.items()}, "labels": words, "ruled_out": [k for k in W if k in off], "rule": bool(rules)}; sure = lambda a: self.guard(a, [] if rules else odd)
        if not left: return sure(self.answer("no_tests_left", f"No test is left to do. {act}." if W else f"Every test is back. {act}.", why, next_steps=["If this doesn't fit what you see, think again."], **n))
        if t is None: return sure(self.answer("stop_testing", f"No more tests. {act}.", why, "a new symptom or a changed fact.", next_steps=["Say what would make you come back to this.", "If you are still worried, ask someone senior."], **n))
        w = W[t]; why.append(say("plan", f"If the {t} is positive, the chance becomes {pc(w['told'][1.])}. If it is negative, {pc(w['told'][0.])}.", [t]) if w["told"] else say("plan", f"The {t} would change the plan in {100 * w['changes_plan']:.0f} of 100 people like this. Its result would put the chance between {pc(w['results'][0])} and {pc(w['results'][1])}.", [t]))
        return sure(self.answer("do_test", f"Do the {t} next.", why, "", next_steps=[*do, *(self.c.get("check_first") or []), "Ask again with the result. One test at a time."], **n))

    def example(self, rows, k): r = dict(rows[[3, 11, 42][k]]); return {f: v for f, v in r.items() if f in self.facts or (k == 2 and f == self.T[0])}

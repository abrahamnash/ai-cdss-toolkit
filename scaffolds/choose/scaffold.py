"""Choose. This or that?

Table: one row per person. The facts, `action` (which option they got), and `outcome` (1 the bad thing happened, 0 it didn't).
It asks two questions in order. Which option is better on average? And does the best option truly differ between people? Usually it doesn't,
or the data can't show it. Then everyone gets the same advice, and the tool says so.
"""
import numpy as np
from ..core import Report, Scaffold, low, pc, say
from ..effects import Effects


class Tool(Scaffold):
    name, asks = "choose", "This or that?"
    bars = ("Chance of a bad outcome with each", "percent", "low")
    extra = {"outcome": "a bad outcome", "randomized": False}
    one_for_all = True                               # the same advice for everyone is a useful answer here

    def demo(self, n=5000, seed=0):
        """Option 1 suits people low on the first fact, option 2 people high on it. Sicker people got option 2 more often, as in real records."""
        r = np.random.default_rng(seed); X = self.people(n, r); k = len(self.options); Z = X - 5; lean = np.column_stack([np.zeros(n)] + [.25 * Z[:, 0] * (1 if j % 2 else -1) + .15 * Z[:, 1] for j in range(1, k)]); P = np.exp(lean); P /= P.sum(1, keepdims=True); a = (r.random((n, 1)) > P.cumsum(1)).sum(1).clip(0, k - 1)
        risk = 1 / (1 + np.exp(-(-.9 + .25 * Z[:, 1] - np.where(a == 0, -.33 * Z[:, 0], np.where(a % 2 == 1, .33 * Z[:, 0], .05)))))
        return [{"id": f"p{i}", "when": i, **{f: round(float(v), 1) for f, v in zip(self.facts, X[i])}, "action": self.options[a[i]], "outcome": int(r.random() < risk[i])} for i in range(n)]

    def table(self, rows): return self.fill(self.X(rows)), np.array([self.options.index(str(r["action"])) for r in rows]), np.array([float(r["outcome"]) for r in rows]), np.array([str(r.get("id", i)) for i, r in enumerate(rows)])

    def fit(self, rows, tune=None):
        self.learn_facts(rows); X, a, y, g = self.table(rows); self.e_ = Effects(len(self.options), by_chance=bool(self.c.get("randomized"))).fit(X, a, y, g); self.personal_ = False
        if tune: self.personal_ = self.e_.value(*self.table(tune), self.pick(tune))[1] > 0
        return self

    def pick(self, rows): return self.e_.risk(self.fill(self.X(rows))).argmin(1)

    def test(self, rows):
        X, a, y, g = self.table(rows); R = Report(self.name, len(set(g))); n = np.bincount(a, minlength=len(self.options)); S, E = self.e_.held(X, a, y); best = self.e_.best_; rest = np.argsort(self.e_.average_)[1]; name = lambda j: low(self.options[j]); self.personal_ = bool(self.personal_)
        one = self.e_.value(X, a, y, g, np.full(len(y), best), rest); each = self.e_.value(X, a, y, g, self.pick(rows)); said = lambda v: f"{abs(v[0]):.1f} {'fewer' if v[0] >= 0 else 'more'} per 100 people (95% range {better(v[1])} to {better(v[2])})"; better = lambda v: f"{abs(v):.1f} {'fewer' if v >= 0 else 'more'}"
        R.score("If everyone got it", f"Chance of {self.c['outcome']} if everyone got the best one: {name(best)}", S[:, best].mean(), S[:, rest].mean(), f"{name(rest)}, the next best", "lower"); R.score("Choosing person by person", f"Cases of {self.c['outcome']} avoided per 100 people, compared with the same for all", each[0], None, "")
        thin = float(np.mean(E.min(1) < .03)); R.gate("Enough people on every option?", n.min() >= 100, ", ".join(f"{o}: {k}" for o, k in zip(self.options, n))); R.gate("Could anyone have got either option?", thin <= .1, f"{100 * thin:.0f}% of people almost never get one of them, so it can't be judged for them" if thin >= .005 else "Yes, every kind of person got each one sometimes")
        if self.one_for_all and not (self.personal_ and each[1] > 0):
            R.gate("Does the best option beat the next best?", one[1] > 0, f"{name(best)[0].upper() + name(best)[1:]} against {name(rest)}: {said(one)}"); R.notes.append("Choosing person by person didn't clearly help, so everyone gets the same advice. That is a finding, not a failure.")
        else: R.gate("Does choosing person by person beat one option for all?", each[1] > 0, said(each))
        R.notes.append("A trial picked who got what, so the options compare fairly." if self.c.get("randomized") else "Confirm it in a randomized trial. Facts missing from the table could still explain this."); self.personal_ = bool(self.personal_ and each[1] > 0); return R

    def decide(self, case):
        x, stop, odd = self.check(case)
        if stop: return stop
        p = self.e_.risk(x[None])[0]; o = np.argsort(p); D = self.e_.spread(x); d = D[:, o[1]] - D[:, o[0]]; lo, hi = np.percentile(d, [5, 95]); best, bad = self.options[o[0]], self.c["outcome"]; out = {n: float(v) for n, v in zip(self.options, p)}
        why = [say("chance", f"{self.options[j]}: the chance of {bad} is {pc(p[j])}.", [self.options[j].lower()]) for j in o]
        if not self.personal_:
            A = self.e_.average_; b = self.options[self.e_.best_]; why = [say("average", f"Across everyone, the chance of {bad} is {pc(A[j])} with this: {low(self.options[j])}.", [self.options[j].lower()]) for j in A.argsort()]
            return self.guard(self.answer("same_for_all", f"Best on average: {low(b)}. The data doesn't show that this person differs.", why, "", next_steps=["Check there is no reason it is unsafe here.", "Ask what this person minds most."], options={n: float(v) for n, v in zip(self.options, A)}), odd)
        flip = self.turning_point(x, o[0])
        if lo <= 0: return self.guard(self.answer("close_call", f"A close call: {low(best)}, or {low(self.options[o[1]])}?", why, flip, next_steps=["Let the person's own wishes decide."], options=out), odd)
        return self.guard(self.answer("leans_to", f"This leans towards: {low(best)}.", why + [say("gap", f"The difference is {100 * (p[o[1]] - p[o[0]]):.0f} in 100, and likely between {100 * lo:.0f} and {100 * hi:.0f}.", ["difference"])], flip, next_steps=["Check there is no reason it is unsafe here.", "Discuss it with the person."], options=out), odd)

    def turning_point(self, x, now):
        """The smallest change in one fact that would make another option better."""
        best = None; sd = self.X_.std(0) + 1e-9
        for j, f in enumerate(self.facts):
            for v in np.linspace(*np.percentile(self.X_[:, j], [2, 98]), 30):
                z = x.copy(); z[j] = v; k = self.e_.risk(z[None])[0].argmin()
                if k != now and (best is None or abs(v - x[j]) / sd[j] < best[0]): best = (abs(v - x[j]) / sd[j], f, v, x[j], self.options[k])
        return f"if the {best[1]} were {best[2]:.1f} instead of {best[3]:.1f}, '{low(best[4])}' would come out ahead." if best else ""

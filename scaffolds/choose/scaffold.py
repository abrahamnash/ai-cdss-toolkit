"""Choose. This or that?

Table: one row per person. The facts, `action` (which option they got), and `outcome` (1 the bad thing happened, 0 it didn't).
It asks two questions in order. Which option is better on average? And does the best option truly differ between people? Usually it doesn't,
or the data can't show it. Then everyone gets the same advice, and the tool says so. A safety rule in `never_if` takes an option off the table,
whatever the model says.
"""
import numpy as np
from ..core import Report, Scaffold, low, pc, say
from ..effects import Effects

Up = lambda s: s[0].upper() + s[1:]


class Tool(Scaffold):
    name, asks = "choose", "This or that?"
    bars = ("Chance of a bad outcome with each", "percent", "low")
    extra = {"outcome": "a bad outcome", "randomized": False, "never_if": []}
    one_for_all = True                               # the same advice for everyone is a useful answer here

    def demo(self, n=5000, seed=0):
        """Option 1 suits people low on the first fact, option 2 people high on it. Sicker people got option 2 more often, as in real records."""
        n = self.world("people", n); r = np.random.default_rng(seed); X = self.people(n, r); k = len(self.options); Z = X - 5; lean = np.column_stack([np.zeros(n)] + [.25 * Z[:, 0] * (1 if j % 2 else -1) + .15 * Z[:, 1] for j in range(1, k)]); P = np.exp(lean); P /= P.sum(1, keepdims=True); a = (r.random((n, 1)) > P.cumsum(1)).sum(1).clip(0, k - 1)
        if self.world("tilts") is None: z = -.9 + .25 * Z[:, 1] - np.where(a == 0, -.33 * Z[:, 0], np.where(a % 2 == 1, .33 * Z[:, 0], .05))
        else: T = np.array([[self.world("tilts").get(o, {}).get(f, 0) for f in self.facts] for o in self.options]); e = np.array([self.world("edge", {}).get(o, 0) for o in self.options]); z = self.world("base", -1.) + Z @ self.pushes(np.zeros(Z.shape[1])) + e[a] + (T[a] * Z).sum(1)
        risk = 1 / (1 + np.exp(-z)); return [{"id": f"p{i}", "when": i, **{f: round(float(v), 1) for f, v in zip(self.facts, X[i])}, "action": self.options[a[i]], "outcome": int(r.random() < risk[i])} for i in range(n)]

    def table(self, rows): return self.fill(self.X(rows)), np.array([self.options.index(str(r["action"])) for r in rows]), np.array([float(r["outcome"]) for r in rows]), np.array([str(r.get("id", i)) for i, r in enumerate(rows)])

    def fit(self, rows, tune=None):
        self.learn_facts(rows); X, a, y, g = self.table(rows); self.e_ = Effects(len(self.options), by_chance=bool(self.c.get("randomized"))).fit(X, a, y, g); self.personal_ = False
        if tune: self.personal_ = self.e_.value(*self.table(tune), self.pick(tune))[1] > 0
        return self

    def banned(self, rows):
        """Which options a safety rule takes away, for each row. If a rule takes them all away, nothing is picked for that person, so the row is left as it was."""
        B = np.zeros((len(rows), len(self.options)), bool)
        if self.never:
            for i, r in enumerate(rows):
                for h in self.never.hits(r):
                    for o in h["out"]:
                        if o in self.options: B[i, self.options.index(o)] = True
        B[B.all(1)] = False; return B

    def pick(self, rows): return np.where(self.banned(rows), np.inf, self.e_.risk(self.fill(self.X(rows)))).argmin(1)

    def test(self, rows):
        X, a, y, g = self.table(rows); R = Report(self.name, len(set(g))); n = np.bincount(a, minlength=len(self.options)); S, E = self.e_.held(X, a, y); best = self.e_.best_; rest = np.argsort(self.e_.average_)[1]; name = lambda j: low(self.options[j]); self.personal_ = bool(self.personal_)
        one = self.e_.value(X, a, y, g, np.full(len(y), best), rest); each = self.e_.value(X, a, y, g, self.pick(rows)); said = lambda v: f"{abs(v[0]):.1f} {'fewer' if v[0] >= 0 else 'more'} per 100 people (95% range {better(v[1])} to {better(v[2])})"; better = lambda v: f"{abs(v):.1f} {'fewer' if v >= 0 else 'more'}"; bad = self.c["outcome"]
        R.score("If everyone got the best one", f"Chance of {bad} if everyone got the best one: {name(best)}", S[:, best].mean(), S[:, rest].mean(), f"If everyone got the next best, {name(rest)}", "lower", "in 100", f"If 100 people all got this option ({name(best)}), about {{tool}} would have {bad}.")
        R.score("Choosing person by person", f"Cases of {bad} avoided per 100 people, compared with the same for all", each[0], None, "", show="per 100", means=f"Choosing for each person, in place of the same for all, {'avoids' if each[0] >= 0 else 'adds'} about {abs(each[0]):.1f} cases of {bad} for every 100 people.")
        thin = float(np.mean(E.min(1) < .03)); R.gate("Enough people on every option?", n.min() >= 100, ", ".join(f"{o}: {k}" for o, k in zip(self.options, n))); R.gate("Could anyone have got either option?", thin <= .1, f"{100 * thin:.0f}% of people almost never get one of them, so it can't be judged for them" if thin >= .005 else "Yes, every kind of person got each one sometimes")
        if self.one_for_all and not (self.personal_ and each[1] > 0):
            R.gate("Does the best option beat the next best?", one[1] > 0, f"{Up(name(best))} against {name(rest)}: {said(one)}"); R.notes.append("Choosing person by person didn't clearly help, so everyone gets the same advice. That is a finding, not a failure.")
        else: R.gate("Does choosing person by person beat one option for all?", each[1] > 0, said(each))
        R.notes.append("A trial picked who got what, so the options compare fairly." if self.c.get("randomized") else "Confirm it in a randomized trial. Facts missing from the table could still explain this."); self.rule_notes(R); self.personal_ = bool(self.personal_ and each[1] > 0); return R

    def decide(self, case):
        x, stop, odd = self.check(case)
        if stop: return stop
        off, rules, halt, H = self.ruled(case)
        if halt: return halt
        ok = [j for j, n in enumerate(self.options) if n not in off]; gone = [n for n in self.options if n in off]; bad = self.c["outcome"]
        if not ok: return self.answer("held", "Safety rules rule out every option here. Ask someone senior now.", rules, next_steps=["Ask someone senior now."], ruled_out=gone, rule=True)
        p = self.e_.risk(x[None])[0]; A = self.e_.average_; s = p if self.personal_ else A; o = sorted(ok, key=lambda j: s[j]); best = self.options[o[0]]; out = {self.options[j]: float(s[j]) for j in range(len(s)) if j in ok}
        if gone: return self.answer("held", (next((r["instead"] for r in H if r.get("instead")), None) or best).rstrip(".") + ".", rules, "", list(odd), self.first_steps(*(r["do"] for r in H if r.get("do"))), options=out if not odd else None, ruled_out=gone, rule=True)
        if not self.personal_:
            why = [say("average", f"Across everyone, the chance of {bad} is {pc(A[j])} with this: {low(self.options[j])}.", [self.options[j].lower()]) for j in o]
            return self.guard(self.answer("same_for_all", f"Best on average: {low(best)}. The data doesn't show that this person differs.", why, "", next_steps=self.first_steps("Ask what this person minds most."), options=out), odd)
        D = self.e_.spread(x); d = D[:, o[1]] - D[:, o[0]]; lo, hi = np.percentile(d, [5, 95]); why = [say("chance", f"{self.options[j]}: the chance of {bad} is {pc(p[j])}.", [self.options[j].lower()]) for j in o]; flip = self.turning_point(x, o[0])
        if lo <= 0 or 100 * (p[o[1]] - p[o[0]]) < 1: return self.guard(self.answer("close_call", f"A close call: {low(best)}, or {low(self.options[o[1]])}?", why, flip, next_steps=self.first_steps("Let the person's own wishes decide."), options=out), odd)
        return self.guard(self.answer("leans_to", f"This leans towards: {low(best)}.", why + [say("gap", f"The difference is {100 * (p[o[1]] - p[o[0]]):.0f} in 100, and likely between {max(1, 100 * lo):.0f} and {100 * hi:.0f}.", ["difference"])], flip, next_steps=self.first_steps("Discuss it with the person."), options=out), odd)

    def turning_point(self, x, now):
        """The smallest change in one fact that would make another option better."""
        best = None; sd = self.X_.std(0) + 1e-9
        for j, f in enumerate(self.c["facts"]):
            yes = f.get("unit") == "yes/no"; span = np.percentile(self.X_[:, j], [2, 98])
            for v in ([0., 1.] if yes else np.unique([self.near(f, v) for v in np.linspace(*span, 30)])):
                z = x.copy(); z[j] = v; k = int(self.pick([dict(zip(self.facts, z))])[0])      # with the safety rules, so it never names a limit they have already passed
                if k != now and v != x[j] and (best is None or abs(v - x[j]) / sd[j] < best[0]): best = (abs(v - x[j]) / sd[j], f["name"], v, x[j], self.options[k], yes)
        if not best: return ""
        return f"if the answer to '{best[1]}' were {'yes' if best[2] else 'no'}, '{low(best[4])}' would come out ahead." if best[5] else f"if the {best[1]} were {best[2]:g} instead of {best[3]:g}, '{low(best[4])}' would come out ahead."

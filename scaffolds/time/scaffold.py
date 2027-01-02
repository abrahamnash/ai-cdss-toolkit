"""Time. Start, wait, stop, or check again when?

Table: one row per person per day (or visit). `id`, `when`, the facts that day, `action` (1 acted that day, 0 waited; or the option's name when
there is more than one way to act) and `outcome` (1 the bad thing followed). Rows after someone acted are left out: they no longer face the choice.
Every day is its own small comparison of "act today" with "wait". That avoids the classic error of crediting an action with the days a
person had to survive before they could receive it. It shares its engine, and its safety rules, with `choose`.
"""
import re
import numpy as np
from ..choose.scaffold import Tool as Choose
from ..core import bootstrap, low, pc, say

WAITS = re.compile(r"\b(wait|watch|stay|hold|keep|defer|delay|continue|postpone|later|recheck|observe|don't|do not|no |not now|withhold|only)\b", re.I)


def waiting(options):
    """Which of these options means 'not today'? The first that sounds like it, or else the last."""
    return next((o for o in options if WAITS.search(o)), options[-1])


class Tool(Choose):
    name, asks = "time", "Start, wait, stop, or check again when?"
    bars, one_for_all = ("Chance of a bad outcome", "percent", "low"), False
    extra = {"outcome": "a bad outcome", "act": "Act now", "wait": "Wait", "per": "day", "longest_wait": 3, "never_if": []}

    def __init__(self, c): super().__init__({**c, "options": [c["wait"], *([c["act"]] if isinstance(c["act"], str) else c["act"])]}); self.c = c

    def demo(self, n=2500, seed=0):
        """People slowly improve. Acting too early does harm, and so does waiting too long."""
        r = np.random.default_rng(seed); R = []; n = self.world("people", n); w = self.pushes([1] + [0] * (len(self.facts) - 1)); on = w != 0; side = np.sign(w); acts = self.options[1:]
        for i, x in enumerate(self.people(n, r, 1.8)):
            x[on] = 5 + side[on] * (r.uniform(6, 9.5) - 5 + (r.normal(0, .8, on.sum()) if on.sum() > 1 else 0)); pace = r.uniform(.5, 1.2); x = np.clip(x, 0, 10)
            for d in range(8):
                act = r.random() < .12 + .06 * d; j = int(r.integers(len(acts))); ready = (x - 5) @ w / abs(w).sum() < 0; risk = .07 + .02 * x[1] / 10 + (.32 * (not ready) + .04 * j if act else .17 * ready)
                R.append({"id": f"p{i}", "when": d, **{f: round(float(v), 1) for f, v in zip(self.facts, x)}, "action": int(act) if len(acts) == 1 else acts[j] if act else self.c["wait"], "outcome": int(r.random() < risk)})
                if act: break
                x = np.clip(x + r.normal(0, .35, len(x)) - pace * side * on, 0, 10)
        return R

    def did(self, r): a = r["action"]; return self.options.index(a) if a in self.options else int(float(a))
    def table(self, rows): return self.fill(self.X(rows)), np.array([self.did(r) for r in rows]), np.array([float(r["outcome"]) for r in rows]), np.array([str(r["id"]) for r in rows])

    def fit(self, rows, tune=None):
        super().fit(rows, tune); by = {}
        for r, g in zip(rows, self.gain(rows)): by.setdefault(r["id"], {})[float(r["when"])] = (self.fill(self.X([r]))[0], g)
        from sklearn.linear_model import Ridge; self.soon_ = {}
        for lag in range(1, self.c["longest_wait"] + 1):
            P = [(x, v[t + lag][1]) for v in by.values() for t, (x, _) in v.items() if t + lag in v]
            if len(P) >= 50: self.soon_[lag] = Ridge(1.).fit(np.array([p[0] for p in P]), np.array([p[1] for p in P]))
        return self

    def gain(self, rows): p = self.e_.risk(self.fill(self.X(rows))); return p[:, 0] - p[:, 1:].min(1)

    def test(self, rows):
        R = super().test(rows); R.scaffold = self.name; by = {}; B = self.banned(rows); g = np.where(B[:, 1:].all(1), -1., self.gain(rows)); per = self.c["per"]
        for r, v in zip(rows, g): by.setdefault(r["id"], []).append((float(r["when"]), v, int(self.did(r) > 0)))
        late = [next((t for t, v, _ in sorted(s) if v > 0), None) for s in by.values()]; did = [next((t for t, _, a in sorted(s) if a), None) for s in by.values()]; gap = [b - a for a, b in zip(late, did) if a is not None and b is not None]
        if gap: m, lo, hi = bootstrap(gap); R.score("Earlier or later", f"{per.capitalize()}s between the tool's moment and when people really acted", m, 0, "", show=f"{per}{'s' if abs(m) != 1 else ''}", means=f"On average it says to act {abs(m):.1f} {per}{'s' if abs(m) != 1 else ''} {'before' if m >= 0 else 'after'} staff really did.")
        R.gates[-1].asks = f"Does picking the {per} person by person beat one rule for all?"; return R

    def decide(self, case):
        x, stop, odd = self.check(case)
        if stop: return stop
        off, rules, halt, H = self.ruled(case); wait, per, bad = self.c["wait"], self.c["per"], self.c["outcome"]; acts = [o for o in self.options[1:] if o not in off]
        if halt: return halt
        again = next((k for k, m in sorted(self.soon_.items()) if m.predict(x[None])[0] > 0), max(self.soon_, default=1)); when = f"Check again in {again} {per}{'s' if again > 1 else ''}, or sooner if anything changes."
        p = self.e_.risk(x[None])[0]; o = sorted(acts, key=lambda a: p[self.options.index(a)])
        if not o:                                    # a safety rule says not today. What the model would have said is told, so nobody is surprised
            k = int(p.argmin()); said = [say("model", f"The model alone would have said: {low(self.options[k])}. The safety rule comes first.", ["safety rule"])] if k and self.personal_ and not odd else []
            return self.answer("held", (next((r["instead"] for r in H if r.get("instead")), None) or wait).rstrip(".") + ".", rules + said, "", list(odd), [*(r["do"] for r in H if r.get("do")), when][:3], check_again_in=again, ruled_out=[a for a in self.options[1:]], rule=True)
        act = o[0]; j = self.options.index(act); D = self.e_.spread(x); d = D[:, 0] - D[:, j]; lo, hi = np.percentile(d, [10, 90])
        why = rules + [say("chance", f"If you act today, the chance of {bad} is {pc(p[j])}. If you wait, it is {pc(p[0])}.", ["today", "wait"])]; flip = self.turning_point(x, int(p.argmin())).replace(f"'{low(wait)}'", "waiting").replace(f"'{low(act)}'", "acting"); n = {"options": {**{a: float(p[self.options.index(a)]) for a in acts}, wait: float(p[0])}, "gain_from_acting": float(p[0] - p[j]), "ruled_out": [a for a in self.options[1:] if a in off]}
        if wait in off: return self.answer("held", act + ".", rules, "", list(odd), self.first_steps(*(r["do"] for r in H if r.get("do"))), rule=True, **n)
        if not self.personal_: return self.guard(self.answer("not_proven", "The data doesn't show which day is right for this person.", why, "", next_steps=["Use your usual rule.", when], **n), odd)
        if lo > 0: return self.guard(self.answer("act_now", f"{act}.", why, flip, next_steps=self.first_steps(f"Look again after 1 {per}."), **n), odd)
        if hi < 0: return self.guard(self.answer("wait", f"{wait}.", why, flip, next_steps=[when], check_again_in=again, **n), odd)
        return self.guard(self.answer("close_call", "Too close to call today.", why, flip, next_steps=["Ask someone senior, or " + when[0].lower() + when[1:]], check_again_in=again, **n), odd)

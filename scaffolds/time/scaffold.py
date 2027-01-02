"""Time. Start, wait, stop, or check again when?

Table: one row per person per day (or visit). `id`, `when`, the facts that day, `action` (1 acted that day, 0 waited) and `outcome`
(1 the bad thing followed). Rows after someone acted are left out: they no longer face the choice.
Every day is its own small comparison of "act today" with "wait". That avoids the classic error of crediting an action with the days a
person had to survive before they could receive it. It shares its engine with `choose`.
"""
import numpy as np
from ..choose.scaffold import Tool as Choose
from ..core import bootstrap, low, pc, say


class Tool(Choose):
    name, asks = "time", "Start, wait, stop, or check again when?"
    bars, one_for_all = ("Chance of a bad outcome", "percent", "low"), False
    extra = {"outcome": "a bad outcome", "act": "Act now", "wait": "Wait", "per": "day", "longest_wait": 3}

    def __init__(self, c): super().__init__(c); self.options = [c["wait"], c["act"]]

    def demo(self, n=2500, seed=0):
        """People slowly improve. Acting too early does harm, and so does waiting too long."""
        r = np.random.default_rng(seed); R = []
        for i, x in enumerate(self.people(n, r, 1.8)):
            x[0] = r.uniform(6, 9.5); pace = r.uniform(.5, 1.2)
            for d in range(8):
                act = r.random() < .12 + .06 * d; ready = x[0] < 5; risk = .07 + .02 * x[1] / 10 + (.32 * (not ready) if act else .17 * ready)
                R.append({"id": f"p{i}", "when": d, **{f: round(float(v), 1) for f, v in zip(self.facts, x)}, "action": int(act), "outcome": int(r.random() < risk)})
                if act: break
                x = np.clip(x + r.normal(0, .35, len(x)), 0, 10); x[0] = max(0, x[0] - pace)
        return R

    def table(self, rows): return self.fill(self.X(rows)), np.array([int(float(r["action"])) for r in rows]), np.array([float(r["outcome"]) for r in rows]), np.array([str(r["id"]) for r in rows])

    def fit(self, rows, tune=None):
        super().fit(rows, tune); by = {}
        for r, g in zip(rows, self.gain(rows)): by.setdefault(r["id"], {})[float(r["when"])] = (self.fill(self.X([r]))[0], g)
        from sklearn.linear_model import Ridge; self.soon_ = {}
        for lag in range(1, self.c["longest_wait"] + 1):
            P = [(x, v[t + lag][1]) for v in by.values() for t, (x, _) in v.items() if t + lag in v]
            if len(P) >= 50: self.soon_[lag] = Ridge(1.).fit(np.array([p[0] for p in P]), np.array([p[1] for p in P]))
        return self

    def gain(self, rows): p = self.e_.risk(self.fill(self.X(rows))); return p[:, 0] - p[:, 1]

    def test(self, rows):
        R = super().test(rows); R.scaffold = self.name; g = self.gain(rows); by = {}
        for r, v in zip(rows, g): by.setdefault(r["id"], []).append((float(r["when"]), v, int(float(r["action"]))))
        late = [next((t for t, v, _ in sorted(s) if v > 0), None) for s in by.values()]; did = [next((t for t, _, a in sorted(s) if a), None) for s in by.values()]; gap = [b - a for a, b in zip(late, did) if a is not None and b is not None]
        if gap: m, lo, hi = bootstrap(gap); R.score("Earlier or later", f"{self.c['per'].capitalize()}s between the tool's moment and when people really acted", m, 0, "no difference")
        R.gates[-1].asks = "Does picking the day person by person beat one rule for all?"; return R

    def decide(self, case):
        x, stop, odd = self.check(case)
        if stop: return stop
        p = self.e_.risk(x[None])[0]; D = self.e_.spread(x); d = D[:, 0] - D[:, 1]; lo, hi = np.percentile(d, [10, 90]); act, wait, per, bad = self.c["act"], self.c["wait"], self.c["per"], self.c["outcome"]
        why = [say("chance", f"If you act today, the chance of {bad} is {pc(p[1])}. If you wait, it is {pc(p[0])}.", ["today", "wait"])]; flip = self.turning_point(x, int(p.argmin())).replace(f"'{low(wait)}'", "waiting").replace(f"'{low(act)}'", "acting"); n = {"options": {act: float(p[1]), wait: float(p[0])}, "gain_from_acting": float(p[0] - p[1])}
        again = next((k for k, m in sorted(self.soon_.items()) if m.predict(x[None])[0] > 0), max(self.soon_, default=1)); when = f"Check again in {again} {per}{'s' if again > 1 else ''}."
        if not self.personal_: return self.guard(self.answer("not_proven", "The data doesn't show which day is right for this person.", why, "", next_steps=["Use your usual rule.", when], **n), odd)
        if lo > 0: return self.guard(self.answer("act_now", f"{act}.", why, flip, next_steps=["Check there is no reason it is unsafe here.", f"Look again after 1 {per}."], **n), odd)
        if hi < 0: return self.guard(self.answer("wait", f"{wait}.", why, flip, next_steps=[when], check_again_in=again, **n), odd)
        return self.guard(self.answer("close_call", "Too close to call today.", why, flip, next_steps=["Ask someone senior, or " + when[0].lower() + when[1:]], check_again_in=again, **n), odd)

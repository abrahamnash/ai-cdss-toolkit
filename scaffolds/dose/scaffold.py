"""Dose. How much, and when to adjust?

Table: one row per reading. `id`, `when`, `setting` (what the person was on), `reading` (what followed), and any facts.
It starts from what is typical, then learns how this person responds from their own readings: a few are enough. It only ever suggests a step
from the list a clinician wrote in config.json. It never invents a dose.
"""
import numpy as np
from ..core import Report, Scaffold, bootstrap, pc, say


class Tool(Scaffold):
    name, asks = "dose", "How much, and when to adjust?"
    bars = ("Chance of being in range at each setting", "percent", "high")
    extra = {"reading": "reading", "reading_unit": "", "target": [4., 7.], "danger_below": 3., "settings": [0, 1, 2, 3, 4, 5, 6], "biggest_step": 1, "most_risk": .05}

    def demo(self, n=300, seed=0):
        """Some people respond strongly to each step and some hardly at all."""
        r = np.random.default_rng(seed); R = []; S = self.c["settings"]
        for i, x in enumerate(self.people(n, r)):
            a, b = 9.5 + r.normal(0, .8) + .12 * (x[0] - 5), -.9 + r.normal(0, .3); s = float(r.choice(S[:3]))
            for t in range(8):
                y = a + b * s + r.normal(0, .5); R.append({"id": f"p{i}", "when": t, **{f: round(float(v), 1) for f, v in zip(self.facts, x)}, "setting": s, "reading": round(float(max(.5, y)), 2)})
                lo, hi = self.c["target"]; s = float(np.clip(s + (1 if y > hi else -1 if y < lo else 0) * (r.random() < .8), S[0], S[-1]))
        return R

    def parts(self, rows): X = (self.fill(self.X(rows)) - self.mu_) / self.sd_; s = np.array([float(r["setting"]) for r in rows]); return np.column_stack([np.ones(len(rows)), s, X]), np.array([float(r["reading"]) for r in rows])

    def fit(self, rows, tune=None):
        """What is typical, and how much people differ from it. Repeated until both settle (EM for a mixed model)."""
        X = self.learn_facts(rows); self.mu_, self.sd_ = X.mean(0), X.std(0) + 1e-9; Z, y = self.parts(rows); g = np.unique([str(r["id"]) for r in rows], return_inverse=True)[1]; W = [np.where(g == k)[0] for k in range(g.max() + 1)]; self.w_ = np.linalg.lstsq(Z, y, rcond=None)[0]; self.V_, self.n2_ = np.diag([1., .05]), float(np.var(y - Z @ self.w_)) / 2
        for _ in range(60):
            U, C, e = np.zeros((len(W), 2)), np.zeros((2, 2)), 0.
            for k, i in enumerate(W): B = Z[i, :2]; P = np.linalg.inv(np.linalg.inv(self.V_) + B.T @ B / self.n2_); U[k] = P @ B.T @ (y[i] - Z[i] @ self.w_) / self.n2_; C += P + np.outer(U[k], U[k]); e += np.sum((y[i] - Z[i] @ self.w_ - B @ U[k]) ** 2) + self.n2_ * np.trace(np.linalg.solve(self.V_, self.V_ - P))
            self.V_ = C / len(W) + 1e-6 * np.eye(2); self.n2_ = max(e / len(y), 1e-4); self.w_ = np.linalg.lstsq(Z, y - (Z[:, :2] * U[g]).sum(1), rcond=None)[0]
        return self

    def person(self, past):
        """How this person differs from typical, and how unsure that is."""
        if not past: return np.zeros(2), self.V_
        Z, y = self.parts(past); B = Z[:, :2]; P = np.linalg.inv(np.linalg.inv(self.V_) + B.T @ B / self.n2_); return P @ B.T @ (y - Z @ self.w_) / self.n2_, P

    def ahead(self, past, row, setting):
        """Expected next reading at this setting, and its spread."""
        u, P = self.person(past); Z, _ = self.parts([{**row, "setting": setting, "reading": 0}]); b = Z[0, :2]; return float(Z[0] @ self.w_ + b @ u), float(np.sqrt(b @ P @ b + self.n2_))

    def chances(self, past, row, setting):
        from scipy.stats import norm; m, s = self.ahead(past, row, setting); lo, hi = self.c["target"]; return {"expected": m, "in_range": float(norm.cdf(hi, m, s) - norm.cdf(lo, m, s)), "too_low": float(norm.cdf(self.c["danger_below"], m, s)), "range": (m - 1.64 * s, m + 1.64 * s)}

    def test(self, rows):
        by = {}; [by.setdefault(r["id"], []).append(r) for r in rows]; E, N, T, IN, G = [], [], [], [], []
        for i, v in by.items():
            v.sort(key=lambda r: r["when"])
            for t in range(2, len(v)): c = self.chances(v[:t], v[t], v[t]["setting"]); y = float(v[t]["reading"]); E.append(abs(c["expected"] - y)); N.append(abs(float(v[t - 1]["reading"]) - y)); T.append(abs(float(self.parts([v[t]])[0][0] @ self.w_) - y)); IN.append(c["range"][0] <= y <= c["range"][1]); G.append(i)
        R = Report(self.name, len(by)); gain = bootstrap(np.array(N) - np.array(E), G); R.score("Guessing the next reading", "How far off it is", np.mean(E), np.mean(N), "assuming nothing changes", "lower"); R.score("Learning the person", "The same, when it ignores the person's own readings", np.mean(E), np.mean(T), "what is typical", "lower"); cover = float(np.mean(IN))
        R.gate("At least 50 people with three or more readings?", len(set(G)) >= 50, f"{len(set(G))} people"); R.gate("Better than assuming nothing changes?", gain[1] > 0, f"Closer by {gain[0]:.2f} (95% range {gain[1]:.2f} to {gain[2]:.2f})"); R.gate("Is its 90% range honest?", .85 <= cover <= .95, f"{100 * cover:.0f}% of readings fell inside it"); R.notes.append("Check every step in config.json with a pharmacist before anyone sees this."); return R

    def decide(self, case):
        """case: the facts, `setting` now, and `past`: a list of {"setting", "reading"} so far."""
        x, stop, odd = self.check(case)
        if stop: return stop
        row = {f: case[f] for f in self.facts}; past = [{**row, **p} for p in case.get("past", [])]; now = float(case["setting"]); S = [s for s in self.c["settings"] if abs(s - now) <= self.c["biggest_step"] or s == now]; C = {s: self.chances(past, row, s) for s in S}; safe = [s for s in S if C[s]["too_low"] <= self.c["most_risk"]]; r, u = self.c["reading"], self.c.get("reading_unit", ""); lo, hi = self.c["target"]; n = {"options": {f"{s:g}": C[s]["in_range"] for s in S}, "details": {f"{s:g}": C[s] for s in S}}
        if len(past) < 2: return self.guard(self.answer("need_facts", "Too little is known about how this person responds.", [], "", [f"{2 - len(past)} more reading{'s' if len(past) < 1 else ''} at a known setting."], ["Use the usual starting plan."], **n), odd)
        if not safe: return self.answer("ask", f"Every step carries a real chance of a {r} that is too low. Ask now.", [say("low", f"Even at the lowest step, the chance of going under {self.c['danger_below']:g} is {pc(min(c['too_low'] for c in C.values()))}.", ["lowest"])], "", next_steps=["Ask a pharmacist or a senior now."], **n)
        best = max(safe, key=lambda s: (round(C[s]["in_range"], 2), -abs(s - now))); best = now if now in safe and C[best]["in_range"] - C[now]["in_range"] < .05 else best; b = C[best]; word = "Keep the setting as it is" if best == now else f"Go {'up' if best > now else 'down'} one step, from {now:g} to {best:g}"
        why = [say("expected", f"At {best:g}, the next {r} should be about {b['expected']:.1f}{' ' + u if u else ''}, most likely {b['range'][0]:.1f} to {b['range'][1]:.1f}.", [r.lower()]), say("chance", f"The chance of being in range ({lo:g} to {hi:g}) is {pc(b['in_range'])}. The chance of going too low is {pc(b['too_low'])}.", ["in range", "too low"])]
        return self.guard(self.answer("keep" if best == now else "up" if best > now else "down", word + ".", why, f"a reading far from {b['expected']:.1f} would mean this person responds differently than it thinks.", next_steps=["Take the next reading on time.", "Ask again with the result."], **n), odd)

    def example(self, rows, k):
        by = {}; [by.setdefault(r["id"], []).append(r) for r in rows]; v = list(by.values())[[1, 6, 12][k]]; t = [3, 6, 1][k]; return {**{f: v[t][f] for f in self.facts}, "setting": v[t - 1]["setting"], "past": [{"setting": r["setting"], "reading": r["reading"]} for r in v[:t]]}

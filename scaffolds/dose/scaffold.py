"""Dose. How much, and when to adjust?

Table: one row per reading. `id`, `when`, `setting` (what the person was on), `reading` (what followed), and any facts.
It starts from what is typical, then learns how this person responds from their own readings: a few are enough. It only ever suggests a step
from the list a clinician wrote in config.json. It never invents a dose. After any reading below `danger_below`, it never goes up and never stays
the same. While the latest reading is in range or lower, it never goes up. In `never_if`, rule out "up", "keep" or "down". Rules there can use the facts, and also "latest reading", "lowest reading" and "setting".
"""
import numpy as np
from ..core import Report, Scaffold, bootstrap, pc, say


class Tool(Scaffold):
    name, asks = "dose", "How much, and when to adjust?"
    bars = ("Chance of being in range at each setting", "percent", "high")
    extra = {"reading": "reading", "reading_unit": "", "target": [4., 7.], "danger_below": 3., "settings": [0, 1, 2, 3, 4, 5, 6], "biggest_step": 1, "most_risk": .05, "reading_fhir": None, "setting_fhir": None, "never_if": []}

    def choices(self): return ["up", "keep", "down"]
    def also(self): return ["latest reading", "lowest reading", "setting"]
    def also_units(self): u = self.c.get("reading_unit", ""); return {"latest reading": u, "lowest reading": u}

    def demo(self, n=300, seed=0):
        """Some people respond strongly to each step and some hardly at all."""
        r = np.random.default_rng(seed); R = []; S = self.c["settings"]; k = self.world("reading_scale", 1)
        for i, x in enumerate(self.people(n, r)):
            a, b = 9.5 + r.normal(0, .8) + .12 * (x[0] - 5), -.9 + r.normal(0, .3); s = float(r.choice(S[:3]))
            for t in range(8):
                y = a + b * s + r.normal(0, .5); R.append({"id": f"p{i}", "when": t, **{f: round(float(v), 1) for f, v in zip(self.facts, x)}, "setting": s, "reading": round(float(max(.5, y)) * k, 2 if k == 1 else 0)})
                lo, hi = np.array(self.c["target"]) / k; s = float(np.clip(s + (1 if y > hi else -1 if y < lo else 0) * (r.random() < .8), S[0], S[-1]))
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
        R = Report(self.name, len(by)); gain = bootstrap(np.array(N) - np.array(E), G); u = self.c.get("reading_unit", ""); R.score("Guessing the next reading", "How far off it is", np.mean(E), np.mean(N), "Assuming nothing changes", "lower", u, f"Its guess at the next {self.c['reading']} is usually within {{tool}}{' ' + u if u else ''} of the real one."); R.score("Learning the person", "The same, when it ignores the person's own readings", np.mean(E), np.mean(T), "Using only what is typical", "lower", u, "It learns from each person's own readings. This shows what that adds over treating everyone as typical."); cover = float(np.mean(IN))
        R.gate("At least 50 people with three or more readings?", len(set(G)) >= 50, f"{len(set(G))} people"); R.gate("Better than assuming nothing changes?", gain[1] > 0, f"Closer by {gain[0]:.2f} (95% range {gain[1]:.2f} to {gain[2]:.2f})"); R.gate("Is its 90% range honest?", .85 <= cover <= .95, f"{100 * cover:.0f}% of readings fell inside it"); R.notes.append("Check every step in config.json with a pharmacist before anyone sees this."); self.rule_notes(R); return R

    def decide(self, case):
        """case: the facts, `setting` now, and `past`: a list of {"setting", "reading"} so far, oldest first."""
        x, stop, odd = self.check(case)
        if stop: return stop
        if case.get("setting") is None: return self.answer("need_facts", "What step is this person on now?", unknown=["The step they are on now, and their latest readings."], next_steps=["Keep to the plan the care team has set until this is known."])
        row = {f: case[f] for f in self.facts}; past = [{**row, **p} for p in case.get("past", [])]; now = float(case["setting"]); r, u = self.c["reading"], self.c.get("reading_unit", ""); U = " " + u if u else ""; bad = self.c["danger_below"]; lo, hi = self.c["target"]; V = [float(p["reading"]) for p in past]; off, rules, halt, H = self.ruled({**row, "setting": now, **({"latest reading": V[-1], "lowest reading": min(V)} if V else {})})
        if halt: return halt
        if V and min(V) < bad: off |= {"up", "keep"}; rules = [say("rule", f"Safety rule: a {r} of {min(V):g}{U} is below {bad:g}, the danger line. So it can't stay the same or go up.", ["safety rule"])] + rules
        held = [] if not V or V[-1] > hi else [say("steady", f"The latest {r} isn't above the range, so it doesn't go up.", ["range"])]; off |= {"up"} if held else set()
        way = lambda s: "keep" if s == now else "up" if s > now else "down"; S = [s for s in self.c["settings"] if (abs(s - now) <= self.c["biggest_step"] or s == now) and way(s) not in off]
        if not S: return self.answer("held", f"{'This ' + r + ' is too low' if V and min(V) < bad else 'A safety rule stops every step'}, and there is no safe step left. Ask now.", rules, "", list(odd), ["Ask a pharmacist or a senior now."], rule=True)
        if len(past) < 2 and not (V and min(V) < bad): return self.guard(self.answer("need_facts", "Too little is known about how this person responds.", rules, "", [f"{2 - len(past)} more reading{'s' if len(past) < 1 else ''} at a known step."], ["Keep to the plan the care team has set, and take the next reading."]), odd)
        C = {s: self.chances(past, row, s) for s in S}; safe = [s for s in S if C[s]["too_low"] <= self.c["most_risk"]]; name = lambda s: f"Step {s:g}" + (" (now)" if s == now else ""); n = {"options": {name(s): C[s]["in_range"] for s in S}, "details": {f"{s:g}": C[s] for s in S}, "ruled_out": [{"up": "Going up", "keep": "Staying the same", "down": "Going down"}[w] for w in ("up", "keep", "down") if w in off], "rule": bool(rules)}
        if not safe and "keep" not in off: return self.answer("ask", f"Every step carries a real chance of a {r} that is too low. Ask now.", rules + [say("low", f"Even at the lowest step, the chance of going under {bad:g} is {pc(min(c['too_low'] for c in C.values()))}.", ["lowest"])], "", next_steps=["Ask a pharmacist or a senior now."], **n)
        best = max(safe, key=lambda s: (round(C[s]["in_range"], 2), -abs(s - now))) if safe else min(S)
        if safe and max(C[s]["in_range"] for s in safe) < .05: best = min(safe, key=lambda s: abs(C[s]["expected"] - (lo + hi) / 2))      # every step misses the range, so take the nearest
        else: best = now if now in safe and C[best]["in_range"] - C[now]["in_range"] < .05 else best
        b = C[best]; word = f"Stay on step {now:g}" if best == now else f"Go {'up' if best > now else 'down'} one step, from {now:g} to {best:g}"
        why = rules + [say("expected", f"On step {best:g}, the next {r} should be about {b['expected']:.{0 if b['expected'] > 30 else 1}f}{U}, most likely {b['range'][0]:.{0 if b['expected'] > 30 else 1}f} to {b['range'][1]:.{0 if b['expected'] > 30 else 1}f}.", [r.lower()]), say("chance", f"The chance of being in range ({lo:g} to {hi:g}) is {pc(b['in_range'])}. The chance of going below {bad:g} is {pc(b['too_low'])}.", ["in range", "below"])] + (held if not rules else [])
        a = self.answer("keep" if best == now else "up" if best > now else "down", word + ".", why, f"a reading far from {b['expected']:.{0 if b['expected'] > 30 else 1}f} would mean this person responds differently than it thinks.", next_steps=[*(q["do"] for q in H if q.get("do")), *(["Treat the low first, and find out why it happened."] if V and min(V) < bad else []), *(self.c.get("check_first") or []), "Ask again with the next reading."], **n); return self.guard(a, [] if rules else odd)

    def levers(self, case):
        """What else the screen lets you drag: the latest reading."""
        if not case.get("past"): return {}
        lo, hi = self.c["target"]; w = hi - lo; d = self.c["danger_below"]; V = sorted({round(float(v), 0 if hi > 30 else 1) for v in [*np.linspace(max(0, d - w * .4), hi + w * 1.5, 14), case["past"][-1]["reading"]]})
        return {f"latest {self.c['reading']}": (V, lambda v: {**case, "past": [*case["past"][:-1], {**case["past"][-1], "reading": v}]}, case["past"][-1]["reading"])}

    def example(self, rows, k):
        by = {}; [by.setdefault(r["id"], []).append(r) for r in rows]; v = list(by.values())[[1, 6, 12][k]]; t = [3, 6, 1][k]; return {**{f: v[t][f] for f in self.facts}, "setting": v[t - 1]["setting"], "past": [{"setting": r["setting"], "reading": r["reading"]} for r in v[:t]]}

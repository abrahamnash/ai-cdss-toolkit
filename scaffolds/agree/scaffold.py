"""Agree. What does this person want?

It never predicts what someone wants from who they are. It asks. A few short choices ("would you rather...") show what they would trade for
what, and it picks each next question to learn the most. Then it lays out the real options in that light. The person can overrule all of it.
Table, for a sensible starting point: past choices. `id`, and for each thing that matters the difference between choice A and B (`d_<name>`),
and `chose_a` (1 or 0). `options` in config.json say what each option brings, from trials.
"""
import numpy as np
from ..core import Report, Scaffold, bootstrap, say


class Tool(Scaffold):
    name, asks = "agree", "What does this person want?"
    bars = ("How often each option fits best", "percent", "high")
    extra = {"matters": None, "option_brings": None, "most_questions": 8}

    def __init__(self, c):
        c.setdefault("matters", None)
        if not c["matters"]: c["matters"] = {"living longer": 1, "feeling well day to day": 1, "fewer hospital days": 1, "avoiding side effects": 1}
        super().__init__(c); self.M = list(c["matters"]); k = len(self.M)
        if not c.get("option_brings"): r = np.random.default_rng(len(self.options)); c["option_brings"] = {o: {m: round(float(v), 2) for m, v in zip(self.M, r.uniform(.2, .8, k))} for o in self.options}
        self.B = np.array([[float(c["option_brings"][o][m]) for m in self.M] for o in self.options])

    def demo(self, n=900, seed=0):
        r = np.random.default_rng(seed); k = len(self.M); R = []
        for i in range(n):
            w = np.exp(r.normal(0, 1.4, k)); w /= w.sum()
            for q in range(10): i2, j2 = r.choice(k, 2, replace=False); d = np.zeros(k); d[i2], d[j2] = r.choice([.25, .5]), -r.choice([.25, .5]); R.append({"id": f"p{i}", "when": i, **{f"d_{m}": float(v) for m, v in zip(self.M, d)}, "chose_a": int(r.random() < 1 / (1 + np.exp(-12 * d @ w)))})
        return R

    def grid(self, rows): return np.array([[float(r[f"d_{m}"]) for m in self.M] for r in rows]), np.array([int(r["chose_a"]) for r in rows])

    def update(self, D, y, steps=25):
        """What the answers say about this person: best guess and how unsure (Laplace, starting from what is common)."""
        w, P0 = self.w0_.copy(), np.linalg.inv(self.V0_)
        for _ in range(steps):
            p = 1 / (1 + np.exp(-D @ w)) if len(D) else np.zeros(0); H = P0 + (D.T * (p * (1 - p))) @ D if len(D) else P0; g = P0 @ (w - self.w0_) + (D.T @ (p - y) if len(D) else 0); s = np.linalg.solve(H, g); w = w - s
            if abs(s).max() < 1e-6: break
        return w, np.linalg.inv(H)

    def fit(self, rows, tune=None):
        k = len(self.M); self.w0_, self.V0_ = np.full(k, 3.), 9 * np.eye(k); by = {}; [by.setdefault(r["id"], []).append(r) for r in rows]
        for _ in range(12):
            U, C = [], np.zeros((k, k))
            for v in by.values(): w, V = self.update(*self.grid(v)); U.append(w); C += V
            U = np.array(U); self.w0_ = U.mean(0); d = U - self.w0_; self.V0_ = (C + d.T @ d) / len(U) + 1e-3 * np.eye(k)
        return self

    def next_question(self, w, V, seed=0):
        """The trade that splits this person's likely answers best, among clear two-sided ones."""
        r = np.random.default_rng(seed); best = None
        for _ in range(300):
            d = np.zeros(len(self.M)); i, j = r.choice(len(self.M), 2, replace=False); d[i], d[j] = r.choice([.25, .5]), -r.choice([.25, .5]); m, s = d @ w, d @ V @ d; gain = s * (lambda p: p * (1 - p))(1 / (1 + np.exp(-m)))
            if best is None or gain > best[0]: best = (gain, d)
        return best[1]

    def weights(self, w): v = np.clip(w, 0, None); return v / v.sum() if v.sum() else np.full(len(v), 1 / len(v))

    def leaning(self, w, V, draws=2000, seed=0):
        """How often each option comes out best, given what is still unsure."""
        W = np.random.default_rng(seed).multivariate_normal(w, V, draws); return np.bincount((np.clip(W, 0, None) @ self.B.T).argmax(1), minlength=len(self.options)) / draws

    def test(self, rows):
        by = {}; [by.setdefault(r["id"], []).append(r) for r in rows]; A, N, G = [], [], []
        for i, v in by.items():
            if len(v) < 4: continue
            D, y = self.grid(v); w, _ = self.update(D[:-2], y[:-2]); A += list(((D[-2:] @ w > 0).astype(int) == y[-2:]).astype(float)); N += list(((D[-2:] @ self.w0_ > 0).astype(int) == y[-2:]).astype(float)); G += [i, i]
        g = bootstrap(np.array(A) - np.array(N), G); R = Report(self.name, len(by)); R.score("Knows the person", "Guesses their next two choices right", np.mean(A), np.mean(N), "Assuming they are like most people", show="in 100", means="After a few questions, it guesses the person's next choice right {tool} times in 100."); R.gate("At least 50 people?", len(by) >= 50, f"{len(by)}"); R.gate("Is asking better than assuming?", g[1] > 0, f"{100 * g[0]:.0f} more right per 100 choices (95% range {100 * g[1]:.0f} to {100 * g[2]:.0f})"); src = self.c.get("brings_source"); R.gate("Do the option results come from trials?", bool(src), str(src or "Not yet: the numbers in option_brings are made up")); R.notes.append("Test it with real patients sitting next to you. Ask whether the questions made sense, and whether the result felt like them."); return R

    def words(self, d):
        up, dn = [self.M[i] for i in np.where(d > 0)[0]], [self.M[i] for i in np.where(d < 0)[0]]; size = lambda v: "a lot more" if abs(v) > .4 else "a bit more"; return f"Would you rather have {size(d[d > 0][0])} of '{up[0]}', or {size(d[d < 0][0])} of '{dn[0]}'?"

    def decide(self, case):
        """case: {"choices": [{"d_...": .5, ..., "chose_a": 1}], "can_decide": True, "overrule": "their own words, if any"}."""
        C = case.get("choices") or []; D, y = self.grid(C) if C else (np.zeros((0, len(self.M))), np.zeros(0)); w, V = self.update(D, y); s = self.weights(w); L = self.leaning(w, V); o = np.argsort(-L); n = {"weights": dict(zip(self.M, s.round(3).tolist())), "options": dict(zip(self.options, L.round(3).tolist()))}
        n = {"weights": n["weights"]} if len(C) < 3 or case.get("can_decide") is not True else n      # no leaning is shown before the person has been asked
        if case.get("overrule"): return self.answer("their_words", "Go with what they said.", [say("words", f"In their own words: {case['overrule']}", ["own words"])], next_steps=["Write it down as they said it."], **n)
        if case.get("can_decide") is not True: return self.answer("need_facts", "First, can this person make this decision today?", unknown=["Can they understand it, weigh it up and tell you their choice?"], next_steps=["Start from the view that they can. Give time, an interpreter or a quieter room if that would help.", "If they can't today, follow the law where you work on who decides with them."], **n)
        if len(C) < 3 or (L[o[0]] < .8 and len(C) < self.c["most_questions"]): n.pop("options", None); d = self.next_question(w, V, len(C)); return self.answer("ask", self.words(d), [], "", [], [f"Question {len(C) + 1} of up to {self.c['most_questions']}. They can skip it or stop."], question={f"d_{m}": float(v) for m, v in zip(self.M, d)}, **n)
        t = np.argsort(-s); why = [say("matters", f"What matters most to them: {self.M[t[0]]}, then {self.M[t[1]]}.", [self.M[t[0]].lower()]), say("fit", f"{self.options[o[0]]} fits that best in {100 * L[o[0]]:.0f} of 100 ways of reading their answers.", [self.options[o[0]].lower()])]
        top = int(self.B[:, t[0]].argmax())
        if top != o[0]: return self.answer("no_clear_fit", f"These pull in different directions. Talk it through.", why[:1] + [say("top", f"{self.options[top]} is better for what matters most to them. {self.options[o[0]]} is better for the rest.", [self.options[top].lower()])], "", next_steps=["Don't let a score settle this.", "Ask: if you could only keep one of these, which would it be?", *(self.c.get("check_first") or [])], **n)
        if L[o[0]] < .8: return self.answer("no_clear_fit", f"Both {self.options[o[0]]} and {self.options[o[1]]} could fit.", why, "", next_steps=[*(self.c.get("check_first") or []), "Talk it through. Either can be right."], **n)
        return self.answer("fits", f"{self.options[o[0]]} fits what they said.", why, f"a change in what matters most to them.", next_steps=[*(self.c.get("check_first") or []), "Show them this, and ask: does that sound right?", "They can choose something else."], **n)

    def example(self, rows, k):
        """One who has answered enough to lean one way, one just starting, and one where nobody has asked if they can decide."""
        by = {}; [by.setdefault(r["id"], []).append(r) for r in rows]; S = list(by.values())
        if k == 0: return next((c for c in ({"can_decide": True, "choices": v[:8]} for v in S[:40]) if self.decide(c).answer == "fits"), {"can_decide": True, "choices": S[3][:8]})
        return {"can_decide": True if k < 2 else None, "choices": S[3 + k][:[8, 1, 0][k]]}

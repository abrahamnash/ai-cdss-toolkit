"""Estimate. How likely is it, and is that high enough to act on?

Table: one row per person. The facts, and `outcome` (1 it happened, 0 it didn't). Optional: id, when, group.
A short model you can read is compared with a black box. The black box is used only if it is clearly better. In `never_if`, name the advice
(`if_high` or `if_low`, word for word) that must never be given to someone.
"""
import numpy as np
from cdss.ingredients import RiskNow, black_box, choose_model, readable
from cdss.trust import adds_up, deletion_test, steadiness
from ..core import Report, Scaffold, auc, bootstrap, calibration, net_benefit, pc, say


class Tool(Scaffold):
    name, asks = "estimate", "How likely is it?"
    bars = ("Chance now", "percent", "none")
    extra = {"outcome": "the outcome", "act_above": .2, "if_high": "Act", "if_low": "Don't act, and watch", "never_if": []}

    def choices(self): return [self.c["if_high"], self.c["if_low"]]

    def demo(self, n=3000, seed=0):
        r = np.random.default_rng(seed); X = self.people(n, r); w = self.pushes(np.random.default_rng(3).uniform(.25, .8, X.shape[1]) * np.where(np.arange(X.shape[1]) % 3 == 1, -1, 1)); z = (X - 5) @ w + self.world("base", -1.6)
        y = r.random(n) < 1 / (1 + np.exp(-z)); return [{"id": f"p{i}", "when": i, **{f: round(float(v), 1) for f, v in zip(self.facts, x)}, "group": "AB"[i % 3 == 0], "outcome": int(k)} for i, (x, k) in enumerate(zip(X, y))]

    def fit(self, rows, tune=None):
        tune = tune or rows[len(rows) * 3 // 4:]; X = self.learn_facts(rows); y = np.array([int(r["outcome"]) for r in rows]); Xt, yt = self.fill(self.X(tune)), np.array([int(r["outcome"]) for r in tune])
        a, b = readable().fit(X, y), black_box().fit(X, y); pick = choose_model(lambda Z: a.predict_proba(Z)[:, 1], lambda Z: b.predict_proba(Z)[:, 1], Xt, yt); self.kind_, self.chosen_ = pick["use"], pick["why"]
        self.m_ = RiskNow(self.facts, {f["name"]: f.get("unit", "") for f in self.c["facts"]}, readable() if self.kind_ == "readable" else black_box()).fit(X, y, Xt, yt); return self

    def past(self, k):
        """The flip point, moved on to the next value this fact can really take."""
        step = next(f for f in self.c["facts"] if f["name"] == k["name"]).get("step") or .1; r = np.floor if k["to"] < k["from"] else np.ceil; return round(float(r(k["to"] / step) * step), 3)

    def p(self, rows): return self.m_.chance(self.fill(self.X(rows)))

    def test(self, rows):
        y, p, line = np.array([int(r["outcome"]) for r in rows]), self.p(rows), self.c["act_above"]; R = Report(self.name, len(rows)); one = self.fill(self.X(rows)); best = max(range(one.shape[1]), key=lambda j: abs(auc(y, one[:, j]) - .5)); rival = max(auc(y, one[:, best]), 1 - auc(y, one[:, best])); a = auc(y, p); cal = calibration(y, p)
        R.score("Telling people apart", "Ranks a person who had it above one who didn't", a, rival, f"The best single fact ({self.facts[best]})", show="in 100", means="Take two people, one who had it and one who didn't. It gives the higher chance to the right one {tool} times in 100. A coin toss gets 50."); R.score("Honest chances", "Gap between the chance it gives and what happened", 100 * cal, None, better="lower", show="points", means="When it says 20 in 100, the truth is usually within {tool} points of that.")
        nb, every = 100 * net_benefit(y, p, line), 100 * max(0, net_benefit(y, np.ones_like(p), line)); gain = bootstrap(np.arange(len(y)), stat=lambda i: 100 * (net_benefit(y[i.astype(int)], p[i.astype(int)], line) - max(0, net_benefit(y[i.astype(int)], np.ones(len(i)), line)))); R.score("Worth using", "True finds per 100 people, after false alarms", nb, every, "Acting on everyone, or no one", show="per 100", means="For every 100 people, using it is worth {tool} people rightly helped, once needless action is taken off.")
        R.gate("At least 100 people had the outcome?", y.sum() >= 100, f"{int(y.sum())} did in this test set"); R.gate("Are its chances honest?", cal <= .05, f"Off by {100 * cal:.1f} points on average"); R.gate("Better than acting on everyone, or no one?", gain[1] > 0, f"{gain[0]:.1f} more true finds per 100 people (95% range {gain[1]:.1f} to {gain[2]:.1f})")
        g = {k: auc(y[i], p[i]) for k in {r.get("group") for r in rows} - {None} for i in [np.array([r.get("group") == k for r in rows])] if y[i].sum() >= 10}
        if len(g) > 1: R.gate("Equally good in every group?", max(g.values()) - min(g.values()) <= .08, ", ".join(f"{k} {v:.2f}" for k, v in sorted(g.items())))
        ex = self.m_.explainer(); d = deletion_test(ex, one[:40]); s = steadiness(ex, one[:40]); R.gate("Can its reasons be trusted?", adds_up(ex, one[:40]) < .01 and d["top"] > d["random"] and s >= .8, f"Hiding its top two reasons moves the answer by {d['top']:.2f}, and two random facts by {d['random']:.2f}. The top reason survives a small nudge {100 * s:.0f}% of the time")
        R.notes.append(f"It uses the {self.kind_} model. {self.chosen_}"); self.rule_notes(R); return R

    def decide(self, case):
        x, stop, odd = self.check(case)
        if stop: return stop
        off, rules, halt, H = self.ruled(case)
        if halt: return halt
        p, line, o = float(self.m_.chance(x[None])[0]), self.c["act_above"], self.c["outcome"]; ex = self.m_.explainer(line=line); c = ex.counterfactual(x); high = p >= line
        why = [say("chance", f"The chance of {o} is {pc(p)}. It is set to act at {pc(line)} or more.", ["chance"])] + [s for s in ex.statements(x, 3) if s["kind"] == "attribution"]
        if len(self.m_.still_possible(x)) > 1: why.append(say("unsure", "It could go either way. Among people it was checked on, this chance doesn't rule out either outcome.", ["either way"]))      # conformal prediction: an honest "not sure"
        flip = f"if {' and '.join(f'the {k['name']} were {self.past(k):g} instead of {k['from']:g}' for k in c['changes'])}, the model would answer differently." if c else ""
        said = self.c["if_high" if high else "if_low"]
        if said in off or len(off) == 2: return self.answer("held", (next((r["instead"] for r in H if r.get("instead")), None) or next((a for a in self.choices() if a not in off), "Ask someone senior now")).rstrip(".") + ".", rules + why[:1], "", list(odd), self.first_steps(*(r["do"] for r in H if r.get("do"))), chance=p, line=line, rule=True)
        why = rules + why
        return self.guard(self.answer("high" if high else "low", self.c["if_high" if high else "if_low"] + ".", why, flip, next_steps=[*(self.c.get("check_first") or []), "Ask again if a fact changes."], chance=p, line=line), odd)

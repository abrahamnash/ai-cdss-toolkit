"""Watch. Is it time to call for help?

Table: one row per person per hour. `id`, `when` (hours), the facts, and `event` (1 in the hour the bad thing happened).
It looks at the latest value, where it is heading and how jumpy it is. The alarm line is set by how many false alarms your staff can bear, not
by a formula. Every alarm has an owner and a deadline: if nobody answers, it moves up. After an answered alarm it stays quiet for a while.
There is a second, higher line, `urgent_above`, and a list of readings in `urgent_if` that are an emergency by themselves. Past either one, the
call goes straight to the last name on the ladder, now, and it never goes quiet.
"""
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from ..core import Report, Scaffold, auc, bootstrap, pc, say
from ..rules import OPS, parse


class Tool(Scaffold):
    name, asks = "watch", "Is it time to call for help?"
    bars = ("Chance in the next hours", "percent", "none")
    extra = {"outcome": "getting much worse", "ahead": 6, "quiet": 6, "unit": "hour", "day": 24, "day_name": "day", "false_alarms_per_person_day": .25, "ladder_unit": "minute", "ladder": [["the nurse in charge", 15], ["the doctor on call", 15], ["the rapid response team", 0]], "urgent_above": .5, "urgent_if": []}

    def __init__(self, c): super().__init__(c); self.U = [{**r, "test": parse(r["if"], self.facts)} for r in c.get("urgent_if") or []]

    def urgent(self, r, p):
        """Why this can't wait, or an empty list. One dangerous reading is enough, whatever the model says."""
        hit = [q for q in self.U if all(r.get(f) is not None and OPS[o](float(r[f]), v) for f, o, v in q["test"])]; top = self.c.get("urgent_above"); name = lambda q: q["test"][0][0]
        return [say("rule", f"Safety rule: {q['because'][0].lower() + q['because'][1:].rstrip('.')}. {name(q)[0].upper() + name(q)[1:]}: {float(r[name(q)]):g}{' ' + self.units[name(q)] if self.units.get(name(q)) else ''}.".replace(" %", "%"), ["safety rule"]) for q in hit] + ([say("urgent", f"The chance of {self.c['outcome']} in the next {self.c['ahead']} {self.c['unit']}s is {pc(p)}. At {pc(top)} or more, it goes straight to {self.c['ladder'][-1][0]}.", ["next"])] if top is not None and p >= top else [])

    def demo(self, n=700, seed=0):
        """Most people stay steady. One in five drifts for some hours before the event."""
        r = np.random.default_rng(seed); R = []
        for i, x in enumerate(self.people(n, r, 1.1)):
            end = int(r.integers(24, 60)); bad = r.random() < .22; at = end - 1 if bad else None; lead = r.integers(8, 16); v = x.copy()
            for t in range(end):
                drift = np.zeros(len(v))
                if bad and t > at - lead: drift += self.pushes([.3, -.2] + [0] * len(v))[:len(v)]
                x = x + drift; v = np.clip(x + r.normal(0, .5, len(x)), 0, 10); R.append({"id": f"p{i}", "when": t, **{f: round(float(a), 1) for f, a in zip(self.facts, v)}, "event": int(bad and t == at)})
        return R

    def series(self, rows):
        by = {}; [by.setdefault(r["id"], []).append(r) for r in rows]
        for v in by.values(): v.sort(key=lambda r: float(r["when"]))
        return by

    def shape(self, v, i, back=6):
        """Now, the change over the last few hours, and the swing, for each fact."""
        X = self.fill(self.X(v[max(0, i - back + 1):i + 1])); t = np.array([float(r["when"]) for r in v[max(0, i - back + 1):i + 1]]); s = ((t - t.mean()) @ (X - X.mean(0)) / max(((t - t.mean()) ** 2).sum(), 1e-9)) if len(t) > 1 else np.zeros(X.shape[1]); return np.concatenate([X[-1], X.mean(0), s, X.std(0)])

    def grid(self, rows):
        Z, y, who, when = [], [], [], []
        for k, v in self.series(rows).items():
            ev = next((float(r["when"]) for r in v if int(float(r.get("event") or 0))), None)
            for i, r in enumerate(v):
                t = float(r["when"])
                if ev is not None and t >= ev: break
                Z.append(self.shape(v, i)); y.append(int(ev is not None and ev - t <= self.c["ahead"])); who.append(k); when.append(t)
        return np.array(Z), np.array(y), np.array(who, str), np.array(when)

    def span(self, who, when):
        """How long everyone was watched, added up, in days (or whatever `day` stands for)."""
        return max(sum(np.ptp(when[who == k]) + 1 for k in set(who.tolist())) / self.c["day"], 1e-9)

    def alarms(self, p, who, when, line, top=None):
        """Hours when a new alarm starts, after the quiet time is applied. Crossing the higher line, `top`, breaks the quiet. It is then one alarm that keeps sounding, so it counts once."""
        on = np.zeros(len(p), bool); last, loud = {}, {}
        for i in np.lexsort((when, who)):
            now = top is not None and p[i] >= top
            if (now and not loud.get(who[i])) or (p[i] >= line and not now and when[i] - last.get(who[i], -1e9) >= self.c["quiet"]): on[i] = True; last[who[i]] = when[i]
            loud[who[i]] = now
        return on

    def fit(self, rows, tune=None):
        self.learn_facts(rows); Z, y, _, _ = self.grid(rows); self.m_ = make_pipeline(StandardScaler(), LogisticRegression(C=.3, max_iter=3000)).fit(Z, y); Z, y, who, when = self.grid(tune or rows); p = self.p(Z); days = self.span(who, when); L = np.unique(np.quantile(p, np.linspace(.5, .999, 120)))
        self.line_ = next((float(l) for l in L if (self.alarms(p, who, when, l, self.c.get("urgent_above")) & (y == 0)).sum() / days <= self.c["false_alarms_per_person_day"]), float(L[-1])); return self

    def p(self, Z): return self.m_.predict_proba(Z)[:, 1]

    def early(self, on, y, who, when, rows):
        ev = {k: next((float(r["when"]) for r in v if int(float(r.get("event") or 0))), None) for k, v in self.series(rows).items()}; lead = {}
        for k, e in ev.items():
            if e is not None: h = [e - t for t in when[(who == str(k)) & on & (y == 1)]]; lead[k] = max(h) if h else None
        return lead

    def test(self, rows):
        Z, y, who, when = self.grid(rows); p = self.p(Z); on = self.alarms(p, who, when, self.line_, self.c.get("urgent_above")); high = self.c.get("urgent_above"); L = self.early(on | (p >= high if high is not None else False), y, who, when, rows); days = self.span(who, when); false = (on & (y == 0)).sum() / days; got = np.array([v is not None for v in L.values()], float); nf = len(self.facts); d = [max(auc(y, Z[:, j]), 1 - auc(y, Z[:, j])) for j in range(nf)]; j = int(np.argmax(d)); z = Z[:, j] * (1 if auc(y, Z[:, j]) >= .5 else -1)
        for l in np.unique(np.quantile(z, np.linspace(.5, .999, 120))):
            o = self.alarms(z, who, when, l)
            if (o & (y == 0)).sum() / days <= self.c["false_alarms_per_person_day"]: break
        rival = np.array([v is not None for v in self.early(o, y, who, when, rows).values()], float); R = Report(self.name, len(set(who))); R.score("Caught in time", f"Share of events with an alarm in the {self.c['ahead']} {self.c['unit']}s before", got.mean(), rival.mean(), f"One limit on {self.facts[j]}, with as many false alarms", show="in 100", means=f"Of every 100 people who had {self.c['outcome']}, it warned about {{tool}} in the {self.c['ahead']} {self.c['unit']}s before."); R.score("Warning", f"Typical {self.c['unit']}s of warning", np.median([v for v in L.values() if v is not None] or [0]), show=f"{self.c['unit']}s", means=f"When it does warn, staff usually have about {{tool}} {self.c['unit']}s to act."); R.score("False alarms", f"Per person per {self.c['day_name']}", false, None, better="lower", show=f"a {self.c['day_name']}", means=f"That is about {100 * false:.0f} false alarms a {self.c['day_name']} for every 100 people watched."); g = bootstrap(got - rival); own = on & (y == 1)
        R.gate("At least 30 events to test on?", len(L) >= 30, f"{len(L)}"); R.gate("No more false alarms than staff agreed to bear?", round(false, 2) <= self.c["false_alarms_per_person_day"], f"{false:.2f} per person per {self.c['day_name']}. The limit is {self.c['false_alarms_per_person_day']:g}"); R.gate("Catches more than one simple limit?", g[1] > 0, f"{100 * g[0]:.0f} more per 100 events (95% range {100 * g[1]:.0f} to {100 * g[2]:.0f})"); R.gate("Is there time to act?", np.median([v for v in L.values() if v is not None] or [0]) >= self.c["ahead"] / 3, f"{np.median([v for v in L.values() if v is not None] or [0]):.0f} {self.c['unit']}s of warning, typically"); top = self.c.get("urgent_above")
        if top is not None or self.U: n_up = sum(bool(self.urgent(dict(zip(self.facts, q[:nf])), v)) for q, v in zip(Z, p)); R.notes.append(f"{f'At {pc(top)} or more, or on' if top is not None else 'On'} one of {len(self.U)} dangerous readings, it calls {self.c['ladder'][-1][0]} at once, and never goes quiet. {n_up:,} of {len(p):,} readings here did that")
        R.gate("Does every alarm have an owner?", len(self.c["ladder"]) >= 2, " then ".join(f"{w} ({m} {self.c['ladder_unit']}s)" if m else w for w, m in self.c["ladder"])); R.notes.append(f"Of every 10 alarms, about {10 * own.sum() / max(on.sum(), 1):.0f} are real. Tell the staff that."); moved = [f for f, v in self.has_it_drifted(rows).items() if v > .2]; R.notes.append(f"Since it learned, these readings have moved: {', '.join(moved)}. Look again before you rely on it." if moved else "The people it was tested on look like those it learned from."); return R

    def decide(self, case):
        """case: {"rows": the last few hours}. Optional: {"alarm_minutes_ago": 40} for an alarm nobody has answered."""
        v = sorted(case.get("rows") or [], key=lambda r: float(r["when"]))
        if not v: return self.answer("need_facts", "No readings yet.", unknown=["The latest readings."])
        x, stop, odd = self.check(v[-1])
        if stop: return stop
        z = self.shape(v, len(v) - 1); p = float(self.p(z[None])[0]); nf = len(self.facts); w = self.m_[-1].coef_[0] * (self.m_[0].transform(z[None])[0]); push = w.reshape(4, nf).sum(0); top = np.argsort(-push)[:2]; slow = .03 * self.X_.std(0) + 1e-9; why = [say("chance", f"The chance of {self.c['outcome']} in the next {self.c['ahead']} {self.c['unit']}s is {pc(p)}. The alarm sounds at {pc(self.line_)}.", ["next", "alarm"])] + [say("trend", f"The {self.facts[j]} is {z[j]:g}, {'rising' if z[2 * nf + j] > slow[j] else 'falling' if z[2 * nf + j] < -slow[j] else 'steady'}.", [self.facts[j].lower()]) for j in top if push[j] > 0 and p >= self.line_]; ago = case.get("alarm_minutes_ago"); n = {"chance": p, "line": self.line_}
        top = self.c["ladder"][-1][0]; now = self.urgent(v[-1], p); Q = self.c["quiet"]; unit = self.c["ladder_unit"]
        if now: return self.guard_loud(self.answer("urgent", f"Call {top} now.", now + why[1:], "", next_steps=["Stay with this person, and start first help while they come.", *([f"The first alarm was {ago:g} {unit}s ago, and nobody has answered."] if ago is not None else []), "It keeps sounding until someone is at the bedside. It never goes quiet on its own."], owner=top, quiet=0, rule=now[0]["kind"] == "rule", **n), [])
        if ago is not None:
            t = 0
            for i, (who, m) in enumerate(self.c["ladder"]):
                t += m
                if ago < t or i == len(self.c["ladder"]) - 1: return self.answer("escalate" if i else "waiting", f"Call {who} now." if i else f"Waiting for {who}.", why, "someone answering the alarm.", next_steps=[f"The alarm sounded {ago:g} {unit}s ago and nobody has answered."], owner=who, **n)
        if p >= self.line_: who, m = self.c["ladder"][0]; return self.guard_loud(self.answer("call", f"See this person within {m} {unit}s. Call {who}.", why, f"a chance under {pc(self.line_)}.", next_steps=[*(self.c.get("check_first") or []), f"If nobody has come in {m} {unit}s, it calls {self.c['ladder'][1][0]}.", f"Once someone has come, it stays quiet for {Q} {self.c['unit']}{'s' if Q != 1 else ''}, unless things get worse."], owner=who, quiet=Q, **n), odd)
        return self.guard_loud(self.answer("steady", "No call needed on these readings.", why, f"a chance of {pc(self.line_)} or more{', or one dangerous reading' if self.U else ''}.", next_steps=["Keep the usual checks. If you are worried, call anyway."], **n), odd)

    def guard_loud(self, a, odd):
        """An odd reading must never silence an alarm, so it is added as a warning and the answer stands."""
        a.unknown = list(odd) + a.unknown; return a

    def example(self, rows, k): S = list(self.series(rows).values()); bad = [v for v in S if int(v[-1]["event"])]; v = bad[2][:-2] if k == 0 else next(u for u in S if not int(u[-1]["event"]))[:20] if k == 1 else bad[4][:-1]; return {"rows": v[-8:], **({"alarm_minutes_ago": 25} if k == 2 else {})}

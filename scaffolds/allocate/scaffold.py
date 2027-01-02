"""Allocate. Who goes next, and who gets the bed?

Table of the past, to learn from: one row per case. `id`, `day`, `kind`, `minutes` (how long it took), `harm_per_day` (how much waiting hurts,
from 0 to 1, set by clinicians), and optional `group`. The list to order has the same columns without `minutes`, plus `waited` in days.
It learns how long each kind of case takes, overruns included. Then it finds the plan that does the least harm from waiting within the hours
you have. Nobody can wait for ever, however low their score. Anyone whose harm is at or above `must_go`, or who has reached the longest wait, is
placed before everyone else. If even they don't fit, it says so first and asks for more room. Emergencies never belong on this list.
"""
import contextlib, os
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from ..core import Report, Scaffold, bootstrap, say


@contextlib.contextmanager
def quiet():
    """The solver writes to the screen from its own C code. This hides that, and nothing else."""
    old = os.dup(1); off = os.open(os.devnull, os.O_WRONLY); os.dup2(off, 1)
    try: yield
    finally: os.dup2(old, 1); os.close(old); os.close(off)


class Tool(Scaffold):
    name, asks = "allocate", "Who goes next, and who gets the bed?"
    keep_together = "day"                            # a day's list is planned as a whole
    bars = ("Need, highest first", "number", "high")
    extra = {"places": {"Room 1": 480, "Room 2": 480}, "plan_for": .6, "longest_wait_days": 14, "thing": "case", "place": "room", "must_go": .8}

    def demo(self, n=2400, seed=0):
        r = np.random.default_rng(seed); K = {"short": (45, .25), "medium": (100, .3), "long": (210, .35)}; R = []
        for i in range(n): k = str(r.choice(list(K), p=[.4, .4, .2])); m, s = K[k]; R.append({"id": f"c{i}", "day": i // 16, "kind": k, "minutes": round(float(m * np.exp(r.normal(0, s)))), "harm_per_day": round(float(r.beta(1.2, 4)), 2), "waited": int(r.integers(0, 10)), "group": "AB"[int(r.random() < .3)]})
        return R

    def fit(self, rows, tune=None):
        """Typical length of each kind, and how much it varies. Rare kinds borrow from the rest."""
        L = {}; [L.setdefault(str(r["kind"]), []).append(np.log(float(r["minutes"]))) for r in rows if r.get("minutes")]; every = np.concatenate([v for v in L.values()]); s = every.std(); self.len_ = {k: ((np.sum(v) + 5 * every.mean()) / (len(v) + 5), float(np.sqrt((np.sum((np.array(v) - np.mean(v)) ** 2) + 5 * s ** 2) / (len(v) + 5)))) for k, v in L.items()}; self.any_ = (every.mean(), s); return self

    def minutes(self, kind, share=None):
        from scipy.stats import norm
        m, s = self.len_.get(str(kind), self.any_); return float(np.exp(m + s * norm.ppf(share or self.c["plan_for"])))

    def need(self, r):
        """What a day more of waiting costs this person. It climbs as they near the longest wait, so nobody is left behind."""
        return float(r.get("harm_per_day") or 0) + max(0., float(r.get("waited") or 0) / self.c["longest_wait_days"]) ** 3

    def must(self, r): return float(r.get("harm_per_day") or 0) >= self.c.get("must_go", 2) or float(r.get("waited") or 0) >= self.c["longest_wait_days"]

    def plan(self, rows):
        """Best set of people for the time there is: a small whole-number program, solved exactly."""
        P = list(self.c["places"]); n, k = len(rows), len(P); d = np.array([self.minutes(r["kind"]) for r in rows]); w = np.array([self.need(r) for r in rows]); w = w + np.array([self.must(r) for r in rows]) * (1 + w.sum()); A = np.zeros((n + k, n * k)); cap = np.concatenate([np.ones(n), [float(self.c["places"][p]) for p in P]])
        for i in range(n):
            for j in range(k): A[i, i * k + j] = 1; A[n + j, i * k + j] = d[i]
        with quiet(): s = milp(-np.repeat(w, k), constraints=LinearConstraint(A, -np.inf, cap), integrality=np.ones(n * k), bounds=Bounds(0, 1), options={"time_limit": 10}); x = s.x.round().reshape(n, k) if s.x is not None else np.zeros((n, k)); out = {p: sorted([i for i in range(n) if x[i, j]], key=lambda i: -self.need(rows[i])) for j, p in enumerate(P)}; left = [i for i in range(n) if not x[i].any()]
        if not left and k > 1:                       # everyone fits, so share the work out evenly
            load = {p: 0. for p in P}; out = {p: [] for p in P}
            for i in np.argsort(-d): p = max(P, key=lambda p: self.c["places"][p] - load[p]); out[p].append(int(i)); load[p] += d[i]
            out = {p: sorted(v, key=lambda i: -self.need(rows[i])) for p, v in out.items()}
        return out, left

    def first_come(self, rows):
        left = dict(self.c["places"]); out = {p: [] for p in left}
        for i in sorted(range(len(rows)), key=lambda i: -float(rows[i].get("waited") or 0)):
            d = self.minutes(rows[i]["kind"]); p = max(left, key=left.get)
            if left[p] >= d: out[p].append(i); left[p] -= d
        return out

    def play(self, rows, plan):
        """What really happened with this plan: harm left waiting, people treated, and minutes past closing."""
        seen = {i for v in plan.values() for i in v}; late = sum(max(0., sum(float(rows[i]["minutes"]) for i in v) - self.c["places"][p]) for p, v in plan.items()); return sum(self.need(r) for i, r in enumerate(rows) if i not in seen), len(seen), late

    def test(self, rows):
        days = {}; [days.setdefault(r["day"], []).append(r) for r in rows]; A, B, W = [], [], {}
        for v in days.values():
            plan, _ = self.plan(v); A.append(self.play(v, plan)); B.append(self.play(v, self.first_come(v))); seen = {i for x in plan.values() for i in x}
            for i, r in enumerate(v):
                if r.get("group") is not None: W.setdefault(r["group"], []).append((i in seen, self.need(r)))
        A, B = np.array(A), np.array(B); R = Report(self.name, len(rows)); R.score("Harm left waiting", "Added up over everyone not reached that day", A[:, 0].mean(), B[:, 0].mean(), "Longest wait first", "lower", "a day", "Each person not reached adds their harm score for that day, from 0 to 1 or more. This is the daily total."); R.score("People reached", "People per day", A[:, 1].mean(), B[:, 1].mean(), "Longest wait first", show="a day", means="On a usual day, {tool} people get their turn."); R.score("Running late", "Minutes past closing per day", A[:, 2].mean(), B[:, 2].mean(), "Longest wait first", "lower", "minutes", "On a usual day, the rooms run {tool} minutes past closing, added together."); g = bootstrap(B[:, 0] - A[:, 0]); real = np.array([float(r["minutes"]) for r in rows]); guess = np.array([self.minutes(r["kind"]) for r in rows]); cover = float((real <= guess).mean())
        R.gate("At least 20 past days to test on?", len(days) >= 20, f"{len(days)} days"); R.gate("Less harm than longest wait first?", g[1] > 0, f"{g[0]:.2f} less per day (95% range {g[1]:.2f} to {g[2]:.2f})"); R.gate("Are its time guesses honest?", abs(cover - self.c["plan_for"]) <= .08, f"Planned for {100 * self.c['plan_for']:.0f} in 100 cases to fit, and {100 * cover:.0f} did"); R.gate("No more overrun than now?", A[:, 2].mean() <= B[:, 2].mean() + 15, f"{A[:, 2].mean():.0f} minutes a day, against {B[:, 2].mean():.0f}")
        if len(W) > 1:
            g, got, w = (np.array(x) for x in zip(*[(str(k), float(s), w) for k, v in W.items() for s, w in v])); bin_ = np.searchsorted(np.quantile(w, [.25, .5, .75]), w); rng = np.random.default_rng(0)
            def gap(i):
                """Biggest gap between groups, comparing only people in the same quarter of need."""
                m = {k: np.mean([got[i][(g[i] == k) & (bin_[i] == q)].mean() for q in range(4) if ((g[i] == k) & (bin_[i] == q)).any()]) for k in sorted(set(g))}; return max(m.values()) - min(m.values()), m
            d, m = gap(np.arange(len(g))); null = np.percentile([gap_ for gap_ in (self.shuffled(got, g, bin_, rng) for _ in range(300))], 95)
            R.gate("Same chance for equal need in every group?", d <= .1 or d <= null, ", ".join(f"{k} {100 * v:.0f}%" for k, v in m.items()) + f". Chance alone could give a gap of {100 * null:.0f} points")
        R.notes.append("Who set the harm scores matters more than the solver. Agree them in the open, and let people ask why they were passed over."); return R

    @staticmethod
    def shuffled(got, g, q, rng):
        """The gap between groups if the group labels meant nothing."""
        h = g.copy()
        for k in range(4): i = np.where(q == k)[0]; h[i] = rng.permutation(h[i])
        m = [np.mean([got[(h == k) & (q == b)].mean() for b in range(4) if ((h == k) & (q == b)).any()]) for k in set(g)]; return max(m) - min(m)

    def decide(self, case):
        """case: {"list": [rows]}."""
        L = case.get("list") or []
        if not L: return self.answer("need_facts", "The list is empty.", unknown=["Who is waiting?"])
        gaps = [f"How much does waiting hurt {r.get('id')}?" for r in L if r.get("harm_per_day") is None] + [f"What kind of {self.c['thing']} is {r.get('id')}?" for r in L if r.get("kind") is None]
        if gaps: return self.answer("need_facts", "Some people can't be placed yet.", unknown=gaps, next_steps=["Fill these in. Leaving someone out isn't safe."])
        plan, left = self.plan(L); name = lambda i: str(L[i]["id"]); first = max((i for v in plan.values() for i in v), key=lambda i: self.need(L[i]), default=None); why = [say("plan", f"{p}: {', '.join(name(i) for i in v) or 'nobody'}. About {sum(self.minutes(L[i]['kind']) for i in v):.0f} of {self.c['places'][p]:g} minutes.", [p.lower()]) for p, v in plan.items()]
        if left: j = max(left, key=lambda i: self.need(L[i])); why.append(say("left", f"{len(left)} {'has' if len(left) == 1 else 'have'} to wait. {name(j)} is the one to watch: waiting {L[j].get('waited', 0):g} day{'s' if L[j].get('waited', 0) != 1 else ''} so far.", [name(j).lower()]))
        stuck = sorted((i for i in left if self.must(L[i])), key=lambda i: -self.need(L[i]))
        if stuck: why.insert(0, say("rule", f"Safety rule: {', '.join(name(i) for i in stuck)} can't wait for another day, because of the harm or the time already waited.", ["safety rule"]))
        flip = f"another {self.minutes(L[max(left, key=lambda i: self.need(L[i]))]['kind']):.0f} minutes would let {name(max(left, key=lambda i: self.need(L[i])))} in." if left else ""
        return self.answer("plan" if not stuck else "held", f"{name(stuck[0])} can't wait, and doesn't fit. Find more room today." if stuck else f"Start with {name(first)}. {sum(map(len, plan.values()))} of {len(L)} fit today." if first is not None else "Nobody fits in the time there is.", why, flip, next_steps=[*(["Ask who decides on extra time, or on moving someone to another hospital."] if stuck else []), "An emergency goes first, and is never put on this list.", "Move anyone you disagree with, and say why.", "Run it again when something changes."], rule=bool(stuck), plan={p: [name(i) for i in v] for p, v in plan.items()}, waiting=[name(i) for i in left], options={name(i): round(self.need(L[i]), 3) for i in sorted(range(len(L)), key=lambda i: -self.need(L[i]))[:8]})

    def example(self, rows, k):
        d = sorted({r["day"] for r in rows}); N = list(self.c.get("list_names") or []); L = [{a: b for a, b in r.items() if a != "minutes"} for r in rows if r["day"] == d[k]]
        return {"list": [{**r, "id": N[(i + 7 * k) % len(N)]} if len(N) >= len(L) else r for i, r in enumerate(L)]}

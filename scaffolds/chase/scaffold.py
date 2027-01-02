"""Chase. Who follows this up, and has it been lost?

Table of the past: one row per thing that was sent: a blood test, a scan, a referral, a message. `id`, `kind`, `sent` (days), `done` (days, blank
if it never came back), `harm_if_lost` (0 to 1, set by clinicians). Open items have the same columns without `done`, plus `owner`.
Some things are slow and some are lost. It learns how long each kind usually takes and how often it vanishes, then works out which open ones
are probably lost. Every item always has one named owner. If the owner is away or silent, it moves up.
"""
import numpy as np
from scipy.stats import norm
from ..core import Report, Scaffold, bootstrap, pc, say


class Tool(Scaffold):
    name, asks = "chase", "Who follows this up, and has it been lost?"
    bars = ("Chance it is lost", "percent", "high")
    extra = {"lost_after": 60, "chase_when": .4, "ladder": [["the person who sent it", 1], ["the clinic's named lead", 2], ["the head of service", 0]], "thing": "result"}

    def demo(self, n=6000, seed=0):
        r = np.random.default_rng(seed); K = {"blood test": (1.5, .5, .02), "biopsy": (7, .4, .04), "referral": (21, .5, .12)}; R = []
        for i in range(n): k = str(r.choice(list(K))); m, s, gone = K[k]; t = round(float(r.uniform(0, 300)), 1); R.append({"id": f"r{i}", "when": t, "kind": k, "sent": t, "done": None if r.random() < gone else round(float(t + m * np.exp(r.normal(0, s))), 1), "harm_if_lost": round(float({"blood test": .3, "biopsy": .8, "referral": .5}[k] + r.uniform(-.2, .2)), 2), "owner": f"Dr {'ABC'[i % 3]}"})
        return R

    def fit(self, rows, tune=None):
        """For each kind: how long it takes when it does come back, and the share that never does."""
        by = {}; [by.setdefault(str(r["kind"]), []).append(r) for r in rows]; ever = lambda v: [max(float(r["done"]) - float(r["sent"]), .05) for r in v if r.get("done") is not None]; L = np.log(ever(rows)); g0 = 1 - len(L) / len(rows); self.k_ = {k: (float((np.sum(np.log(ever(v))) + 3 * L.mean()) / (len(ever(v)) + 3)), float(np.std(np.log(ever(v)))) if len(ever(v)) > 5 else float(L.std()), (len(v) - len(ever(v)) + 10 * g0) / (len(v) + 10)) for k, v in by.items()}; self.any_ = (float(L.mean()), float(L.std()), g0); return self

    def lost(self, kind, days):
        """Chance it is lost, given it is still open after this many days."""
        m, s, gone = self.k_.get(str(kind), self.any_); slow = (1 - gone) * norm.sf((np.log(max(days, .05)) - m) / max(s, .05)); return float(gone / (gone + slow))

    def chase_on(self, kind):
        """The first day it is worth chasing this kind."""
        return next((float(d) for d in np.arange(.5, self.c["lost_after"], .5) if self.lost(kind, d) >= self.c["chase_when"]), float(self.c["lost_after"]))

    def test(self, rows):
        day = {k: self.chase_on(k) for k in {str(r["kind"]) for r in rows}}; gone = [r for r in rows if r.get("done") is None]; back = [(r, float(r["done"]) - float(r["sent"])) for r in rows if r.get("done") is not None]; need = lambda f: np.mean([t > f(r) for r, t in back]); mine = need(lambda r: day[str(r["kind"])]); fixed = next((d for d in np.arange(.5, 200, .5) if need(lambda r: d) <= mine), 200.); w = np.array([float(r["harm_if_lost"]) for r in gone]); a = np.array([day[str(r["kind"])] for r in gone]); g = bootstrap((fixed - a) * w / w.mean()) if len(gone) else (0, 0, 0)
        R = Report(self.name, len(rows)); R.score("Days until a lost one is chased", "Worst harms count most", np.average(a, weights=w), fixed, f"one rule for all: chase after {fixed:g} days", "lower"); R.score("Chased for nothing", "Share of those that were only slow", mine, None, better="lower"); R.gate("At least 30 lost ones to test on?", len(gone) >= 30, f"{len(gone)}"); R.gate("Finds lost ones sooner than one rule for all?", g[1] > 0, f"{g[0]:.1f} days sooner, for the same number of needless calls (95% range {g[1]:.1f} to {g[2]:.1f})"); R.gate("Few needless calls?", mine <= .1, f"{100 * mine:.0f} in 100"); R.gate("Does everything have an owner?", all(r.get("owner") for r in rows), f"{sum(not r.get('owner') for r in rows)} have none"); R.notes.append("First day to chase: " + ", ".join(f"{k} {d:g}" for k, d in sorted(day.items(), key=lambda x: x[1])) + "."); return R

    def decide(self, case):
        """case: {"today": 120, "open": [rows], "away": ["Dr B"]}."""
        O = case.get("open") or []
        if case.get("today") is None: return self.answer("need_facts", "What day is it?", unknown=["Today's date."])
        if not O: return self.answer("clear", "Nothing is waiting.")
        now, away = float(case["today"]), set(case.get("away") or []); L = []
        for r in O: d = now - float(r["sent"]); p = self.lost(r["kind"], d); late = d - self.chase_on(r["kind"]); up = 0 if late < self.c["ladder"][0][1] else 1 if late < sum(x[1] for x in self.c["ladder"][:2]) else 2; who = r.get("owner") if r.get("owner") and r["owner"] not in away and up == 0 else self.c["ladder"][max(1, up)][0]; L.append({"id": r["id"], "kind": r["kind"], "days": round(d, 1), "chance_lost": round(p, 3), "chase": late >= 0, "owner": who, "why_moved": "nobody owns it" if not r.get("owner") else "the owner is away" if r["owner"] in away else "it has waited too long" if up else "", "rank": p * float(r.get("harm_if_lost") or .5)})
        L.sort(key=lambda x: -x["rank"]); C = [x for x in L if x["chase"]]; n = {"list": L[:20], "options": {f"{x['id']} ({x['kind']})": x["chance_lost"] for x in L[:6]}}
        if not C: return self.answer("on_time", f"All {len(L)} are still on time.", [say("next", f"The one to watch is {L[0]['id']}, a {L[0]['kind']}, open for {L[0]['days']:g} days.", [str(L[0]["id"]).lower()])], next_steps=["Look again tomorrow."], **n)
        top = C[0]; why = [say("lost", f"{x['id']}, a {x['kind']}, has been open for {x['days']:g} days. The chance it is lost is {pc(x['chance_lost'])}. It belongs to {x['owner']}" + (f", because {x['why_moved']}." if x["why_moved"] else "."), [str(x["id"]).lower()]) for x in C[:3]]
        return self.answer("chase", f"Chase {len(C)} of {len(L)}. Start with {top['id']}.", why, f"the {self.c['thing']} arriving.", next_steps=[f"{top['owner'][0].upper() + top['owner'][1:]}: find out where {top['id']} is today.", "Close it only when someone has read it and acted."], **n)

    def example(self, rows, k):
        t = float(np.quantile([r["sent"] for r in rows], [.5, .75, .95][k])); O = [{a: b for a, b in r.items() if a != "done"} for r in rows if r["sent"] <= t and (r["done"] is None or r["done"] > t)][-25:]; return {"today": round(t, 1), "open": O, "away": ["Dr B"] if k == 1 else []}

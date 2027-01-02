"""Check. Is it safe to go ahead, and do they qualify?

No machine learning. Rules a clinician can read, one per line in config.json:
    {"name": "Blood thinner", "if": "hours since last dose < 48", "then": "stop", "because": "Bleeding risk", "source": "where it came from"}
`then` is stop, ask or go. Before any patient, the rules themselves are checked: does any pair contradict, can each one ever fire, and is there
a person they say nothing about? A blank fact is never read as "no". Table, to test on: the facts, and `unsafe` (1 a reviewer would have stopped it).
"""
import itertools, operator, re
import numpy as np
from ..core import Report, Scaffold, bootstrap, say

OPS = {"<=": operator.le, ">=": operator.ge, "!=": operator.ne, "<": operator.lt, ">": operator.gt, "=": operator.eq}
RANK = {"go": 0, "ask": 1, "stop": 2}


def parse(text, facts):
    """'age >= 65 and platelets < 50' as a list of (fact, sign, number). Plain reading: nothing in the file is ever run as code."""
    out = []
    for part in re.split(r"\s+and\s+(?=.+?[<>=!])", text.strip()):
        m = re.fullmatch(r"(.+?)\s*(<=|>=|!=|<|>|=)\s*(-?\d+(?:\.\d+)?|yes|no)", part.strip())
        if not m: raise ValueError(f"Can't read this rule: {part!r}. Write it as: fact < number.")
        f = m[1].strip()
        if f not in facts: raise ValueError(f"The rule uses '{f}', which isn't in the list of facts.")
        out.append((f, m[2], {"yes": 1., "no": 0.}.get(m[3]) if m[3] in ("yes", "no") else float(m[3])))
    return out


class Tool(Scaffold):
    name, asks = "check", "Is it safe, and do they qualify?"
    bars = ("", "none", "none")
    extra = {"go": "Clear to go ahead", "stop": "Stop", "ask": "Ask first", "rules": None}

    def __init__(self, c):
        if not c.get("rules"): f = [x["name"] for x in c["facts"]]; c["rules"] = [{"name": "First rule (made up)", "if": f"{f[0]} > 8", "then": "stop", "because": "Made up", "source": None}, {"name": "Second rule (made up)", "if": f"{f[1]} > 6 and {f[0]} > 5", "then": "stop", "because": "Made up", "source": None}, {"name": "Third rule (made up)", "if": f"{f[1]} > 8", "then": "ask", "because": "Made up", "source": None}]
        super().__init__(c); self.R = [{**r, "test": parse(r["if"], self.facts)} for r in c["rules"]]

    def demo(self, n=1200, seed=0):
        """Made-up people, labelled by the rules themselves, with a few slips as a real reviewer would make."""
        r = np.random.default_rng(seed); R = self.dress([{"id": f"p{i}", "when": i, **{f: round(float(v), 1) for f, v in zip(self.facts, x)}} for i, x in enumerate(self.people(n, r, 2.6))])
        for q in R: v = self.run(q)[0] == "stop"; q["unsafe"] = int(v if r.random() > .005 else not v)
        return R

    def made_up(self, **k): return self.demo(**k)

    def fit(self, rows=None, tune=None): self.audit_ = self.audit(); return self

    def run(self, case):
        """(verdict, rules that fired, facts that could still matter). A blank stops a clear answer only if it could change it."""
        fired, open_ = [], []
        for r in self.R:
            s = [None if case.get(f) is None else OPS[o](float(case[f]), v) for f, o, v in r["test"]]
            if all(x is True for x in s): fired.append(r)
            elif not any(x is False for x in s): open_.append((r, [f for (f, _, _), x in zip(r["test"], s) if x is None]))
        v = max((r["then"] for r in fired), key=RANK.get, default="go"); need = sorted({f for r, fs in open_ if RANK[r["then"]] > RANK[v] for f in fs}, key=self.facts.index); return v, [r for r in fired if r["then"] == v], need

    def corners(self):
        """One made-up person for every distinct side of every limit, so the whole space is covered and not just sampled."""
        cut = {f: sorted({v for r in self.R for g, _, v in r["test"] if g == f}) for f in self.facts}; side = {f: ([c[0] - 1] + [x for a, b in zip(c, c[1:] + [c[-1] + 2]) for x in (a, (a + b) / 2)]) for f, c in cut.items() if c}; keys = list(side); n = int(np.prod([len(v) for v in side.values()])) if side else 0
        if n > 200000: rng = np.random.default_rng(0); return [dict(zip(keys, [rng.choice(side[k]) for k in keys])) for _ in range(50000)], False
        return [dict(zip(keys, v)) for v in itertools.product(*side.values())], True

    def audit(self):
        C, whole = self.corners(); never, clash = [], []; F = np.array([[all(OPS[o](c[f], v) for f, o, v in r["test"]) for r in self.R] for c in C]) if C else np.zeros((0, len(self.R)), bool)
        for j, r in enumerate(self.R):
            if not F[:, j].any(): never.append(r["name"])
        for a, b in itertools.combinations(range(len(self.R)), 2):
            if {self.R[a]["then"], self.R[b]["then"]} == {"go", "stop"} and (F[:, a] & F[:, b]).any(): clash.append((self.R[a]["name"], self.R[b]["name"]))
        return {"people_tried": len(C), "every_case": whole, "never_fires": never, "contradict": clash, "no_source": [r["name"] for r in self.R if not r.get("source")]}

    def test(self, rows):
        y = np.array([int(r["unsafe"]) for r in rows]); v = np.array([RANK[self.run(r)[0]] for r in rows]); caught = v[y == 1] > 0; a = self.audit_; R = Report(self.name, len(rows)); R.score("Caught", "Share of unsafe cases it stopped or asked about", caught.mean()); R.score("Bothered", "Share of safe cases it stopped or asked about", (v[y == 0] > 0).mean(), None, better="lower"); lo = bootstrap(caught.astype(float))[1]
        R.gate("Do any two rules contradict each other?", not a["contradict"], "; ".join(f"{x} and {z}" for x, z in a["contradict"]) or f"None do, across {a['people_tried']:,} made-up people" + (" covering every case" if a["every_case"] else "")); R.gate("Can every rule fire?", not a["never_fires"], ", ".join(a["never_fires"]) + " never can" if a["never_fires"] else "Each one can"); R.gate("Does every rule say where it came from?", not a["no_source"], f"{len(a['no_source'])} of {len(self.R)} don't" if a["no_source"] else "All do"); R.gate("At least 30 unsafe cases to test on?", y.sum() >= 30, f"{int(y.sum())}"); R.gate("Catches at least 95 in 100 unsafe cases?", caught.mean() >= .95, f"{100 * caught.mean():.0f} in 100 (at least {100 * lo:.0f} with 95% confidence)"); return R

    def decide(self, case):
        v, fired, need = self.run(case); why = [say("rule", f"{r['name']}: {r['because']}." + (f" Source: {r['source']}." if r.get("source") else ""), [r["name"].lower()]) for r in fired]; n = {"fired": [r["name"] for r in fired], "missing": need}
        if v != "stop" and need: return self.answer("need_facts", "Can't say yet.", why, "", [f"What is the {f}?" for f in need], ["Only these could change the answer. Nothing else is missing."], **n)
        flip = "if any of these weren't true: " + "; ".join(r["if"] for r in fired) + "." if fired else ""; step = {"stop": ["Don't go ahead until this is settled.", "If you disagree, ask a senior and write down why."], "ask": ["Check with the person named in your policy."], "go": ["Go ahead. Check again if anything changes."]}[v]
        return self.answer(v, self.c[v] + ".", why or [say("rule", f"None of the {len(self.R)} rules applies.", ["rules"])], flip, next_steps=step, **n)

    def example(self, rows, k): r = rows[[1, 7, 3][k]]; c = {f: r[f] for f in self.facts}; (k == 2) and c.pop(self.facts[0]); return c

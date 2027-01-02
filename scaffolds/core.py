"""What the scaffolds share: reading a table, splitting it fairly, and the shape of a report.

Every scaffold has the same five moves, so learning one teaches you all of them:

    s = load("choose")(config)        config.json says which columns hold what
    rows = s.demo(600)                made-up people, to see it run
    s.fit(train)                      learn from a table of your own
    s.test(held_back)                 score it on people it has never seen, against a simple rival
    s.decide(case)                    one answer, with its reasons and what would change it
"""
import csv, hashlib, pathlib
from dataclasses import dataclass, field
import numpy as np
from cdss.decisions import Answer, pc
from cdss.facts import check_facts
from cdss.translate import _s
from .rules import Never

low = lambda s: s if len(s) > 1 and s[1].isupper() else s[0].lower() + s[1:]   # an option's name inside a sentence
say = _s                                             # one checked sentence: (kind, words, words that must survive rewriting)


def read_table(path):
    """A CSV as a list of dicts. Numbers become numbers. Blanks become None."""
    def value(v):
        v = (v or "").strip()
        if v == "": return None
        try: return float(v)
        except ValueError: return v
    with open(path, encoding="utf-8-sig", newline="") as f: return [{k: value(v) for k, v in r.items()} for r in csv.DictReader(f)]


def write_table(rows, path):
    short = lambda v: "" if v is None else f"{v:.4g}" if isinstance(v, (float, np.floating)) else v
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(rows[0]); w.writerows([short(v) for v in r.values()] for r in rows)


def tidy(v, step): return round(round(float(v) / step) * step, 3)   # to the steps this fact is measured in, so nobody has 3.7 missed doses


def columns(rows, names):
    """The named columns as numbers. Blank is nan."""
    return np.array([[np.nan if r.get(n) is None else float(r[n]) for n in names] for r in rows], float)


def split(rows, who="id", when="when", parts=(.6, .2, .2)):
    """Learn, tune and test sets. One person never sits in two of them.

    With a `when` column the newest people are kept for the test, because that is how a tool is really used. Without one the split is by a
    fixed scramble of the id, so it comes out the same every time.
    """
    first = {}
    for i, r in enumerate(rows):
        k = r.get(who, i); t = r.get(when)
        first[k] = min(first.get(k, np.inf), float(t)) if isinstance(t, (int, float)) else first.get(k, np.inf)
    order = sorted(first, key=lambda k: (first[k], hashlib.md5(str(k).encode()).hexdigest())); n = len(order); a = round(n * parts[0]); b = a + round(n * parts[1])
    at = {k: 0 if i < a else 1 if i < b else 2 for i, k in enumerate(order)}; out = ([], [], [])
    for i, r in enumerate(rows): out[at[r.get(who, i)]].append(r)
    return out


def reads(v, show=""):
    """A score as people say it. 0.12 with "in 100" is "12 in 100"."""
    if v is None or v != v: return "not known"
    if show == "in 100": return f"{100 * v:.0f}"
    return f"{v:,.0f}" if abs(v) >= 10 else f"{v:.1f}"


@dataclass
class Gate:
    """One test the tool must pass before it meets a patient."""
    asks: str
    passed: bool
    found: str                                       # what was measured, in words


@dataclass
class Report:
    scaffold: str
    people: int
    scores: list = field(default_factory=list)       # {"name", "plain", "tool", "rival", "rival_name", "better": "higher" or "lower"}
    gates: list = field(default_factory=list)
    notes: list = field(default_factory=list)

    def score(self, name, plain, tool, rival=None, rival_name="", better="higher", show="", means=""):
        """`means` says the number in words a clinician reads, with {tool} where the number goes. `show` says how to write it: "in 100" for a share, or a unit."""
        f = lambda v: None if v is None else round(float(v), 4); self.scores.append({"name": name, "plain": plain, "tool": f(tool), "rival": f(rival), "rival_name": rival_name, "better": better, "show": show, "means": means.replace("{tool}", reads(tool, show)) if tool is not None else means})
    def gate(self, asks, passed, found): self.gates.append(Gate(asks, bool(passed), found))

    @property
    def passed(self): return bool(self.gates) and all(g.passed for g in self.gates)

    def to_dict(self): return {"scaffold": self.scaffold, "people": self.people, "passed": self.passed, "scores": self.scores, "gates": [vars(g) for g in self.gates], "notes": self.notes}


class Scaffold:
    """Base class. A scaffold adds demo, fit, test and decide."""
    name = asks = ""
    keep_together = "id"                             # rows sharing this never sit in two sets
    extra = {}                                       # settings this kind needs, added to a new config
    bars = ("", "none", "none")                      # how the screen draws numbers["options"]: title, percent or number, which end is better

    def __init__(self, config):
        self.c = config; self.facts = [f["name"] for f in config["facts"]]; self.options = [o["name"] if isinstance(o, dict) else o for o in config.get("options", [])]; self.X_ = None
        self.units = {f["name"]: f.get("unit", "") for f in config["facts"]}; self.never = Never(config.get("never_if"), self.facts + self.also(), self.choices(), {**self.units, **self.also_units()})

    def choices(self): return self.options           # what a safety rule may rule out
    def also(self): return []                        # anything beyond the facts that a safety rule may use
    def also_units(self): return {}

    def X(self, rows): return columns(rows, self.facts)

    def fill(self, X):
        """Blanks become the middle value seen in training, so one gap doesn't throw a person away. decide() still asks for it."""
        return np.where(np.isnan(X), self.mid_, X)

    def learn_facts(self, rows): X = self.X(rows); self.mid_ = np.nanmedian(X, 0); self.X_ = self.fill(X); return self.X_

    def check(self, case, need=None):
        """(numbers, Answer that stops everything or None, notes about an unusual person)."""
        x = [case.get(f) for f in self.facts]; spec = [f for f in self.c["facts"]]; bad = check_facts(spec, x, self.X_); stop = [b["text"] for b in bad if b["kind"] in ("unit", "impossible")]; blank = [b["text"] for b in bad if b["kind"] == "missing"]; odd = [b["text"] for b in bad if b["kind"] == "unlike"]
        q = self.c["decision"]["question"]
        if stop: return None, Answer(q, "check_facts", "Check these facts first. Nothing was worked out.", unknown=stop + blank, next_steps=["If this person looks unwell, don't wait for this.", "Correct the facts, then ask again."]), odd
        if blank: return None, Answer(q, "need_facts", "Not enough is known yet.", unknown=blank, next_steps=["If this person looks unwell, don't wait for this.", "Fill in the missing facts, then ask again."]), odd
        return np.array(x, float), None, odd

    def answer(self, code, headline, why=(), changes_it="", unknown=(), next_steps=(), **numbers): return Answer(self.c["decision"]["question"], code, headline, list(why), changes_it, list(unknown), list(next_steps), numbers)

    def ruled(self, case):
        """What the safety rules say about this person: (choices ruled out, reasons, an answer that stops everything or None, the rules)."""
        H = self.never.hits(case); why = [say("rule", self.never.reason(r, case), ["safety rule"]) for r in H]; all_ = [r for r in H if "anything" in r["out"]]
        halt = self.answer("held", (all_[0].get("instead") or "Stop. This tool must not be used for this person").rstrip(".") + ".", [w for r, w in zip(H, why) if r in all_], "", next_steps=[*(r["do"] for r in all_ if r.get("do")), "Ask someone senior now."][:2], rule=True) if all_ else None
        return {o for r in H for o in r["out"]}, why, halt, H

    def near(self, f, v): return tidy(v, f.get("step") or .1)

    def has_it_drifted(self, rows):
        """Compare new people with those it learned from, fact by fact. Above 0.2 means look again (population stability index). `python -m cdss drift` calls it."""
        X = self.fill(self.X(rows)); out = {}; share = lambda v, e: np.bincount(np.searchsorted(e, v), minlength=len(e) + 1) / len(v) + 1e-3
        for j, f in enumerate(self.facts): e = np.unique(np.quantile(self.X_[:, j], np.linspace(0, 1, 11)[1:-1])); a, b = share(self.X_[:, j], e), share(X[:, j], e); out[f] = float(((b - a) * np.log(b / a)).sum())
        return out

    def first_steps(self, *more): return [*(self.c.get("check_first") or ["Check there is no reason it is unsafe here."]), *more]

    def rule_notes(self, R):
        """Say how the safety rules stand, in the report."""
        if "never_if" not in self.extra: return
        n = self.never.no_source(); R.notes.append("No safety rules are written yet. Write them with a clinician, in config.json under never_if. They outrank the model." if not self.never else f"{len(self.never.rules)} safety rule{'s outrank' if len(self.never.rules) != 1 else ' outranks'} the model." + (f" Still without a source: {len(n)}." if n else ""))

    def guard(self, answer, odd):
        """Someone unlike the people it learned from gets a warning. No option, reason or number is shown, so nothing looks like advice."""
        if odd: answer.unknown = list(odd) + answer.unknown; answer.headline = "Not sure. This person is unlike the people it learned from."; answer.answer = "outside_experience"; answer.next_steps = ["Don't rely on this. Ask someone senior."]; answer.why, answer.changes_it, answer.numbers = [], "", {}
        return answer

    def people(self, n, rng, spread=2.2):
        """Made-up people: each fact on a made-up scale from 0 to 10."""
        return np.clip(rng.normal(5, spread, (n, len(self.facts))), 0, 10)

    def world(self, key, default=None): return (self.c.get("made_up") or {}).get(key, default)
    def pushes(self, default):
        """How hard each fact pushes in the made-up world. `made_up` in config.json sets it, so the example people behave as a clinician expects."""
        p = self.world("pushes"); return np.asarray(default, float) if p is None else np.array([float(p.get(f, 0)) for f in self.facts])

    def dress(self, rows):
        """Put the 0 to 10 scale onto each fact's own range, where config.json gives one under `usual`. `bend` above 1 makes high values rare. Only for made-up people."""
        for f in self.c["facts"]:
            yes = f.get("unit") == "yes/no"
            if not f.get("usual") and not yes: continue
            lo, hi = f.get("usual") or (0, 1); step = f.get("step") or (1 if hi - lo >= 20 else .1 if hi - lo > 2 else .01)
            for r in rows:
                if r.get(f["name"]) is not None: v = 10 * (r[f["name"]] / 10) ** f.get("bend", 1); r[f["name"]] = float(v > 10 * (1 - f.get("often", .5))) if yes else tidy(lo + v / 10 * (hi - lo), step)
        return rows

    def made_up(self, **k): return self.dress(self.demo(**k))

    def example(self, rows, k):
        """A few cases for the screen and the tests."""
        return {f: rows[[5, 40, 77][k] % len(rows)][f] for f in self.facts}

    def levers(self, case): return {}                # anything beyond the facts that the screen lets you drag

    def shown(self, rows, k):
        """The case on the screen: one that someone wrote under `record` in config.json, or else one of the made-up people."""
        r = (self.c.get("record") or [{}] * 3)[k]; case = self.example(rows, k) if not r.get("case") else {**({f: None for f in self.facts} if self.facts else {}), **r["case"]}
        if r.get("trend"): n = len(next(iter(r["trend"].values()))); case = {"rows": [{"id": "shown", "when": t, **{f: v[t] for f, v in r["trend"].items()}} for t in range(n)]}
        return case


def bootstrap(values, groups=None, draws=400, seed=0, stat=np.mean):
    """Best guess and 95% range. Whole people are redrawn, not rows, so many rows from one person don't look like many people."""
    v = np.asarray(values, float); rng = np.random.default_rng(seed); g = np.arange(len(v)) if groups is None else np.unique(np.asarray(groups, str), return_inverse=True)[1]; idx = [np.where(g == k)[0] for k in range(g.max() + 1)] if groups is not None else None
    if idx is None: D = [stat(v[rng.integers(0, len(v), len(v))]) for _ in range(draws)]
    else: D = [stat(v[np.concatenate([idx[k] for k in rng.integers(0, len(idx), len(idx))])]) for _ in range(draws)]
    return float(stat(v)), float(np.percentile(D, 2.5)), float(np.percentile(D, 97.5))


def auc(y, p):
    """Chance that someone with the outcome is ranked above someone without it. 0.5 is guessing, 1 is perfect."""
    from sklearn.metrics import roc_auc_score
    return float(roc_auc_score(y, p)) if len(set(np.asarray(y).tolist())) > 1 else float("nan")


def calibration(y, p, bins=10):
    """Average gap between what was promised and what happened, across ten groups from low to high risk."""
    o = np.argsort(p); return float(sum(len(b) / len(p) * abs(np.mean(np.asarray(y, float)[b]) - np.mean(np.asarray(p)[b])) for b in np.array_split(o, bins) if len(b)))


def net_benefit(y, p, line):
    """True finds minus false alarms, weighed by how much you mind each one at this line (Vickers and Elkin 2006)."""
    y, act = np.asarray(y, float), np.asarray(p) >= line; return float(np.mean(act * y) - np.mean(act * (1 - y)) * line / (1 - line))

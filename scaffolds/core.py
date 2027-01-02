"""What the scaffolds share: reading a table, splitting it fairly, and the shape of a report.

Every scaffold has the same five moves, so learning one teaches you all of them:

    s = load("choose")(config)        config.json says which columns hold what
    rows = s.demo(600)                invented people, to see it run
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


@dataclass
class Gate:
    """One thing that must be true before the tool meets a patient."""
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

    def score(self, name, plain, tool, rival=None, rival_name="", better="higher"):
        f = lambda v: None if v is None else round(float(v), 4); self.scores.append({"name": name, "plain": plain, "tool": f(tool), "rival": f(rival), "rival_name": rival_name, "better": better})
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

    def __init__(self, config): self.c = config; self.facts = [f["name"] for f in config["facts"]]; self.options = [o["name"] if isinstance(o, dict) else o for o in config.get("options", [])]; self.X_ = None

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

    def guard(self, answer, odd):
        """Someone unlike the people it learned from gets a warning. No option, reason or number is shown, so nothing looks like advice."""
        if odd: answer.unknown = list(odd) + answer.unknown; answer.headline = "Not sure. This person is unlike the people it learned from."; answer.answer = "outside_experience"; answer.next_steps = ["Don't rely on this. Ask someone senior."]; answer.why, answer.changes_it, answer.numbers = [], "", {}
        return answer

    def people(self, n, rng, spread=2.2):
        """Invented people: each fact on a made-up scale from 0 to 10."""
        return np.clip(rng.normal(5, spread, (n, len(self.facts))), 0, 10)


    def dress(self, rows):
        """Put the 0 to 10 scale onto each fact's own range, where config.json gives one under `usual`. Only for made-up people."""
        for f in self.c["facts"]:
            if not f.get("usual"): continue
            lo, hi = f["usual"]; yes = f.get("unit") == "yes/no"; d = 0 if hi - lo >= 20 else 1 if hi - lo > 2 else 2
            for r in rows:
                if r.get(f["name"]) is not None: v = lo + r[f["name"]] / 10 * (hi - lo); r[f["name"]] = float(r[f["name"]] > 5) if yes else round(v, d)
        return rows

    def made_up(self, **k): return self.dress(self.demo(**k))

    def example(self, rows, k):
        """A few cases for the screen and the tests."""
        return {f: rows[[5, 40, 77][k] % len(rows)][f] for f in self.facts}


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

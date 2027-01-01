"""Puts the three layers together for one person. `Kit(...).fit(cohort, trial)`, then `kit(facts, answers, minds)` gives a cdss Answer."""
import json, pathlib
import numpy as np
from cdss import Answer, Rule, WhichTreatment
from . import layer1_base as L1, layer2_xai as L2, layer3_words as L3
yes_no = (bool, np.bool_)
HERE = pathlib.Path(__file__).resolve().parent


class _Fixed:
    """Hands the engine a risk we have already worked out."""
    def __init__(self, p): self.p = p
    def by(self, x, when): return [self.p]


class Kit:
    def __init__(self, spec=None, copies=30):
        s = self.spec = spec or json.loads((HERE / "kit.json").read_text(encoding="utf-8")); self.names = [f["name"] for f in s["facts"]]; self.units = {f["name"]: f["unit"] for f in s["facts"]}; self.options = [o["name"] for o in s["options"]]; self.copies = copies
        self.main, self.when = s["outcome"], float(s["horizon"]); self.measured = [self.main] + s["harms_measured_in_trial"]; self.fixed = {o["name"]: o.get("harms", {}) for o in s["options"]}; self.harms = self.measured[1:] + sorted({h for d in self.fixed.values() for h in d}); self.proof_ = None
        self._check_settings()

    def _check_settings(self):
        """A slip in kit.json must stop the kit, not switch a safety rule off in silence."""
        s, bad = self.spec, []; fixed = {h for d in self.fixed.values() for h in d}
        bad += [f"minds: say how much people mind {h}" for h in [self.main] + self.harms if h not in s["minds"]] + [f"rules: there is no option called {o!r}" for o in s["rules"] if o not in self.options]
        bad += [f"rules: stops_when must be true or false for {r['fact']!r}" for v in s["rules"].values() for r in v if not isinstance(r.get("stops_when", True), bool)]
        bad += [f"options: {o} doesn't say anything about {h}. Write 0 only if it is known to be 0" for o in self.options for h in fixed if h not in self.fixed[o]]
        bad += [f"may_differ_by: {d['option']!r} or {d['fact']!r} isn't a name used above, or has no reason" for d in s["may_differ_by"] if d["option"] not in self.options[1:] or d["fact"] not in self.names or not d.get("why")]
        try: self._wishes(s["minds"])
        except ValueError as e: bad.append(str(e))
        if bad: raise ValueError("kit.json needs fixing:\n- " + "\n- ".join(bad))

    def _wishes(self, minds):
        for k, v in minds.items():
            if k not in [self.main] + self.harms: raise ValueError(f"minds: nothing here is called {k!r}")
            if isinstance(v, yes_no) or not isinstance(v, (int, float, np.integer, np.floating)) or not 0 <= v <= 100: raise ValueError(f"minds: {k} must be a number from 0 to 100, not {v!r}")
        return dict(minds)

    # --- learning ---
    def fit(self, cohort, trial=None, learner=None):
        s = self.spec; self.risks = L1.Risks(self.names, self.units, self.when, self.copies, learner).fit(cohort, self.measured); self.seen_ = np.asarray((trial or cohort)["X"], float); self.effects = {}; self.choice_ = L1.readable_or_black_box(self.names, self.units, cohort, self.main, self.when); paper = s.get("published_effects") or {}
        for o in self.measured:
            if trial is None or o in paper: self.effects[o] = L1.Effect.published(self.options, self.names, {k: tuple(v) for k, v in paper[o].items()})
            else: self.effects[o] = L1.Effect(self.options, self.names, [(d["option"], d["fact"]) for d in s["may_differ_by"]] if o == self.main else [], s["differs_if_p_below"] if o == self.main else 0.).fit(self.risks.lp(trial["X"], o), trial["X"], trial["arm"], trial["outcomes"][o], self.when)
        self.second_ = L2.second_opinion(self, trial) if trial is not None else None
        self.best_for_all_ = min(self.options, key=lambda o: float(self.burden(self.seen_, o).mean())); return self

    # --- sums ---
    def chances(self, X, option, average=False):
        """Best guess of each thing for each person, if they got `option`."""
        X = np.atleast_2d(np.asarray(X, float)); d = {o: self.effects[o].chance(self.risks.lp(X, o), X, option, average) for o in self.measured}; d.update({h: np.full(len(X), float(np.atleast_1d(v)[0])) for h, v in self.fixed[option].items()}); return d
    def burden(self, X, option, minds=None, average=False): m = minds or self.spec["minds"]; return sum(m[h] * p for h, p in self.chances(X, option, average).items())
    def choose(self, X, minds=None, average=False): return np.array([self.burden(X, o, minds, average) for o in self.options]).argmin(0)

    def worlds(self, x, draws=2000, seed=0):
        """Each chance for one person in many plausible worlds: option -> {thing: array}."""
        r = np.random.default_rng(seed); pick = r.integers(0, self.copies, draws); out = {o: {} for o in self.options}
        for h in self.measured:
            c = self.risks.lp_copies(x, h)[:, 0]; lps = c[pick] - c.mean() + self.risks.lp(np.atleast_2d(x), h)[0]; z = r.normal(size=(draws, len(self.effects[h].b_)))
            for o in self.options: out[o][h] = self.effects[h].worlds(lps, x, o, z)
        for o, d in self.fixed.items():
            for h, v in d.items(): m, lo, hi = v if isinstance(v, (list, tuple)) else (v, v, v); out[o][h] = np.clip(r.normal(m, (hi - lo) / 3.92, draws), 0, 1)
        return out

    # --- one person ---
    def __call__(self, x, answers=None, minds=None, llm=None):
        """x: the facts, in the order of kit.json. answers: to the safety questions, by name. minds: how bad each thing is to this person, if asked."""
        s, q = self.spec, "Which treatment?"; bad = L1.check_facts(s["facts"], x, self.seen_); kinds = {b["kind"] for b in bad}
        if kinds & {"unit", "impossible"}: return Answer(q, "check_facts", "Check these facts first. Nothing was worked out.", unknown=[b["text"] for b in bad], next_steps=["Correct the facts, then ask again."], numbers={"facts": bad})
        if "missing" in kinds: return Answer(q, "need_facts", "Not enough is known yet.", unknown=[b["text"] for b in bad], next_steps=["Fill in the missing facts, then ask again."], numbers={"facts": bad})
        if "unlike" in kinds: return Answer(q, "outside_experience", "This person is unlike the people it learned from.", unknown=[b["text"] for b in bad], next_steps=["Don't rely on this tool here. Ask a specialist."], numbers={"facts": bad})
        x = np.asarray(x, float); told = self._wishes(minds or {}); m = {**s["minds"], **told}
        if not any(m.values()): raise ValueError("minds: at least one thing must matter")
        answers = {k: v for k, v in (answers or {}).items() if isinstance(v, yes_no)}; W = self.worlds(x); base = self.options[0]; best = {o: {h: float(p[0]) for h, p in self.chances(x, o).items()} for o in self.options}; rng = lambda o, h: (best[o][h], *np.percentile(W[o][h], [2.5, 97.5]).tolist()); T = {o: {h: rng(o, h) for h in best[o]} for o in self.options}
        p0 = best[base][self.main]; rel = lambda o: tuple(v / p0 for v in T[o][self.main]); rules = {o: [Rule(**r) for r in v] for o, v in s["rules"].items()}; w = L1.Weigh(m, W, s["sure_enough"], s["smallest_gain"], max(m.values()) or 1)
        a = WhichTreatment(_Fixed(p0), self.main, self.when, {o: {"effect": rel(o), "harms": {h: v for h, v in T[o].items() if h != self.main}} for o in self.options}, w, rules)(x, answers)
        a.numbers.update(chances=T, asked=sorted(told), same_wishes=m == s["minds"], minds=m, answers=answers, differs=self.effects[self.main].differs(), p_differs=self.effects[self.main].p_, best_for_everyone=self.best_for_all_, proof=self.proof_)
        return L3.finish(self, a, x, W, llm)

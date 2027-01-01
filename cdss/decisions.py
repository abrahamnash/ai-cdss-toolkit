"""The five kinds of decision, each as a ready-made mix of ingredients. Start from the nearest one and change what you need.

    WhatIsWrong     names the likely answers, and the test that would best tell them apart
    WhichTreatment  what each option would do for this person, weighed by what they mind most
    HowMuchWhen     keep going, change now, or check again, and when
    AnotherTest     would the result change the plan? If not, skip it
    WhereHowFast    home, ward or intensive care, and who to see first

Each returns an Answer: what it says, why, what would change it, what is still unknown, and the next two or three steps.
Facts are checked first, safety rules always outrank the model, and "nobody knows" is never treated as "no". Everything here has only seen invented patients.
"""
from dataclasses import dataclass, field
import numpy as np
from .facts import problems
from .language import write_checked
from .translate import _s


@dataclass
class Answer:
    question: str
    answer: str                                      # a short code for software, such as "do_test"
    headline: str                                    # the same thing for people
    why: list = field(default_factory=list)          # checked sentences, each traceable to a number
    changes_it: str = ""                             # what would make the answer different
    unknown: list = field(default_factory=list)      # questions to settle first
    next_steps: list = field(default_factory=list)   # two or three steps ahead
    numbers: dict = field(default_factory=dict)      # for engineers

    def text(self):
        L = [self.headline] + ["- " + s["plain"] for s in self.why]
        if self.unknown: L.append("Still unknown: " + " ".join(self.unknown))
        if self.changes_it: L.append("What would change this: " + self.changes_it)
        return "\n".join(L + [f"{i}. {s}" for i, s in enumerate(self.next_steps, 1)])

    def note(self, llm=None):
        """The reasons in flowing words. A language model may write them, but only a version that passes the check is used."""
        return write_checked(self.why, llm)

    def to_dict(self):
        return {"question": self.question, "answer": self.answer, "headline": self.headline, "why": [s["plain"] for s in self.why], "changes_it": self.changes_it, "unknown": self.unknown, "next_steps": self.next_steps, "numbers": self.numbers}


@dataclass
class Rule:
    """A safety rule a clinician wrote. It outranks every model."""
    ask: str                     # the question, in plain words
    fact: str                    # the fact it needs
    stops_when: bool = True      # this answer stops the plan


def check_rules(rules, facts):
    """Returns (rules that stop the plan, questions nobody has answered yet). Only a real True or False is an answer: "yes", 1 or "" would be easy to misread, so they are asked again."""
    a = {r.fact: bool(facts[r.fact]) for r in rules if isinstance(facts.get(r.fact), (bool, np.bool_))}; return [r.ask for r in rules if r.fact in a and a[r.fact] == r.stops_when], [r.ask for r in rules if r.fact not in a]


def _said(rules, asks):
    """What each rule's answer was, for the reasons."""
    return [f"The answer to '{a.rstrip('?')}' was {'yes' if next((r.stops_when for r in rules if r.ask == a), True) else 'no'}." for a in asks]


def _bad_facts(question, wrong, blank, unwell=False):
    """Stop before any sum if a fact is impossible or blank. None if they are fine."""
    hurry = ["If this person looks unwell, don't wait for this. Get help now."] if unwell else []
    if wrong: return Answer(question, "check_facts", "Check these facts first. Nothing was worked out.", unknown=wrong + blank, next_steps=hurry + ["Correct the facts, then ask again."])
    if blank: return Answer(question, "need_facts", "Not enough is known yet.", unknown=blank, next_steps=hurry + ["Fill in the missing facts, then ask again."])


def guarded(rules, facts, question, answer):
    """Safety rules first, then the model. `answer` is a function, so the model isn't even asked until every rule is settled."""
    stop, ask = check_rules(rules, facts or {})
    if stop: return Answer(question, "stopped_by_rule", "A safety rule stops this.", [_s("rule", f"A safety rule applies. {t}", ["rule"]) for t in _said(rules, stop)], "a different answer to that question.", next_steps=["Follow the rule.", "Ask a specialist if you disagree with it."])
    if ask: return Answer(question, "need_facts", "Settle these first.", [], "", ask, ["Answer the open questions, then ask again."])
    return answer()


_n = lambda n, w: f"{n:g} {w}{'' if n == 1 else 's'}"
pc = lambda p: f"{100 * p:.0f}%" if .01 <= p <= .99 else ("under 1%" if p < .01 else "over 99%")


@dataclass
class WhatIsWrong:
    """Ingredients: RiskNow, with ReadTheRecord and SeeAndMeasure filling in its facts.

    One blank fact doesn't stop it: it says what is still possible whatever the blank turns out to be. It can also say "none of these".
    A model that picks one answer can't see two illnesses at once. Give `separate` one yes/no model for each, and it can.
    """
    risk: object                                     # a RiskNow with one class per possible answer
    tests: dict = field(default_factory=dict)        # test -> {answer: chance it is positive}
    record: object = None                            # a ReadTheRecord whose fact names match columns of the model
    pictures: dict = field(default_factory=dict)     # column name -> SeeAndMeasure
    mistakes: dict = field(default_factory=dict)     # plan -> {answer: how bad this plan is if that is the truth}. Left out, every mistake counts the same
    separate: dict = field(default_factory=dict)     # answer -> a RiskNow trained on "has it" (1) or not (0)

    def fill(self, x, note=None, images=None, llm=None):
        """Put what the note says and what the picture shows into the row of facts. Blank facts stay blank (nan)."""
        x = np.array([np.nan if v is None or v == "" else v for v in x], float); why = []
        if note and self.record:
            for k, v in self.record.read(note, llm).items():
                if v["value"] is not None and k in self.risk.names: x[self.risk.names.index(k)] = float(v["value"])
        for k, im in (images or {}).items(): m = self.pictures[k].measure(im); x[self.risk.names.index(k)] = m["area_mm2"]; why.append(m["statement"])
        return x, why

    def __call__(self, x, note=None, images=None, llm=None):
        q = "What is wrong?"; wrong, blank, _ = problems(self.risk, x)
        if wrong: return _bad_facts(q, wrong, blank)
        x, why = self.fill(x, note, images, llm); wrong, blank, _ = problems(self.risk, x)
        if wrong or 2 * len(blank) > len(x): a = _bad_facts(q, wrong, blank); a.why = why; return a
        if blank: return self._with_gaps(q, x, why, dict(zip([n for n, v in zip(self.risk.names, x) if np.isnan(v)], blank)))
        P = self.risk.chances(x); order = sorted(P, key=P.get, reverse=True); left = [c for c in order if c in self.risk.still_possible(x)]; odd = self.risk.unusual(x); fit = self.risk.fits(x); ex = self.risk.explainer(order[0])
        why += [_s("chance", f"The chance of {order[0]} is {pc(P[order[0]])}.", [str(order[0]).lower()])] + [s for s in ex.statements(x, 2) if s["kind"] == "attribution"]
        best = self.best_test(P); c = ex.counterfactual(x); flip = "" if not c else "if " + " and ".join(f"the {k['name']} were {k['to']:.1f} instead of {k['from']:.1f}" for k in c["changes"]) + ", the model would answer differently."
        num = {"chances": P, "still_possible": left, "best_test": best, "unusual": odd, "looks_like": fit}; has = {n: m.still_possible(x) for n, m in self.separate.items()}; both = [n for n, v in has.items() if v == [1]]
        if odd: return Answer(q, "outside_experience", "This person is unlike the people it learned from.", why, flip, next_steps=["Don't rely on this answer. Ask a specialist."], numbers=num)
        if len(both) > 1: return Answer(q, "more_than_one", f"More than one may be going on: {' and '.join(both)}.", [_s("chance", f"The chance of {n}, judged by itself, is {pc(self.separate[n].chance(x)[0])}.", [str(n).lower()]) for n in both], "", next_steps=["Confirm each one the usual way.", "Treating one may not be enough."], numbers={**num, "together": both})
        if not any(fit.values()): return Answer(q, "none_fit", "It doesn't look like any of these. It may be none of them.", [_s("fit", f"This mix of facts is rare among people with {' or '.join(map(str, P))}.", ["rare"])], "", next_steps=["Check the facts.", "Think of something that isn't on this list, and ask a specialist."], numbers=num)
        alone = [] if self.separate else ["This can't see two illnesses at once. If something doesn't fit, keep looking."]
        if len(left) == 1: return Answer(q, "one_answer", f"Most likely {left[0]}.", why, flip, next_steps=[f"Confirm {left[0]} the usual way.", "If the confirming test is negative, come back and reconsider the others."] + alone, numbers=num)
        return Answer(q, "between", "It could be " + " or ".join(map(str, left)) + ".", why, flip, next_steps=[self._next(best), "Run this again with the result."] + alone, numbers=num)

    def _next(self, best): return f"Do the {best[0]}. Its result could change what you do." if best else "No test listed here would change what you do. Gather another fact, or ask a specialist." if self.tests else "Gather another fact that tells these apart."

    def _with_gaps(self, q, x, why, asks):
        P, left, gap = self.risk.with_gaps(x); left = [c for c in sorted(P, key=P.get, reverse=True) if c in left]; ask = [asks[self.risk.names[i]] for i in gap]; top = left[0] if left else max(P, key=P.get)
        num = {"chances": P, "still_possible": left, "blank": [self.risk.names[i] for i in gap]}; why = why + [_s("chance", f"Going only by what is known, the chance of {top} is {pc(P[top])}.", [str(top).lower()])]
        if any(n in self.risk.unusual(np.nan_to_num(x, nan=1e99)) for n, v in zip(self.risk.names, x) if not np.isnan(v)): return Answer(q, "outside_experience", "This person is unlike the people it learned from.", why, "", ask, ["Don't rely on this answer. Ask a specialist."], num)
        if len(left) == 1: return Answer(q, "one_answer", f"Most likely {top}, whatever the missing facts show.", why, "", ask, [f"Confirm {top} the usual way.", "Fill in the missing facts when you can, then ask again."], num)
        return Answer(q, "need_facts", "Not enough is known yet. So far it could be " + " or ".join(map(str, left)) + ".", why, "", ask, ["Fill in the missing facts, the first one first. It matters most here."], num)

    def best_test(self, P):
        """(test, good it is expected to do), or None if no result would change the plan.

        A test is worth doing for what it changes, not for the doubt it removes: this is how much less harm you'd expect from choosing the plan
        after the result, compared with choosing it now. Without `mistakes`, each answer is its own plan and every wrong plan is equally bad.
        """
        M = self.mistakes or {a: {b: float(a != b) for b in P} for a in P}; least = lambda w: min(sum(w[c] * M[m][c] for c in w) for m in M); now = least(P); out = {}
        for t, pos in self.tests.items(): out[t] = now - least({c: P[c] * pos[c] for c in P}) - least({c: P[c] * (1 - pos[c]) for c in P})
        b = max(out.items(), key=lambda t: t[1]) if out else None; return b if b and b[1] > 1e-9 else None


@dataclass
class WhichTreatment:
    """Ingredients: RiskLater, RiskNow for harms if you have one, and WeighItTogether.

    options: name -> {"effect": share of the bad outcome that remains, as (best guess, low, high), "harms": {harm: chance or range}}.
    The effect should come from randomized trials. If it really differs between people, pass effect_for(x, option) instead.
    """
    risk: object
    outcome: str
    horizon: float
    options: dict
    weigh: object
    rules: dict = field(default_factory=dict)        # option -> list of Rule
    effect_for: callable = None
    unit: str = ""                                   # such as "days", to say the horizon in words

    def __call__(self, x, facts=None):
        q = "Which treatment?"; wrong, blank, odd = problems(self.risk, x)
        if wrong or blank: return _bad_facts(q, wrong, blank)
        if odd: return Answer(q, "outside_experience", "This person is unlike the people it learned from.", unknown=odd, next_steps=["Don't rely on this tool here. Ask a specialist."])
        x = np.asarray(x, float); base = float(self.risk.by(x, self.horizon)[0]); T = {}; barred = {}; ask = []
        for o, d in self.options.items():
            stop, unk = check_rules(self.rules.get(o, []), facts or {})
            if stop: barred[o] = stop; continue
            ask += [u for u in unk if u not in ask]; e = self.effect_for(x, o) if self.effect_for else d["effect"]; e = e if isinstance(e, (tuple, list)) else (e, e, e)
            T[o] = {self.outcome: tuple(min(1., base * v) for v in e), **d.get("harms", {})}
        if not T: return Answer(q, "none_safe", "None of these options is safe here.", next_steps=["Ask a specialist."], numbers={"barred": barred})
        w = self.weigh.weigh(T); why = [_s("chance", f"With {o}, the chance of {self.outcome} {f'within {self.horizon:g} {self.unit}' if self.unit else f'by {self.horizon:g}'} is {pc(T[o][self.outcome][0])}.", [o.lower(), self.outcome.lower()]) for o in w["order"]]
        why += [_s("rule", f"The option {o} is ruled out. {t}", [o.lower(), "ruled out"]) for o, a in barred.items() for t in _said(self.rules[o], a)]; tip = None
        for h in self.weigh.minds:
            t = self.weigh.tipping_point(T, h)
            if t and (tip is None or abs(t["minds"] - t["instead_of"]) < abs(tip[1]["minds"] - tip[1]["instead_of"])): tip = (h, t)
        flip = "" if not tip else f"if this person minded {tip[0]} as {tip[1]['minds']} out of 100, instead of {tip[1]['instead_of']}, {tip[1]['then']} would come out ahead."
        num = {"risk_with_no_change": base, "options": T, "barred": barred, **w}
        if ask: return Answer(q, "need_facts", "Settle these before choosing.", why, flip, ask, ["Answer the open questions, then ask again."], num)
        if len(T) == 1: return Answer(q, "one_option", f"Only {w['best']} is left.", why, flip, next_steps=["Discuss it with the person."], numbers=num)
        if w["close"]: return Answer(q, "close_call", f"A close call between {w['order'][0]} and {w['order'][1]}.", why, flip, next_steps=["Let the person's own wishes decide.", "Ask again if anything here changes."], numbers=num)
        return Answer(q, "leans_to", f"This leans towards {w['best']}.", why, flip, next_steps=["Discuss it with the person.", "Agree now what would show it isn't working."], numbers=num)


@dataclass
class HowMuchWhen:
    """Ingredients: GettingWorse, HasItChanged. For anything you adjust and re-check over time.

    trend: a GettingWorse with a limit. change: a HasItChanged. every: usual time between checks, in the trend's own units.
    Tell it when the dose or anything else changed (`changed_at`), and it only looks at the readings since. One line through a change hides what
    happened after it. If nobody told it, it still notices when the last three readings have clearly turned towards the limit, and asks.
    It says when to act and when to look again. It never gives a dose.
    """
    trend: object
    change: object
    every: float
    per: str = "month"

    def __call__(self, times, values, changed_at=()):
        q = "How much, when, how long?"; g = self.trend; blank = [f"What was the reading at {self.per} {t:g}?" for t, v in zip(times, values) if v is None or v == "" or not np.isfinite(float(v))]; soon, usual = f"Check again in {_n(self.every / 2, self.per)}", f"Check again in {_n(self.every, self.per)}"
        if blank: return Answer(q, "need_facts", "A reading is missing.", unknown=blank, next_steps=["Fill it in, or leave that reading out, then ask again."])
        R = sorted(zip(map(float, times), map(float, values)), key=lambda r: r[0]); last = max([c for c in changed_at if not R or c <= R[-1][0]], default=None); since = [r for r in R if last is None or r[0] > last]; t, v = [r[0] for r in since], [r[1] for r in since]
        over = lambda a: a > g.limit if g.bad == "above" else a < g.limit; flip = f"the limit is {g.limit:g}. A reading on the other side of it would change this."; num = {"readings_used": len(v), "changed_at": last}
        if len(v) < 3 and last is None: return Answer(q, "need_facts", "Too few readings to see a trend.", unknown=[f"{3 - len(v)} more reading{'s' if len(v) < 2 else ''} needed."], next_steps=[usual + "."], numbers=num)
        if not v: return Answer(q, "too_soon", "No reading since the last change.", unknown=["What is the reading now?"], next_steps=[soon + " to see if it worked."], numbers=num)
        past, twice = over(v[-1]), len(v) > 1 and over(v[-1]) and over(v[-2]); num["past_limit"] = bool(past); why = [_s("reading", f"The latest {g.name} is {v[-1]:g}{' ' + g.unit if g.unit else ''}, and the limit is {g.limit:g}.", [g.name, "limit"])]
        if len(v) >= 3: why, num = self._trend(t, v, why, num)
        if twice: return Answer(q, "change_now", "Past the limit twice in a row. Time to change something.", why, flip, next_steps=["Change the plan.", soon + " to see if it worked."], numbers=num)
        if past: return Answer(q, "repeat", "Past the limit once. Repeat it before acting.", why, flip, next_steps=["Repeat the reading soon.", "If it is still past the limit, change the plan."], numbers=num)
        if len(v) < 3: return Answer(q, "too_soon", "In range now, but too soon after the change to see where it is heading.", why, flip, next_steps=[soon + "."], numbers=num)
        early = [soon + f", not {self.every:g}.", "Decide now what you will change if it crosses."]
        if self._turned(v): return Answer(q, "check_sooner", "In range now, but it has turned towards the limit.", why + [_s("turn", f"The last three readings went from {v[-3]:g} to {v[-1]:g}, towards the limit.", ["last three", "towards"])], flip, ["Did the dose or anything else change?"] if last is None else [], early, num)
        if num["chance_past_limit_next_check"] > .5 or num["crosses_at"] and num["crosses_at"] - t[-1] <= self.every: return Answer(q, "check_sooner", "In range now, but heading for the limit.", why, flip, next_steps=early, numbers=num)
        return Answer(q, "keep_going", "In range and likely to stay there. Keep going.", why, flip, next_steps=[usual + "."], numbers=num)

    def _trend(self, t, v, why, num):
        g = self.trend.fit(t, v); c = self.change.check(v[0], v[-1])
        return why + [c["statement"], g.statement(self.per)], {**num, "chance_past_limit_next_check": g.chance_past_limit(t[-1] + self.every), "crosses_at": g.crosses(4 * self.every), "change_percent": c["percent"], "change_needed_percent": c["needed"]}

    def _turned(self, v):
        """Each of the last two steps went towards the limit, and together they are more than chance alone would explain."""
        a, b, c = v[-3:]; up = self.trend.bad == "above"; return bool((a < b < c if up else a > b > c) and self.change.check(a, c)["real"])


@dataclass
class AnotherTest:
    """Ingredient: RiskNow. Is another test worth it? Only if the result could change the plan (Pauker and Kassirer 1980).

    benefit: good done by treating someone who has it. harm: harm done by treating someone who doesn't. test_harm: harm of the test itself.
    All three in the same units. Only their ratios matter.
    """
    test: str
    condition: str
    sensitivity: float           # share of people with it who test positive
    specificity: float           # share of people without it who test negative
    benefit: float
    harm: float
    test_harm: float = 0.

    def __post_init__(self):
        for n in ("sensitivity", "specificity"):
            v = getattr(self, n)
            if not (np.isfinite(v) and 0 <= v <= 1): raise ValueError(f"The {n} of the {self.test} must be a share from 0 to 1, not {v}.")
        if not all(np.isfinite(v) and v >= 0 for v in (self.benefit, self.harm, self.test_harm)) or self.benefit == 0: raise ValueError("Benefit, harm and test harm must be numbers of 0 or more, and benefit can't be 0.")

    def limits(self):
        """(below this chance, do nothing; above this chance, treat without testing; the point where treating is worth it)."""
        b, h, k, s, f = self.benefit, self.harm, self.test_harm, self.sensitivity, 1 - self.specificity; share = lambda a, c: a / c if c else 1.; return share(f * h + k, f * h + s * b), share((1 - f) * h - k, (1 - f) * h + (1 - s) * b), h / (h + b)

    def after(self, p):
        """Chance of having it after a positive, then after a negative."""
        s, f = self.sensitivity, 1 - self.specificity; share = lambda a, c: a / c if c else p; return share(p * s, p * s + (1 - p) * f), share(p * (1 - s), p * (1 - s) + (1 - p) * (1 - f))

    def for_person(self, risk, x, answer=1):
        """The same, from a person's facts. risk: a RiskNow. A blank or wrong fact stops it before a chance is worked out."""
        q = "Is another test worth it?"; wrong, blank, odd = problems(risk, x)
        if wrong or blank: return _bad_facts(q, wrong, blank)
        a = self(float(risk.chance(x, answer)[0]))
        if odd: a.unknown = odd + a.unknown; a.next_steps = ["This person is unlike those it learned from, so the chance is a guess. Ask a specialist."] + a.next_steps
        return a

    def __call__(self, p):
        q = "Is another test worth it?"; ask = f"What is the chance of {self.condition}, from 0 to 1?"
        if p is None or isinstance(p, str) and not p.strip() or isinstance(p, (float, np.floating)) and np.isnan(p): return Answer(q, "need_facts", "The chance isn't known yet, so nobody can say if the test is worth it.", unknown=[ask], next_steps=["Work out the chance first, then ask again."])
        if isinstance(p, (str, bool, np.bool_)) or not 0 <= p <= 1: return Answer(q, "check_facts", "Check the chance. Nothing was worked out.", unknown=[ask + f" You gave {p}." + (f" If you meant {p:g}%, enter {p / 100:g}." if not isinstance(p, (str, bool, np.bool_)) and 1 < p <= 100 else "")], next_steps=["Correct it, then ask again."])
        p = float(p); lo, hi, t = self.limits(); a, b = self.after(p); n = {"chance": p, "test_between": (lo, hi), "treat_above": t, "if_positive": a, "if_negative": b}
        why = [_s("chance", f"The chance of {self.condition} is {pc(p)} now. After a positive {self.test} it would be {pc(a)}, and after a negative one {pc(b)}.", [self.condition.lower(), self.test.lower()])]; flip = f"the test is worth doing when the chance is between {pc(lo)} and {pc(hi)}."
        if lo >= hi: return Answer(q, "never_worth_it", f"The {self.test} is never worth it here.", why, "a better or safer test.", next_steps=["Treat." if p >= t else "Don't treat, and watch."], numbers=n)
        if p <= lo: return Answer(q, "skip_dont_treat", f"Skip the {self.test}. Even a positive result wouldn't justify treating.", why, flip, next_steps=["Look for another explanation.", "Come back if something new appears."], numbers=n)
        if p >= hi: return Answer(q, "skip_treat", f"Skip the {self.test}. Even a negative result wouldn't rule this out.", why, flip, next_steps=["Act as if the condition is present."], numbers=n)
        return Answer(q, "do_test", f"Do the {self.test}. The result decides what happens next.", why, flip, next_steps=["Positive: treat.", "Negative: don't treat, and look for another explanation."], numbers=n)


@dataclass
class WhereHowFast:
    """Ingredients: RiskLater, GettingWorse, WeighItTogether in spirit: a place is chosen by the most risk it can safely hold.

    places: list of (name, highest safe chance), from least watched to most, such as [("home", .02), ("ward", .15), ("intensive care", 1.)].
    In order: check the facts, apply the safety rules, find the place for this much risk, go up one place if it is getting worse, then look for a bed.
    A full place is said out loud. It never moves anyone to a less watched place. Going up one place is our starting rule: settle it with clinicians.
    """
    risk: object
    outcome: str
    within: float
    places: list
    rules: list = field(default_factory=list)        # any of these stops the person going to the first place
    unit: str = "hours"

    def __post_init__(self):
        m = [p[1] for p in self.places]
        if not m or any(b <= a for a, b in zip(m, m[1:])) or m[-1] < 1: raise ValueError("places: go from the least watched to the most, each holding more risk than the one before, and the last holding any risk (1).")

    def __call__(self, x, facts=None, trend=None, beds=None):
        """beds: place -> how many are free. A place you leave out is taken to have room."""
        q = "Where, and how fast?"; wrong, blank, odd = problems(self.risk, x)
        if wrong or blank: return _bad_facts(q, wrong, blank, unwell=True)
        x = np.asarray(x, float); name = [p[0] for p in self.places]; top = len(name) - 1; stop, ask = check_rules(self.rules, facts or {}); p = float(self.risk.by(x, self.within)[0]); base = next(k for k, (_, m) in enumerate(self.places) if p <= m); worse = bool(trend and trend.real() and (trend.slope_ > 0) == (trend.bad == "above"))
        i = min(top, max(base + worse, 1 if stop or odd else 0)); why = [_s("rule", f"Not {name[0]} yet. {t}", [name[0].lower()]) for t in _said(self.rules, stop)] + [_s("unlike", t, ["it learned from"]) for t in odd]
        why += [_s("chance", f"The chance of {self.outcome} within {self.within:g} {self.unit} is {pc(p)}.", [self.outcome.lower()])] + [s for s in self.risk.explainer(self.within).statements(x, 2) if s["kind"] == "attribution"] + ([trend.statement(self.unit.rstrip("s"))] if worse else [])
        n = {"chance": p, "place_by_risk_alone": name[base], "getting_worse": worse, "stopped_by": stop, "order": (i, p)}; flip = f"{name[i]} is for a chance of up to {pc(self.places[i][1])}." if self.places[i][1] < 1 else ""
        if i == 0 and ask: return Answer(q, "need_facts", f"Could go {name[0]} once these are settled.", why, flip, ask, ["Answer the open questions, then ask again."], n)
        steps = ["Ask someone senior to look now. This tool is guessing about a person like this."] if odd else []; room = lambda k: (beds or {}).get(name[k], 1) > 0; n["bed_free"] = room(i); n["place_held"] = name[i] if room(i) else next((name[k] for k in range(i + 1, top + 1) if room(k)), None)
        if not room(i): steps.append(f"There is no free place in {name[i]}. " + (f"{n['place_held'].capitalize()} has room." if n["place_held"] else f"Nowhere safer has room either. Don't send this person {name[0]}. Ask for help now, and watch them as closely as {name[i]} would."))
        steps.append(f"Look again in {max(1, self.within / (6 if worse else 3)):g} {self.unit}."); steps.append("If the next look is better, step down." if i else "Say clearly what should bring them back."); return Answer(q, name[i].replace(" ", "_"), f"{name[i].capitalize()}.", why, flip, ask, steps, n)

    def queue(self, people, beds=None):
        """people: name -> (x, facts, trend). Who to see first, and who gets the free beds.

        Order: anyone whose facts are wrong or missing, because nobody can say how ill they are. Then by the place they need, the most watched first. Then by chance.
        """
        first = lambda t: t[1].numbers.get("order", (len(self.places), 0.)); left = dict(beds or {}); out = []
        for n, _ in sorted([(n, self(*v)) for n, v in people.items()], key=first, reverse=True):
            v = list(people[n]) + [None] * (3 - len(people[n])); a = self(*v, beds=left); out.append((n, a)); h = a.numbers.get("place_held")
            if h in left: left[h] -= 1
        return out

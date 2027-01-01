"""The five kinds of decision, each as a ready-made mix of ingredients. Start from the nearest one and change what you need.

    WhatIsWrong     names the likely answers, and the test that would best tell them apart
    WhichTreatment  what each option would do for this person, weighed by what they mind most
    HowMuchWhen     keep going, change now, or check again, and when
    AnotherTest     would the result change the plan? If not, skip it
    WhereHowFast    home, ward or intensive care, and who to see first

Each returns an Answer: what it says, why, what would change it, what is still unknown, and the next two or three steps.
Safety rules always outrank the model, and "nobody knows" is never treated as "no". Everything here has only seen invented patients.
"""
from dataclasses import dataclass, field
import numpy as np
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


def guarded(rules, facts, question, answer):
    """Safety rules first, then the model. `answer` is a function, so the model isn't even asked until every rule is settled."""
    stop, ask = check_rules(rules, facts or {})
    if stop: return Answer(question, "stopped_by_rule", "A safety rule stops this.", [_s("rule", f"The rule is met: {s}", ["rule"]) for s in stop], "a different answer to that question.", next_steps=["Follow the rule.", "Ask a specialist if you disagree with it."])
    if ask: return Answer(question, "need_facts", "Settle these first.", [], "", ask, ["Answer the open questions, then ask again."])
    return answer()


_n = lambda n, w: f"{n:g} {w}{'' if n == 1 else 's'}"
pc = lambda p: f"{100 * p:.0f}%" if .01 <= p <= .99 else ("under 1%" if p < .01 else "over 99%")


@dataclass
class WhatIsWrong:
    """Ingredients: RiskNow, with ReadTheRecord and SeeAndMeasure filling in its facts."""
    risk: object                                     # a RiskNow with one class per possible answer
    tests: dict = field(default_factory=dict)        # test -> {answer: chance it is positive}
    record: object = None                            # a ReadTheRecord whose fact names match columns of the model
    pictures: dict = field(default_factory=dict)     # column name -> SeeAndMeasure

    def fill(self, x, note=None, images=None, llm=None):
        """Put what the note says and what the picture shows into the row of facts. Blank facts stay blank (nan)."""
        x = np.array(x, float); why = []
        if note and self.record:
            for k, v in self.record.read(note, llm).items():
                if v["value"] is not None and k in self.risk.names: x[self.risk.names.index(k)] = float(v["value"])
        for k, im in (images or {}).items(): m = self.pictures[k].measure(im); x[self.risk.names.index(k)] = m["area_mm2"]; why.append(m["statement"])
        return x, why

    def __call__(self, x, note=None, images=None, llm=None):
        x, why = self.fill(x, note, images, llm); q = "What is wrong?"; blank = [n for n, v in zip(self.risk.names, x) if np.isnan(v)]
        if blank: return Answer(q, "need_facts", "Not enough is known yet.", why, unknown=[f"What is the {b}?" for b in blank], next_steps=["Fill in the missing facts, then ask again."])
        P = self.risk.chances(x); order = sorted(P, key=P.get, reverse=True); left = [c for c in order if c in self.risk.still_possible(x)]; odd = self.risk.unusual(x); ex = self.risk.explainer(order[0])
        why += [_s("chance", f"The chance of {order[0]} is {pc(P[order[0]])}.", [str(order[0]).lower()])] + [s for s in ex.statements(x, 2) if s["kind"] == "attribution"]
        best = self.best_test(P); c = ex.counterfactual(x); flip = "" if not c else "if " + " and ".join(f"the {k['name']} were {k['to']:.1f} instead of {k['from']:.1f}" for k in c["changes"]) + ", the model would answer differently."
        num = {"chances": P, "still_possible": left, "best_test": best, "unusual": odd}
        if odd: return Answer(q, "outside_experience", "This person is unlike the people it learned from.", why, flip, next_steps=["Don't rely on this answer. Ask a specialist."], numbers=num)
        if len(left) == 1: return Answer(q, "one_answer", f"Most likely {left[0]}.", why, flip, next_steps=[f"Confirm {left[0]} the usual way.", "If the confirming test is negative, come back and reconsider the others."], numbers=num)
        n = [f"Do the {best[0]}. It tells them apart best."] if best else ["Gather another fact that tells these apart."]
        return Answer(q, "between", "It could be " + " or ".join(map(str, left)) + ".", why, flip, next_steps=n + ["Run this again with the result."], numbers=num)

    def best_test(self, P):
        """The test expected to remove the most doubt (expected information gain, in bits)."""
        H = lambda p: -sum(v * np.log2(v) for v in p if v > 0); out = {}
        for t, pos in self.tests.items():
            a = {c: P[c] * pos[c] for c in P}; b = {c: P[c] * (1 - pos[c]) for c in P}; A, B = sum(a.values()), sum(b.values())
            out[t] = H(P.values()) - (A * H([v / A for v in a.values()]) if A else 0) - (B * H([v / B for v in b.values()]) if B else 0)
        return max(out.items(), key=lambda t: t[1]) if out else None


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
        q = "Which treatment?"; base = float(self.risk.by(x, self.horizon)[0]); T = {}; barred = {}; ask = []
        for o, d in self.options.items():
            stop, unk = check_rules(self.rules.get(o, []), facts or {})
            if stop: barred[o] = stop; continue
            ask += [u for u in unk if u not in ask]; e = self.effect_for(x, o) if self.effect_for else d["effect"]; e = e if isinstance(e, (tuple, list)) else (e, e, e)
            T[o] = {self.outcome: tuple(min(1., base * v) for v in e), **d.get("harms", {})}
        if not T: return Answer(q, "none_safe", "None of these options is safe here.", next_steps=["Ask a specialist."], numbers={"barred": barred})
        w = self.weigh.weigh(T); why = [_s("chance", f"With {o}, the chance of {self.outcome} {f'within {self.horizon:g} {self.unit}' if self.unit else f'by {self.horizon:g}'} is {pc(T[o][self.outcome][0])}.", [o.lower(), self.outcome.lower()]) for o in w["order"]]
        why += [_s("rule", f"The option {o} is ruled out: {s[0]}", [o.lower(), "ruled out"]) for o, s in barred.items()]; tip = None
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
    It says when to act and when to look again. It never gives a dose.
    """
    trend: object
    change: object
    every: float
    per: str = "month"

    def __call__(self, times, values):
        q = "How much, when, how long?"; t, v = list(times), list(values)
        if len(t) < 3: return Answer(q, "need_facts", "Too few readings to see a trend.", unknown=[f"{3 - len(t)} more reading{'s' if len(t) < 2 else ''} needed."], next_steps=[f"Check again in {_n(self.every, self.per)}."])
        g = self.trend.fit(t, v); now = g.t_[-1]; c = self.change.check(g.v_[0], g.v_[-1]); p = g.chance_past_limit(now + self.every); x = g.crosses(4 * self.every); past = v[-1] > g.limit if g.bad == "above" else v[-1] < g.limit
        past_before = g.v_[-2] > g.limit if g.bad == "above" else g.v_[-2] < g.limit; why = [c["statement"], g.statement(self.per)]; num = {"past_limit": bool(past), "chance_past_limit_next_check": p, "crosses_at": x, "change_percent": c["percent"], "change_needed_percent": c["needed"]}; flip = f"the limit is {g.limit:g}. A reading on the other side of it would change this."
        if past and past_before: return Answer(q, "change_now", f"Past the limit twice in a row. Time to change something.", why, flip, next_steps=["Change the plan.", f"Check again in {_n(self.every / 2, self.per)} to see if it worked."], numbers=num)
        if past: return Answer(q, "repeat", "Past the limit once. Repeat it before acting.", why, flip, next_steps=["Repeat the reading soon.", "If it is still past the limit, change the plan."], numbers=num)
        if p > .5 or x and x - now <= self.every: return Answer(q, "check_sooner", "In range now, but heading for the limit.", why, flip, next_steps=[f"Check again in {_n(self.every / 2, self.per)}, not {self.every:g}.", "Decide now what you will change if it crosses."], numbers=num)
        return Answer(q, "keep_going", "In range and likely to stay there. Keep going.", why, flip, next_steps=[f"Check again in {_n(self.every, self.per)}."], numbers=num)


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

    def limits(self):
        """(below this chance, do nothing; above this chance, treat without testing; the point where treating is worth it)."""
        b, h, k, s, f = self.benefit, self.harm, self.test_harm, self.sensitivity, 1 - self.specificity; lo = (f * h + k) / (f * h + s * b); hi = ((1 - f) * h - k) / ((1 - f) * h + (1 - s) * b); return (lo, hi, h / (h + b))

    def after(self, p):
        """Chance of having it after a positive, then after a negative."""
        s, f = self.sensitivity, 1 - self.specificity; return p * s / (p * s + (1 - p) * f), p * (1 - s) / (p * (1 - s) + (1 - p) * (1 - f))

    def __call__(self, p):
        q = "Is another test worth it?"; lo, hi, t = self.limits(); a, b = self.after(p); n = {"chance": p, "test_between": (lo, hi), "treat_above": t, "if_positive": a, "if_negative": b}
        why = [_s("chance", f"The chance of {self.condition} is {pc(p)} now. After a positive {self.test} it would be {pc(a)}, and after a negative one {pc(b)}.", [self.condition.lower(), self.test.lower()])]; flip = f"the test is worth doing when the chance is between {pc(lo)} and {pc(hi)}."
        if lo >= hi: return Answer(q, "never_worth_it", f"The {self.test} is never worth it here.", why, "a better or safer test.", next_steps=["Treat." if p >= t else "Don't treat, and watch."], numbers=n)
        if p < lo: return Answer(q, "skip_dont_treat", f"Skip the {self.test}. Even a positive result wouldn't justify treating.", why, flip, next_steps=["Look for another explanation.", "Come back if something new appears."], numbers=n)
        if p > hi: return Answer(q, "skip_treat", f"Skip the {self.test}. Even a negative result wouldn't rule this out.", why, flip, next_steps=["Act as if the condition is present."], numbers=n)
        return Answer(q, "do_test", f"Do the {self.test}. The result decides what happens next.", why, flip, next_steps=["Positive: treat.", "Negative: don't treat, and look for another explanation."], numbers=n)


@dataclass
class WhereHowFast:
    """Ingredients: RiskLater, GettingWorse, WeighItTogether in spirit: a place is chosen by the most risk it can safely hold.

    places: list of (name, highest safe chance), safest-to-leave first, such as [("home", .02), ("ward", .15), ("intensive care", 1.)].
    """
    risk: object
    outcome: str
    within: float
    places: list
    rules: list = field(default_factory=list)        # any of these stops the person going to the first place
    unit: str = "hours"

    def __call__(self, x, facts=None, trend=None):
        q = "Where, and how fast?"; p = float(self.risk.by(x, self.within)[0]); i = next((k for k, (_, m) in enumerate(self.places) if p <= m), len(self.places) - 1); stop, ask = check_rules(self.rules, facts or {}); worse = bool(trend and trend.real() and (trend.slope_ > 0) == (trend.bad == "above"))
        ex = self.risk.explainer(self.within); why = [_s("chance", f"The chance of {self.outcome} within {self.within:g} {self.unit} is {pc(p)}.", [self.outcome.lower()])] + [s for s in ex.statements(np.asarray(x, float), 2) if s["kind"] == "attribution"]; base = i
        if worse: i = min(i + 1, len(self.places) - 1); why.append(trend.statement(self.unit.rstrip("s")))
        if stop and i == 0: i = 1; why += [_s("rule", f"Not {self.places[0][0]} yet: {s}", [self.places[0][0].lower()]) for s in stop]
        n = {"chance": p, "place_by_risk_alone": self.places[base][0], "getting_worse": worse, "stopped_by": stop}; flip = f"{self.places[i][0]} is for a chance of up to {pc(self.places[i][1])}." if self.places[i][1] < 1 else ""
        if i == 0 and ask: return Answer(q, "need_facts", f"Could go {self.places[0][0]} once these are settled.", why, flip, ask, ["Answer the open questions, then ask again."], n)
        n["urgency"] = p + (.1 if worse else 0); return Answer(q, self.places[i][0].replace(" ", "_"), f"{self.places[i][0].capitalize()}.", why, flip, next_steps=["Look again in {:g} {}.".format(max(1, self.within / (6 if worse else 3)), self.unit)] + (["If the next look is better, step down."] if i else ["Say clearly what should bring them back."]), numbers=n)

    def queue(self, people):
        """people: name -> (x, facts, trend). Who to see first."""
        out = [(n, self(*v)) for n, v in people.items()]; return sorted(out, key=lambda t: -(t[1].numbers.get("urgency", t[1].numbers["chance"])))

"""Layer 1, the machine learning base: works it out. What is wrong?

It gives the chance of each answer, says "not sure" when it can't rule one out, and names the test that would best tell them apart.
"""
from cdss import RiskNow, Rule, WhatIsWrong, choose_model, guarded
from cdss.ingredients import black_box
from data.invented import KIT, OTHER_UNITS, RANGES, people

FACTS = [f["name"] for f in KIT["facts"]]; UNITS = {f["name"]: f["unit"] for f in KIT["facts"]}; OPTIONS = [o["name"] for o in KIT["options"]]
X, y = people(2500, 1); C, d = people(1200, 2)                      # learn on some people, set the "not sure" limits on others
model = RiskNow(FACTS, UNITS, possible=RANGES, other_units=OTHER_UNITS).fit(X, y, C, d); tool = WhatIsWrong(model, tests=KIT["tests"])
PERSON = next(x for x in people(40, 9)[0][3:] if not model.problems(x))                                       # one invented person, to try it on

RULES = [Rule(r["ask"], r["fact"], r["stops_when"]) for r in KIT["safety"]]        # these outrank the model

def ask(person=PERSON, facts=None): return guarded(RULES, facts, "What is wrong?", lambda: tool(person))
def explainer(): return model.explainer(model.answers_[0])
def fresh(n=40): return people(n, 7)[0]

def compare():
    """Does a black box earn its place? The readable model stays unless the black box is clearly better on new people."""
    Z, e = people(1500, 5); first = model.answers_[0]; rival = RiskNow(FACTS, UNITS, black_box()).fit(X, y, C, d); return choose_model(lambda q: model.chance(q, first), lambda q: rival.chance(q, first), Z, e == first)["why"]

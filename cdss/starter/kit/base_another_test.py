"""Layer 1, the machine learning base: works it out. Is another test worth it?

It estimates the chance of the condition, then asks one thing: could the result change the plan? If not, skip the test.
"""
from cdss import AnotherTest, RiskNow, Rule, choose_model, guarded
from cdss.ingredients import black_box
from data.invented import KIT, OTHER_UNITS, RANGES, people

FACTS = [f["name"] for f in KIT["facts"]]; UNITS = {f["name"]: f["unit"] for f in KIT["facts"]}; Q = KIT["test"]
X, y = people(2500, 1); C, d = people(1200, 2); model = RiskNow(FACTS, UNITS, possible=RANGES, other_units=OTHER_UNITS).fit(X, y, C, d)
tool = AnotherTest(Q["name"], KIT["condition"], Q["finds_it_if_there"], Q["clear_if_not_there"], Q["good_of_treating"], Q["harm_of_treating_for_nothing"], Q["harm_of_the_test"])
PERSON = next(x for x in people(40, 9)[0][3:] if not model.problems(x))

RULES = [Rule(r["ask"], r["fact"], r["stops_when"]) for r in KIT["safety"]]        # these outrank the model

def ask(person=PERSON, facts=None): return guarded(RULES, facts, "Is another test worth it?", lambda: tool.for_person(model, person))
def explainer(): return model.explainer(1)
def fresh(n=40): return people(n, 7)[0]

def compare():
    """Does a black box earn its place? The readable model stays unless the black box is clearly better on new people."""
    Z, e = people(1500, 5); rival = RiskNow(FACTS, UNITS, black_box()).fit(X, y, C, d); return choose_model(model.chance, rival.chance, Z, e == 1)["why"]

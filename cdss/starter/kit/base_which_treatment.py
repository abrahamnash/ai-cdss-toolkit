"""Layer 1, the machine learning base: works it out. Which treatment?

It estimates this person's chance of the bad outcome, applies what each option does to it, and weighs that against harm.
The effect of each option must come from randomized trials, never from who happened to get it.
"""
from cdss import RiskLater, Rule, WeighItTogether, WhichTreatment
from data.invented import KIT, OTHER_UNITS, RANGES, people

FACTS = [f["name"] for f in KIT["facts"]]; UNITS = {f["name"]: f["unit"] for f in KIT["facts"]}
X, T, happened = people(1500, 1); model = RiskLater(FACTS, UNITS, possible=RANGES, other_units=OTHER_UNITS).fit(X, T, happened)
RULES = {}
for r in KIT["safety"]: RULES.setdefault(r["applies_to"], []).append(Rule(r["ask"], r["fact"], r["stops_when"]))
tool = WhichTreatment(model, KIT["outcome"], KIT["within"], {o["name"]: {"effect": tuple(o["share_of_bad_outcome_left"]), "harms": {"harm from treatment": tuple(o["chance_of_harm"])}} for o in KIT["options"]}, WeighItTogether(KIT["person_minds"]), rules=RULES, unit=KIT["time_unit"])
PERSON = next(x for x in people(40, 9)[0][3:] if not model.problems(x))

def ask(person=PERSON, facts=None): return tool(person, facts or {})
def explainer(): return model.explainer(KIT["within"])
def fresh(n=40): return people(n, 7)[0]
def compare(): return "Only a readable model is fitted here. To try a black box, pass learner= to RiskLater, and compare them on people neither has seen."

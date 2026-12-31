"""Layer 1, the machine learning base: works it out. Where, and how fast?

It estimates the chance of getting worse soon, and picks the first place that can safely hold that much risk.
"""
from cdss import RiskLater, Rule, WhereHowFast
from data.invented import KIT, people

FACTS = [f["name"] for f in KIT["facts"]]; UNITS = {f["name"]: f["unit"] for f in KIT["facts"]}
X, T, happened = people(1500, 1); model = RiskLater(FACTS, UNITS).fit(X, T, happened)
tool = WhereHowFast(model, KIT["outcome"], KIT["within"], [(o["name"], o["safe_up_to"]) for o in KIT["options"]], rules=[Rule(r["ask"], r["fact"], r["stops_when"]) for r in KIT["safety"]], unit=KIT["time_unit"])
PERSON = people(40, 9)[0][3]

def ask(person=PERSON, facts=None): return tool(person, facts or {})
def explainer(): return model.explainer(KIT["within"])
def fresh(n=40): return people(n, 7)[0]
def compare(): return "Only a readable model is fitted here. To try a black box, pass learner= to RiskLater, and compare them on people neither has seen."

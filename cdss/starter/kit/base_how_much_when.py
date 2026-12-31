"""Layer 1, the machine learning base: works it out. How much, when, how long?

It follows one measurement over time: is the change real, which way is it heading, and when would it cross the line?
It says when to act and when to look again. It never gives a dose.
"""
from cdss import GettingWorse, HasItChanged, HowMuchWhen, Rule, guarded
from data.invented import KIT, readings

M = KIT["measure"]; FACTS = [f["name"] for f in KIT["facts"]]
tool = HowMuchWhen(GettingWorse(M["name"], M["unit"], M["limit"], M["bad"]), HasItChanged(M["name"], M["unit"], M["test_noise_percent"], M["natural_swing_percent"]), KIT["check_every"], KIT["time_unit"])
PERSON = readings()

RULES = [Rule(r["ask"], r["fact"], r["stops_when"]) for r in KIT["safety"]]        # these outrank the model

def ask(person=PERSON, facts=None): return guarded(RULES, facts, "How much, when, how long?", lambda: tool(*person))
def explainer(): return None                                        # one straight line and one limit: a person can read the whole model
def fresh(n=40): return [readings(s) for s in range(n)]
def compare(): return "Nothing here needs a black box. The model is one straight line, one limit, and the known noise of the test."

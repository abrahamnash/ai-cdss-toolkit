"""Layer 2, interpretability and explainability (XAI): shows why, and tests whether the reasons can be trusted.

Interpretable means a person can read the whole model. Explainable means the model is a black box, so a second method describes it from outside.
"""
from cdss import trust
import layer1_base as base

def why(person=None, answer=None):
    """The reasons, as checked sentences. Each one can be traced to a number."""
    return (answer or base.ask(base.PERSON if person is None else person)).why

def what_would_change_it(person=None):
    """The smallest change that would give a different answer. It describes the model, not a treatment."""
    return base.ask(base.PERSON if person is None else person).changes_it or "Nothing small would change it."

def can_we_trust_it():
    """Tests of the explanation itself. A reason can sound right and be wrong."""
    ex = base.explainer()
    if ex is None:   # readable by design, so test steadiness instead: leave out one reading. Does the answer hold?
        same = [base.tool(t[:-2] + t[-1:], v[:-2] + v[-1:]).answer == base.tool(t, v).answer for t, v in base.fresh()]; return {"The answer holds when one reading is left out": round(sum(same) / len(same), 2)}
    return trust.report(ex, base.fresh(25))

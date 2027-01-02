# The engine

The parts of a decision tool: models, explanations, and the checks on them. The [scaffolds](../scaffolds/README.md) are built from these. **Start there** unless you want to change the parts.

```
pip install -e .
python -m cdss kit infect-027     # the teaching kit: all three layers, in the smallest code
python examples/five_decisions.py # all five kinds, side by side
python -m pytest
```

## Start from the nearest decision

| Decision | Class | It answers |
| --- | --- | --- |
| What is wrong? | `WhatIsWrong` | The likely answers, and the test that would best tell them apart |
| Which treatment? | `WhichTreatment` | What each option would do for this person, weighed by what they mind most |
| How much, when, how long? | `HowMuchWhen` | Keep going, change now, repeat, or check sooner. Never a dose |
| Is another test worth it? | `AnotherTest` | Test, or skip it because the result wouldn't change the plan |
| Where, and how fast? | `WhereHowFast` | Home, ward or intensive care, and who to see first |

Each returns an `Answer`: the headline, the reasons, what would change it, what is still unknown, and the next steps. Facts are checked first, so a wrong unit stops it. Safety rules outrank every model. "Nobody knows" is never treated as "no".

## Swap in your own parts

| Layer | File | Holds |
| --- | --- | --- |
| **1. Machine learning base** | `ingredients.py` | `RiskNow`, `RiskLater`, `GettingWorse`, `SeeAndMeasure`, `HasItChanged`, `ReadTheRecord`, `WeighItTogether` |
| | | `choose_model()` keeps the readable model unless the black box is clearly better |
| | `facts.py` | Blank, impossible, wrong unit, or a person unlike those it learned from |
| | [`open_tables/`](open_tables/README.md) | How much 123 lab tests swing in one healthy person, so nobody has to guess |
| **2. Interpretability and XAI** | `xai.py` | SHAP, LIME, counterfactuals, rule extraction, similar patients, importance, effect curves, image occlusion, concept tests. All work on any model |
| | `trust.py` | Tests of the explanation itself: does it add up, is it steady, do two methods agree? |
| | `translate.py` | From what an engineer sees to what a doctor reads |
| **3. Language** | `language.py`, `check.py` | A language model may put the reasons in a better order and join them, word for word. It may also explain the jargon and answer follow-up questions. Those two are checked less strictly, so test them with people |

```python
from cdss import RiskNow, Explainer, trust, choose_model
from cdss.ingredients import black_box

model = RiskNow(names, units, black_box()).fit(X, y, X_check, y_check)
ex = model.explainer()
ex.shap(x); ex.counterfactual(x); ex.rules(x)   # why, what would flip it, and the rule it follows
trust.report(ex, X_new[:40])                    # can those be trusted?
```

**Written from the original papers, to be small and easy to read.** For large data or neural networks, use the well-known libraries listed in [`library/explanation.csv`](../library/explanation.csv). `model.py` is the smallest complete example.

## From engineer to doctor

`translate.py` handles five common kinds of explanation. Run `python examples/engineer_to_doctor.py` to see each one.

| Engineer sees | Doctor reads (made-up example) |
| --- | --- |
| Attribution scores, such as SHAP | The platelet count of 114.9 raises the risk. |
| A counterfactual: the nearest point with a different answer | If the spleen length were 13.7 cm instead of 14.5 cm, the model would put the risk below 50%. This describes the model, not a treatment. |
| Nearest neighbours in the data or in a model's internal numbers | Of the 20 most similar past patients, 9 had the condition. |
| Concept vectors: directions inside a network that stand for an idea | The model sees more marrow scarring than in a typical patient. |
| A saliency map: a heat map of where the model looked | Warning: about 100% of the model's focus was outside every named part, so be wary of this result. |

A translation is only as good as the explanation underneath. If a SHAP value or heat map misleads, the plain sentence will mislead more smoothly.

## What the checker catches

Tests feed it six kinds of false note: a flipped direction, a wrong risk, an invented number, a dropped factor, added advice and hidden doubt. All are rejected, for every one of 300 made-up patients.

It reads wording by rule, so a clever sentence could still fool it, and it rejects some good notes. Before real use, test it on notes from a real language model, read by clinicians.

## Terms

- **Calibrated:** when it says 20%, about 20 in 100 such patients have the problem.
- **Not sure:** given when neither answer can be ruled out at the chosen error rate (10% here). The method is called conformal prediction. Its promise holds only if new patients resemble the ones used to set it.


The thinking behind it, with references, is in [`docs/design.md`](../docs/design.md).

## What it can't do yet

- **It has only met invented people.** Nothing here shows it works on real ones.
- **"What is wrong?" sees one illness at a time,** unless you give it a yes/no model for each (`separate=`). It notices about two in three people whose illness isn't on its list, in our invented test. It misses the rest.
- **A few rules are ours, not from a study.** Going up one place when someone is getting worse, and how soon to look again. Settle them with clinicians.
- **The swing table is for healthy adults.** Ill people can swing more.
- **Follow-up answers** can't bring in a new fact or number, but our own words could still be twisted.

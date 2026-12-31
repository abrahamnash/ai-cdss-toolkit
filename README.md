# AI-CDSS toolkit

AI models are usually explained in a language only engineers read: vectors, attribution scores, heat maps. This toolkit turns those into plain statements a doctor can use, and checks that nothing changed on the way.

It is for building AI clinical decision support systems (AI-CDSS): software that helps a clinician make one specific decision.

**Status: version 0.2, runs on made-up patients only.** To pick up the work, start with [`HANDOFF.md`](HANDOFF.md). It proves that the parts fit together. It proves nothing about accuracy in real people. Not a medical device, and not for patient care.

## The bigger plan

![How the projects fit together](assets/vision.svg)

Four kinds of action cover about nine in ten decisions in a random sample of 200 from the Atlas. So the plan is a small set of tested recipes, not thousands of separate tools. The full plan, and three jobs ready to start, are in [`handoffs/`](handoffs/README.md).

## What already exists

**What to build on, layer by layer, and six rules the evidence gives us:** [`landscape/library/`](landscape/library/README.md).

[`landscape/`](landscape/) lists who is working on AI for clinical decisions: hospitals with running studies, open code from published papers, open datasets, and the gaps between them. It also tests the three-layer idea below against published work.

The decisions themselves are in the [Clinical Decision Atlas](https://github.com/abrahamnash/clinical-decision-atlas).

## From engineer to doctor

`cdss/translate.py` handles five common kinds of explanation. Run `python examples/engineer_to_doctor.py` to see each one.

| Engineer sees | Doctor reads (made-up example) |
| --- | --- |
| Attribution scores, such as SHAP | The platelet count of 114.9 raises the risk. |
| A counterfactual: the nearest point with a different answer | If the spleen length were 13.7 cm instead of 14.5 cm, the model would put the risk below 50%. This describes the model, not a treatment. |
| Nearest neighbours in the data or in a model's internal numbers | Of the 20 most similar past patients, 9 had the condition. |
| Concept vectors: directions inside a network that stand for an idea | The model sees more marrow scarring than in a typical patient. |
| A saliency map: a heat map of where the model looked | Warning: about 100% of the model's focus was outside every named part, so be wary of this result. |

A translation is only as good as the explanation underneath. If a SHAP value or heat map misleads, the plain sentence will mislead more smoothly.

## Three layers

| Layer | File | What it does |
| --- | --- | --- |
| 1. Statistics | `cdss/model.py` | A weighted checklist that gives a risk, and answers yes, no or **not sure** |
| 2. Explanation | `cdss/explain.py`, `cdss/translate.py` | Lists what raised or lowered this patient's risk, or translates another kind of explanation |
| 3. Plain language | `cdss/language.py` | Turns layer 2 into two or three sentences, using any language model |
| Safety check | `cdss/check.py` | Compares the sentences with layer 2. If anything differs, the plain list is shown instead |

The language model never produces the risk, and never sees more than layer 2.

## Try it

```
pip install -r requirements.txt
python examples/made_up_patients.py
python -m pytest
```

## What the checker catches

Tests feed it six kinds of false note: a flipped direction, a wrong risk, an invented number, a dropped factor, added advice and hidden doubt. All are rejected, for every one of 300 made-up patients.

It reads wording by rule, so a clever sentence could still fool it, and it rejects some good notes. Before real use, test it on notes from a real language model, read by clinicians.

## Terms

- **Calibrated:** when it says 20%, about 20 in 100 such patients have the problem.
- **Not sure:** given when neither answer can be ruled out at the chosen error rate (10% here). The method is called conformal prediction. Its promise holds only if new patients resemble the ones used to set it.

## To use it for a real decision

1. Choose one decision, for example from the Clinical Decision Atlas.
2. Replace `examples/made_up_patients.py` with approved data. Never put patient data in this repository.
3. Compare with what doctors do now, in a hospital the model has never seen.
4. Test whether doctors catch it when it is wrong. Explanations alone do not make them.

The thinking behind it, with references, is in [`docs/design.md`](docs/design.md).

Licence: MIT.

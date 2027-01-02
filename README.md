# AI-CDSS toolkit

**AI that helps a doctor decide.** An AI clinical decision support system, or AI-CDSS, takes what is known about one patient and helps with one decision. The doctor makes it.

[![One example patient: what is known, the tool, and the doctor's decision](assets/opening.webp)](https://abrahamnash.github.io/ai-cdss-toolkit/)

### [Open the interactive page](https://abrahamnash.github.io/ai-cdss-toolkit/)

The same page is in [`explore/`](explore/): download the repo and open it in a browser, with nothing to install.

| You are | Start here |
| --- | --- |
| **Curious** | The interactive page above |
| **A developer** | [Turn a decision into code](#turn-any-decision-into-code), then read [`cdss/`](cdss/README.md) |
| **A clinician** | [Tell us which decision matters](CONTRIBUTING.md) |
| **A researcher** | [`library/`](library/README.md) for papers and code, [`open-data/`](open-data/README.md) for datasets |
| **Picking up the work** | [`HANDOFF.md`](HANDOFF.md) |

## Turn any decision into code

There are 10,720 decisions in the [Clinical Decision Atlas](https://github.com/abrahamnash/clinical-decision-atlas). Any of them can be your starting point:

```
pip install -e .
python -m cdss find "sepsis fluids"     # search them
python -m cdss new infect-027           # make a small working tool for one
cd infect-027 && python run.py --page   # see it, in three layers
```

| You get | It holds |
| --- | --- |
| `layer1_base.py` | **Works it out:** the safety rules and the model |
| `layer2_xai.py` | **Shows why:** each reason, what would change the answer, and whether the explanation can be trusted |
| `layer3_words.py` | **Puts it in words:** a note for a doctor and one for a patient, with every number checked |
| `README.md` | Eight steps from invented numbers to a real test |

**The numbers in a new kit are invented, and it says so on every answer.** It shows how the parts fit. It knows no medicine until you and a clinician give it some.

Is your decision missing? `python -m cdss new --question "..." --kind which-treatment --facts "a; b; c" --options "x / y"`.

## 1. It is built in layers

A machine learning base, an explanation, plain language, then the screen.

![One layer on screen: tap a fact to take it away and watch the answer change](assets/layers.webp)

| Layer | Its job | Common techniques |
| --- | --- | --- |
| **1. Machine learning base** | Work it out: measure or predict, and say how sure it is | Risk scores, regression, boosted trees, neural networks |
| **2. Interpretability and explainability (XAI)** | Show why, in a way you can test. *Interpretable* means a person can read the whole model. *Explainable* means the model is a black box, so a second method explains it from outside | Readable: points scores, rule lists. Black box: SHAP, LIME, counterfactuals, rule extraction, similar patients, heat maps |
| **3. Language** | Say it plainly, with every number checked | Fixed sentences, language models |
| **4. Interface** | Show it where the choice is made | A card in the hospital record |

## 2. It helps with one of five kinds of decision

<img src="assets/actions.webp" alt="Dots, each a medical decision, flow from 37 specialties into five kinds of decision" width="100%">

**What is wrong? Which treatment? How much, when, how long? Is another test worth it? Where, and how fast?** By our rules, 97 in 100 of the 10,720 decisions in the Atlas are one of these.

## 3. A configuration is a recipe

One decision, plus the ingredients it needs.

![A decision with its ingredients lit up](assets/recipe.webp)

| Decision | Usual ingredients |
| --- | --- |
| **What is wrong?** | Risk now, see and measure, read the record, weigh it together |
| **Which treatment?** | Risk later, risk now, weigh it together |
| **How much, and when?** | Risk later, getting worse, has it changed |
| **Is another test worth it?** | Risk now, risk later |
| **Where, and how fast?** | Risk later, getting worse, weigh it together |

These are starting points, from 200 decisions sorted by two AI reviewers. **Each one runs as code, on invented patients:**

```python
from cdss import AnotherTest

ask = AnotherTest("scan", "condition A", sensitivity=.90, specificity=.85, benefit=4, harm=1, test_harm=.02)
print(ask(0.30).text())   # Do the scan. The result decides what happens next.
print(ask(0.02).text())   # Skip the scan. Even a positive result wouldn't justify treating.
```

## 4. Build it well

1. **Start simple.** A clever model has to earn its place.
2. **End in an action.** A number helps when it comes with a next step.
3. **Let doctors correct it.**
4. **Use plain, checked words.** Easy to believe is not the same as right.
5. **Test it when it is wrong.**

The studies behind them are in [`library/`](library/README.md).

## Find your way

| Folder | What you get |
| --- | --- |
| [`projects/`](projects/README.md) | Our tools, one space for each: two working, two planned |
| [`matches/`](matches/README.md) | What exists for each of the 2,106 problems in the Atlas: tools, studies, data, code and hospitals |
| [`explore/`](explore/) | The interactive pages, and the rules that sort all 10,720 decisions |
| [`configurations/`](configurations/README.md) | Full starting kits. The first, "Which treatment?", runs with one command |
| [`library/`](library/README.md) | Papers, open code, existing systems and people for each layer, from medicine and far beyond. Start with [what to build with, and why](library/build-with/README.md) |
| [`open-data/`](open-data/README.md) | 7,325 medical datasets in [one catalog](open-data/catalog/README.md), and a short list of 244 to start with |
| [`cdss/`](cdss/README.md) | Working code: five decisions, seven ingredients, seven XAI methods, the checks on them, and the starter command |
| [`hospitals/`](hospitals/README.md) | Who already works this way |
| [`landscape/`](landscape/README.md) | The wide search behind it all |
| [`handoffs/`](handoffs/README.md) | The plan, and how to pick up the work |

## Tools built this way

The [full list](https://github.com/abrahamnash/clinical-decision-atlas/blob/main/community/tools.csv) says who is building what. [Add yours](CONTRIBUTING.md).

Each helps with one decision and has its own space. [See them all](projects/README.md).

| Tool | The decision | Stage |
| --- | --- | --- |
| [Drip to tablet](https://github.com/abrahamnash/iv-to-oral-cdss) | Who could switch from antibiotics by drip to tablets today? | [Working prototype](https://abrahamnash.github.io/iv-to-oral-cdss/) |
| [Gaucher bone](https://github.com/abrahamnash/gaucher-cdss) | Is this bone getting worse on MRI, and what could come next? | [Working prototype](https://abrahamnash.github.io/gaucher-cdss/) |
| [First antibiotic](projects/first-antibiotic/README.md) | Which antibiotic to start with, before the lab knows? | Plan, with open data ready |
| [Surgery scheduling](projects/surgery-scheduling/README.md) | Who goes to the operating room next? | Plan |

The decisions themselves are in the [Clinical Decision Atlas](https://github.com/abrahamnash/clinical-decision-atlas).

---

Research only, never patient care. No patient data here. AI found and checked almost everything in this repo, and no clinician has reviewed it. Licence: MIT.

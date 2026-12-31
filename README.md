# AI-CDSS toolkit

**AI that helps a doctor decide.** An AI clinical decision support system, or AI-CDSS, takes what is known about one patient and helps with one decision. The doctor makes it.

[![One example patient: what is known, the tool, and the doctor's decision](assets/opening.webp)](https://claude.ai/artifact/EDqWq5q4WCeR7zmpxL9S3Y)

### [Open the interactive page](https://claude.ai/artifact/EDqWq5q4WCeR7zmpxL9S3Y)

It is private for now. The same page is in [`explore/`](explore/).

## 1. It is built in layers

A machine learning base, an explanation, plain language, then the screen.

![One layer on screen: tap a fact to take it away and watch the answer change](assets/layers.webp)

| Layer | Its job | Common techniques |
| --- | --- | --- |
| **1. Machine learning base** | Work it out: measure or predict, and say how sure it is | Risk scores, regression, boosted trees, neural networks |
| **2. Interpretability and explainability** | Show why, in a way you can test. *Interpretable* means the model itself is simple enough to read. *Explainable* means a second method explains a complex one afterwards | Point scores, rule lists. SHAP, "what if" changes, heat maps |
| **3. Language** | Say it plainly, with every number checked | Fixed sentences, language models |
| **4. Interface** | Show it where the choice is made | A card in the hospital record |

## 2. It helps with one of five kinds of decision

<img src="assets/actions.webp" alt="Dots, each a medical decision, flow from 37 specialties into five kinds of decision" width="100%">

**What is wrong? Which treatment? How much, when, how long? Is another test worth it? Where, and how fast?** By our rules, 97 in 100 of the 9,945 decisions in the Atlas are one of these.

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

These are starting points, from 200 decisions sorted by two AI reviewers.

## 4. Build it well

1. **Start simple.** A clever model has to earn its place.
2. **End in an action.** A number helps when it comes with a next step.
3. **Let doctors correct it.**
4. **Use plain, checked words.** Easy to believe is not the same as right.
5. **Test it when it is wrong.**

The studies behind them are in [`methods/`](methods/README.md).

## Find your way

| Folder | What you get |
| --- | --- |
| [`explore/`](explore/) | The interactive pages, and the rules that sort all 9,945 decisions |
| [`methods/`](methods/README.md) | What works, from 344 papers and projects |
| [`open-data/`](open-data/README.md) | 244 open datasets, and which are worth your time |
| [`cdss/`](cdss/README.md) | Working code: predict, explain, put into words, check |
| [`hospitals/`](hospitals/README.md) | Who already works this way |
| [`landscape/`](landscape/README.md) | The wide search behind it all |
| [`handoffs/`](handoffs/README.md) | The plan, and how to pick up the work |

## Tools built this way

Each lives in its own repo, with its own evidence.

- [gaucher-cdss](https://github.com/abrahamnash/gaucher-cdss): measuring bone disease in Gaucher disease on MRI.

The decisions themselves are in the [Clinical Decision Atlas](https://github.com/abrahamnash/clinical-decision-atlas).

---

Research only, never patient care. No patient data here. AI found and checked almost everything in this repo, and no clinician has reviewed it. Licence: MIT.

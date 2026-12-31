# AI-CDSS toolkit

**Thousands of medical decisions. Four actions. A few designs that could serve most of them.**

AI-CDSS stands for AI clinical decision support system: software that helps a clinician make one decision.

<img src="assets/actions.webp" alt="Dots, each a medical decision, flow from 37 specialties into a few kinds of action" width="100%">

### [Open the interactive page](https://claude.ai/artifact/EDqWq5q4WCeR7zmpxL9S3Y)

It is private for now. The same page is in [`explore/`](explore/).

## The configurations

A doctor must **act**. A tool must first **work something out**.

<img src="assets/configurations.webp" alt="One configuration on screen: who does better with a treatment than without it" width="100%">

| Act | Work out |
| --- | --- |
| Which treatment · How much, and when · Is another test worth it · Where, and how fast | Risk now · Risk later · Getting worse · See and measure · Has it changed · Read the record · Weigh it together |

## Five principles

1. **Start simple.** A clever model has to earn its place.
2. **End in an action.** A number helps when it comes with a next step.
3. **Let doctors correct it.**
4. **Use plain, checked words.** Easy to believe is not the same as right.
5. **Test it when it is wrong.**

The studies behind them are in [`methods/`](methods/README.md).

## Find your way

| Folder | What you get |
| --- | --- |
| [`explore/`](explore/) | The interactive page, and the rules that sort all 9,945 decisions |
| [`methods/`](methods/README.md) | What works, from 344 papers and projects |
| [`open-data/`](open-data/README.md) | 244 open datasets, and which are worth your time |
| [`cdss/`](cdss/README.md) | Working code: predict, explain, put into words, check |
| [`hospitals/`](hospitals/README.md) | Who already works this way |
| [`landscape/`](landscape/README.md) | The wide search behind it all |
| [`handoffs/`](handoffs/README.md) | The plan, and how to pick up the work |

## Its neighbors

- **The questions:** [Clinical Decision Atlas](https://github.com/abrahamnash/clinical-decision-atlas), 9,945 decisions across 37 specialties.
- **The tools:** each has its own repo. The first is [gaucher-cdss](https://github.com/abrahamnash/gaucher-cdss).

---

Research only, never patient care. No patient data here. AI found and checked almost everything in this repo, and no clinician has reviewed it. Licence: MIT.

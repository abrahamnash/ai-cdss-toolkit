# Plan: from list to tools

## How the repos fit together

| Repo | Question it answers |
| :--- | :--- |
| [clinical-decision-atlas](https://github.com/abrahamnash/clinical-decision-atlas) | Which decisions exist? |
| ai-cdss-toolkit, this folder | Who has already worked on them, with what code and data? |
| ai-cdss-toolkit, [`library/`](../README.md) | What should we build on, layer by layer? |
| ai-cdss-toolkit, the rest | How do we build a tool for one? |
| Open data repo, next | What data can each decision use? ([job B](../../docs/plans/B-data.md)) |
| Hospital map, next | Who would use it, and who holds the data? ([job C](../../docs/plans/C-hospitals.md)) |
| [gaucher-cdss](https://github.com/abrahamnash/gaucher-cdss) | A worked tool, kept in its own repo |

**Keep them separate, joined by decision ID.** Each Atlas decision has an ID, such as `emerge-025`. If every tool, dataset and study is tagged with the IDs it serves, merging later is simple. This folder can become its own repo, `clinical-ai-landscape`, whenever Abraham creates one.

## Steps

**Do now, because it takes time: get PhysioNet access.** It opens the hospital data that step 4 needs, and only Abraham can apply. The steps are in [`docs/plans/B-data.md`](../../docs/plans/B-data.md).

1. **Join to decisions.** Tag the main code, the main datasets and the randomized studies with decision IDs. Start with one specialty. *Done when* a reader can go from a decision to the tools for it.
2. **Read the closest works properly.** Start with SurvXAI, TRIAGE and ALEX. Run SurvXAI's code on its public datasets. *Stop if* its results can't be repeated.
3. **Ask for licences.** Email the authors of the 20 most useful unlicensed projects. Abraham sends these; Claude can draft them.
4. **Build one tool with all the parts.** Suggested: early warning in intensive care, because MIMIC-IV and eICU let us train on one and test on the other. Predict, explain, put into words, check. *Stop if* it does clearly worse on the second dataset.
5. **Move toward choosing.** Pick one treatment choice where trial data can be requested. This is the hard, valuable part.
6. **Search deeper.** arXiv, links inside full papers, Hugging Face, PhysioNet and FDA-authorized products. Check a sample by hand each time.

## Waiting on Abraham

- Apply for PhysioNet access now, because it takes time. It needs a short course and a signed agreement in your name.
- Which specialty should be joined to decisions first? Hematology is suggested, to match the Atlas's deeper trial.
- Create the `clinical-ai-landscape` repo if you want this on its own.

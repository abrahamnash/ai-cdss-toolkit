# Risk and prognosis

The `estimate` scaffold

[← All scaffolds](../README.md)

**How likely is it?** It fits 166 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#estimate).

[**Try it: Is readmission likely enough after a COPD flare-up to arrange extra home support before discharge?**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/estimate/example/) Made-up people.

```bash
python -m cdss new --scaffold estimate --question "Is readmission likely enough after a COPD flare-up to arrange extra home support before discharge?" --facts "first fact; second fact; third fact" --options "first option / second option" --folder my-tool
```

## How it works

Table: one row per person. The facts, and `outcome` (1 it happened, 0 it didn't). Optional: id, when, group.
A short model you can read is compared with a black box. The black box is used only if it is clearly better.

**It has to beat:** the best single fact, and acting on everyone.

Code: [`scaffold.py`](scaffold.py), about 36 lines. Example: [`example/config.json`](example/config.json), [report](example/report.md).

## On real people

Is breast cancer likely enough to return within three years to add more treatment? 2,982 women in Rotterdam, tested on 686 in Germany ([data](https://github.com/vincentarelbundock/Rdatasets), from Royston and Altman 2013).

| Measure | This tool | Rival | |
| :--- | ---: | ---: | :--- |
| Ranking: ranks a person who had it above one who didn't | 0.71 | 0.7 | the best single fact (nodes with cancer) |
| Honest chances: gap between the chance it gives and what happened | 0.06 |  |  |
| Worth using: true finds per 100 people, after false alarms | 17.86 | 14.8 | acting on everyone, or no one |

| Gate | | Found |
| :--- | :---: | :--- |
| At least 100 people had the outcome? | ✅ | 224 did in this test set |
| Are its chances honest? | ❌ | Off by 5.7 points on average |
| Better than acting on everyone, or no one? | ❌ | 3.1 more true finds per 100 people (95% range -0.5 to 6.4) |
| Can its reasons be trusted? | ✅ | Hiding its top two reasons moves the answer by 0.12, and two random facts by 0.07. The top reason survives a small nudge 89% of the time |

Old teaching data. It shows whether the code finds what is already known, not that a tool is ready.

## Stronger engines to put inside

| Project | What it adds | Licence |
| :--- | :--- | :--- |
| [tabicl](https://github.com/soda-inria/tabicl) | A ready-trained model for small tables. Try it when the readable model falls short | Read the licence |
| [interpret](https://github.com/interpretml/interpret) | Boosted trees you can still read as curves | Any use, with credit |
| [riskslim](https://github.com/ustunb/riskslim) | Turns a model into a points score, proven to be the best of its size | Any use, with credit |
| [scikit-survival](https://github.com/sebp/scikit-survival) | When the question is how long, not only whether | Any use, but share your changes |
| [autoprognosis](https://github.com/vanderschaarlab/autoprognosis) | Searches many models at once, built for medicine | Any use, with credit |
| [MAPIE](https://github.com/scikit-learn-contrib/MAPIE) | Adds an honest "not sure" to any model | Any use, with credit |

We haven't run these. Keep the same `fit`, `test` and `decide`, and the screen and report follow.

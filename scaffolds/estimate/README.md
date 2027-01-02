# Risk and prognosis

[All eleven](../README.md) · **The code: `estimate`** · [What it is built from](../../library/by-task/estimate.md)

**How likely is it?** It fits 166 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#estimate).

## In the clinic

Lung ward. The day before discharge, 2:30 pm. The discharge nurse and the resident. The discharge checklist is open in the record. Is readmission likely enough after a COPD flare-up to arrange extra home support before discharge?

[**Try it**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/estimate/example/). Made-up people, never for patient care. Or make your own copy:

```bash
python -m cdss new pulmon-251
```

## How it works

Table: one row per person. The facts, and `outcome` (1 it happened, 0 it didn't). Optional: id, when, group.
A short model you can read is compared with a black box. The black box is used only if it is clearly better. In `never_if`, name the advice
(`if_high` or `if_low`, word for word) that must never be given to someone.

**It has to beat:** the best single fact, and acting on everyone.

**What a person decides, and the model can't change:** `never_if` in [`example/config.json`](example/config.json).

Code: [`scaffold.py`](scaffold.py), about 47 lines. Example: [settings](example/config.json), [report](example/report.md).

## On real people

Is breast cancer likely enough to return within three years to add more treatment? 2,982 women in Rotterdam, tested on 686 in Germany ([data](https://github.com/vincentarelbundock/Rdatasets), from Royston and Altman 2013).

| Measure | This tool | Compared with |
| :--- | ---: | :--- |
| **Telling people apart.** Take two people, one who had it and one who didn't. It gives the higher chance to the right one 71 times in 100. A coin toss gets 50. | 71 in 100 | The best single fact (nodes with cancer): 70 in 100 |
| **Honest chances.** When it says 20 in 100, the truth is usually within 5.7 points of that. | 5.65 points |  |
| **Worth using.** For every 100 people, using it is worth 18 people rightly helped, once needless action is taken off. | 17.86 per 100 | Acting on everyone, or no one: 14.8 per 100 |

| Test it must pass | | Found |
| :--- | :---: | :--- |
| At least 100 people had the outcome? | ✅ | 224 did in this test set |
| Are its chances honest? | ❌ | Off by 5.7 points on average |
| Better than acting on everyone, or no one? | ❌ | 3.1 more true finds per 100 people (95% range -0.5 to 6.4) |
| Can its reasons be trusted? | ✅ | Hiding its top two reasons moves the answer by 0.12, and two random facts by 0.07. The top reason survives a small nudge 89% of the time |

Old teaching data. It shows whether the code finds what is already known. It doesn't show that a tool is ready.

## The code, research and data behind it

[**Everything for this task**](../../library/by-task/estimate.md): what runs in our code today, what shaped it, open data to train on, and what is missing.

**Worth adding.** We found these and haven't run them. Each could go inside this tool:

| Project | What it adds | Can I build on it? |
| :--- | :--- | :--- |
| [tabicl](https://github.com/soda-inria/tabicl) | A ready-trained model for small tables. Try it when the readable model falls short | Read the licence |
| [interpret](https://github.com/interpretml/interpret) | Boosted trees you can still read as curves | Any use, with credit |
| [riskslim](https://github.com/ustunb/riskslim) | Turns a model into a points score, proven to be the best of its size | Any use, with credit |

Keep the same `fit`, `test` and `decide`, and the screen and report follow.

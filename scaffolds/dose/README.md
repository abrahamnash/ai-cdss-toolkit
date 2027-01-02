# Dose

[All eleven](../README.md) · **The code: `dose`** · [What it is built from](../../library/by-task/dose.md)

**How much, and when to adjust?** It fits 279 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#dose).

## In the clinic

Diabetes clinic, by phone. Friday, 11:00 am. The diabetes nurse, with the clinic doctor. This week's home readings are open beside the insulin plan. Raise, hold or lower long-acting insulin from this week's home readings?

[**Try it**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/dose/example/). Made-up people, never for patient care. Or make your own copy:

```bash
python -m cdss new endocr-283
```

## How it works

Table: one row per reading. `id`, `when`, `setting` (what the person was on), `reading` (what followed), and any facts.
It starts from what is typical, then learns how this person responds from their own readings: a few are enough. It only ever suggests a step
from the list a clinician wrote in config.json. It never invents a dose. After any reading below `danger_below`, it never goes up and never stays
the same. While the latest reading is in range or lower, it never goes up. In `never_if`, rule out "up", "keep" or "down". Rules there can use the facts, and also "latest reading", "lowest reading" and "setting".

**It has to beat:** assuming nothing changes.

**What a person decides, and the model can't change:** `never_if` in [`example/config.json`](example/config.json).

Code: [`scaffold.py`](scaffold.py), about 76 lines. Example: [settings](example/config.json), [report](example/report.md).

## On real people

Is this newborn's seizure drug level in range, or does the plan need to change? 59 newborns ([data](https://github.com/vincentarelbundock/Rdatasets), from Grasela and Donn 1985).

| Measure | This tool | Compared with |
| :--- | ---: | :--- |
| **Guessing the next reading.** Its guess at the next phenobarbital level is usually within 9.1 mg/L of the real one. | 9.12 mg/L | Assuming nothing changes: 10.16 mg/L |
| **Learning the person.** It learns from each person's own readings. This shows what that adds over treating everyone as typical. | 9.12 mg/L | Using only what is typical: 9.79 mg/L |

| Test it must pass | | Found |
| :--- | :---: | :--- |
| At least 50 people with three or more readings? | ❌ | 16 people |
| Better than assuming nothing changes? | ❌ | Closer by 1.05 (95% range -0.75 to 2.77) |
| Is its 90% range honest? | ❌ | 70% of readings fell inside it |

Old teaching data. It shows whether the code finds what is already known. It doesn't show that a tool is ready.

## The code, research and data behind it

[**Everything for this task**](../../library/by-task/dose.md): what runs in our code today, what shaped it, open data to train on, and what is missing.

**Worth adding.** We found these and haven't run them. Each could go inside this tool:

| Project | What it adds | Can I build on it? |
| :--- | :--- | :--- |
| [mrgsolve](https://github.com/metrumresearchgroup/mrgsolve) | Simulates how a drug rises and falls in the body | Any use, but share your changes |
| [do-mpc](https://github.com/do-mpc/do-mpc) | Plans a setting, checks the response, plans again | Any use, but share your changes |
| [gpytorch](https://github.com/cornellius-gp/gpytorch) | Flexible curves with honest uncertainty | Any use, with credit |

Keep the same `fit`, `test` and `decide`, and the screen and report follow.

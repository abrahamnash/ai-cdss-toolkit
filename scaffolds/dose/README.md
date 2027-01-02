# Dose

The `dose` scaffold

[← All scaffolds](../README.md)

**How much, and when to adjust?** It fits 279 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#dose).

[**Try it: Raise, hold or lower long-acting insulin from this week's home readings?**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/dose/example/) Made-up people.

```bash
python -m cdss new --scaffold dose --question "Raise, hold or lower long-acting insulin from this week's home readings?" --facts "first fact; second fact; third fact" --options "first option / second option" --folder my-tool
```

## How it works

Table: one row per reading. `id`, `when`, `setting` (what the person was on), `reading` (what followed), and any facts.
It starts from what is typical, then learns how this person responds from their own readings: a few are enough. It only ever suggests a step
from the list a clinician wrote in config.json. It never invents a dose.

**It has to beat:** assuming nothing changes.

Code: [`scaffold.py`](scaffold.py), about 57 lines. Example: [`example/config.json`](example/config.json), [report](example/report.md).

## On real people

Is this newborn's seizure drug level in range, or does the plan need to change? 59 newborns ([data](https://github.com/vincentarelbundock/Rdatasets), from Grasela and Donn 1985).

| Measure | This tool | Rival | |
| :--- | ---: | ---: | :--- |
| Guessing the next reading: how far off it is | 9.12 | 10.16 | assuming nothing changes |
| Learning the person: the same, when it ignores the person's own readings | 9.12 | 9.79 | what is typical |

| Gate | | Found |
| :--- | :---: | :--- |
| At least 50 people with three or more readings? | ❌ | 16 people |
| Better than assuming nothing changes? | ❌ | Closer by 1.05 (95% range -0.75 to 2.77) |
| Is its 90% range honest? | ❌ | 70% of readings fell inside it |

Old teaching data. It shows whether the code finds what is already known, not that a tool is ready.

## Stronger engines to put inside

| Project | What it adds | Licence |
| :--- | :--- | :--- |
| [mrgsolve](https://github.com/metrumresearchgroup/mrgsolve) | Simulates how a drug rises and falls in the body | Any use, but share your changes |
| [do-mpc](https://github.com/do-mpc/do-mpc) | Plans a setting, checks the response, plans again | Any use, but share your changes |
| [gpytorch](https://github.com/cornellius-gp/gpytorch) | Flexible curves with honest uncertainty | Any use, with credit |
| [filterpy](https://github.com/rlabbe/filterpy) | Follows the true value behind noisy readings | Any use, with credit |

We haven't run these. Keep the same `fit`, `test` and `decide`, and the screen and report follow.

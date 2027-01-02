# Beds and waiting lists

The `allocate` scaffold

[← All scaffolds](../README.md)

**Who goes next, and who gets the bed?** It fits 324 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#allocate).

[**Try it: Who goes to the operating room next?**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/allocate/example/) Made-up people.

```bash
python -m cdss new --scaffold allocate --question "Who goes to the operating room next?" --facts "first fact; second fact; third fact" --options "first option / second option" --folder my-tool
```

## How it works

Table of the past, to learn from: one row per case. `id`, `day`, `kind`, `minutes` (how long it took), `harm_per_day` (how much waiting hurts,
from 0 to 1, set by clinicians), and optional `group`. The list to order has the same columns without `minutes`, plus `waited` in days.
It learns how long each kind of case takes, overruns included. Then it finds the plan that does the least harm from waiting within the hours
you have. Nobody can wait for ever, however low their score.

**It has to beat:** longest wait first.

Code: [`scaffold.py`](scaffold.py), about 87 lines. Example: [`example/config.json`](example/config.json), [report](example/report.md).

## Stronger engines to put inside

| Project | What it adds | Licence |
| :--- | :--- | :--- |
| [or-tools](https://github.com/google/or-tools) | The solver airlines and delivery firms use | Any use, with credit |
| [Ciw](https://github.com/CiwPython/Ciw) | Tries a new rota on a pretend hospital first | Any use, with credit |
| [patientflow](https://github.com/UCL-CORU/patientflow) | Predicts beds needed in the next hours, built with a London hospital | Any use, with credit |
| [timefold-solver](https://github.com/TimefoldAI/timefold-solver) | Staff rotas within the rules | Any use, with credit |
| [matching](https://github.com/daffidwilde/matching) | Fair matching, from kidney exchange and school places | Any use, with credit |

We haven't run these. Keep the same `fit`, `test` and `decide`, and the screen and report follow.

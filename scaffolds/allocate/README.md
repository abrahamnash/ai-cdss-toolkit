# Beds and waiting lists

[All eleven](../README.md) · **The code: `allocate`** · [What it is built from](../../library/by-task/allocate.md)

**Who goes next, and who gets the bed?** It fits 324 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#allocate).

## In the clinic

Operating room office. 6:45 am. The surgeon and the head nurse of the day. Today's operating list is open. Who goes to the operating room next?

[**Try it**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/allocate/example/). Made-up people, never for patient care. Or make your own copy:

```bash
python -m cdss new --scaffold allocate --question "Who goes to the operating room next?" --facts "first fact; second fact" --options "first option / second option"
```

## How it works

Table of the past, to learn from: one row per case. `id`, `day`, `kind`, `minutes` (how long it took), `harm_per_day` (how much waiting hurts,
from 0 to 1, set by clinicians), and optional `group`. The list to order has the same columns without `minutes`, plus `waited` in days.
It learns how long each kind of case takes, overruns included. Then it finds the plan that does the least harm from waiting within the hours
you have. Nobody can wait for ever, however low their score. Anyone whose harm is at or above `must_go`, or who has reached the longest wait, is
placed before everyone else. If even they don't fit, it says so first and asks for more room. Emergencies never belong on this list.

**It has to beat:** longest wait first.

**What a person decides, and the model can't change:** `must_go` in [`example/config.json`](example/config.json).

Code: [`scaffold.py`](scaffold.py), about 93 lines. Example: [settings](example/config.json), [report](example/report.md).

## The code, research and data behind it

[**Everything for this task**](../../library/by-task/allocate.md): what runs in our code today, what shaped it, open data to train on, and what is missing.

**Worth adding.** We found these and haven't run them. Each could go inside this tool:

| Project | What it adds | Can I build on it? |
| :--- | :--- | :--- |
| [or-tools](https://github.com/google/or-tools) | The solver airlines and delivery firms use | Any use, with credit |
| [Ciw](https://github.com/CiwPython/Ciw) | Tries a new rota on a pretend hospital first | Any use, with credit |
| [patientflow](https://github.com/UCL-CORU/patientflow) | Predicts beds needed in the next hours, built with a London hospital | Any use, with credit |

Keep the same `fit`, `test` and `decide`, and the screen and report follow.

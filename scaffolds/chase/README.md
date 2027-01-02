# Follow-up

[All eleven](../README.md) · **The code: `chase`** · [What it is built from](../../library/by-task/chase.md)

**Who follows this up, and has it been lost?** It fits 144 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#chase).

## In the clinic

Medical ward office. Monday, 4:45 pm. The ward doctor and the ward clerk. The list of results still waiting for people who went home is open. Who acts on test results still pending at discharge?

[**Try it**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/chase/example/). Made-up people, never for patient care. Or make your own copy:

```bash
python -m cdss new medica-053
```

## How it works

Table of the past: one row per thing that was sent: a blood test, a scan, a referral, a message. `id`, `kind`, `sent` (days), `done` (days, blank
if it hasn't come back), `harm_if_lost` (0 to 1, set by clinicians), and optional `until` (the last day anyone looked; if it is missing, the last day in the table). Open items have the same columns without `done`, plus `owner`.
Something sent last week isn't lost just because it is still open. So it only learns from, and is only tested on, items that were watched for
`lost_after` days or more. Some things are slow and some are lost. It learns how long each kind usually takes and how often it vanishes, then works out which open ones
are probably lost. Every item always has one named owner. If the owner is away or silent, it moves up. `latest_day` is a limit that people set for
each kind: past that day it is chased, whatever the model thinks.

**It has to beat:** one waiting time for everything.

**What a person decides, and the model can't change:** `latest_day` in [`example/config.json`](example/config.json).

Code: [`scaffold.py`](scaffold.py), about 55 lines. Example: [settings](example/config.json), [report](example/report.md).

## The code, research and data behind it

[**Everything for this task**](../../library/by-task/chase.md): what runs in our code today, what shaped it, open data to train on, and what is missing.

**Worth adding.** We found these and haven't run them. Each could go inside this tool:

| Project | What it adds | Can I build on it? |
| :--- | :--- | :--- |
| [pm4py](https://github.com/process-intelligence-solutions/pm4py) | Redraws the real path of care from time stamps | Any use, but share your changes |
| [temporal](https://github.com/temporalio/temporal) | Makes sure every step happens, and follows up if not | Any use, with credit |
| [lifelines](https://github.com/CamDavidsonPilon/lifelines) | How long things take, when some never come back | Any use, with credit |

Keep the same `fit`, `test` and `decide`, and the screen and report follow.

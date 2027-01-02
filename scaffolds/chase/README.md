# Follow-up

The `chase` scaffold

[← All scaffolds](../README.md)

**Who follows this up, and has it been lost?** It fits 144 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#chase).

[**Try it: Who acts on test results still pending at discharge?**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/chase/example/) Made-up people.

```bash
python -m cdss new --scaffold chase --question "Who acts on test results still pending at discharge?" --facts "first fact; second fact; third fact" --options "first option / second option" --folder my-tool
```

## How it works

Table of the past: one row per thing that was sent: a blood test, a scan, a referral, a message. `id`, `kind`, `sent` (days), `done` (days, blank
if it never came back), `harm_if_lost` (0 to 1, set by clinicians). Open items have the same columns without `done`, plus `owner`.
Some things are slow and some are lost. It learns how long each kind usually takes and how often it vanishes, then works out which open ones
are probably lost. Every item always has one named owner. If the owner is away or silent, it moves up.

**It has to beat:** one waiting time for everything.

Code: [`scaffold.py`](scaffold.py), about 42 lines. Example: [`example/config.json`](example/config.json), [report](example/report.md).

## Stronger engines to put inside

| Project | What it adds | Licence |
| :--- | :--- | :--- |
| [pm4py](https://github.com/process-intelligence-solutions/pm4py) | Redraws the real path of care from time stamps | Any use, but share your changes |
| [temporal](https://github.com/temporalio/temporal) | Makes sure every step happens, and follows up if not | Any use, with credit |
| [lifelines](https://github.com/CamDavidsonPilon/lifelines) | How long things take, when some never come back | Any use, with credit |

We haven't run these. Keep the same `fit`, `test` and `decide`, and the screen and report follow.

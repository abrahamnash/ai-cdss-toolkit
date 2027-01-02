# Getting worse

The `watch` scaffold

[← All scaffolds](../README.md)

**Is it time to call for help?** It fits 155 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#watch).

[**Try it: Call the rapid response team for a ward patient whose risk score is rising?**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/watch/example/) Made-up people.

```bash
python -m cdss new --scaffold watch --question "Call the rapid response team for a ward patient whose risk score is rising?" --facts "first fact; second fact; third fact" --options "first option / second option" --folder my-tool
```

## How it works

Table: one row per person per hour. `id`, `when` (hours), the facts, and `event` (1 in the hour the bad thing happened).
It looks at the latest value, where it is heading and how jumpy it is. The alarm line is set by how many false alarms your staff can bear, not
by a formula. After an alarm it stays quiet for a while. Every alarm has an owner and a deadline: if nobody answers, it moves up.

**It has to beat:** one limit on one vital sign.

Code: [`scaffold.py`](scaffold.py), about 88 lines. Example: [`example/config.json`](example/config.json), [report](example/report.md).

## On real people

Is it time to refer this person with liver disease for a transplant? 312 people over up to 14 years ([data](https://github.com/vincentarelbundock/Rdatasets), from Murtaugh and colleagues 1994).

| Measure | This tool | Rival | |
| :--- | ---: | ---: | :--- |
| Caught in time: share of events with an alarm in the 730 days before | 0.82 | 0.79 | one limit on bilirubin, with as many false alarms |
| Warning: typical days of warning | 179.5 |  |  |
| False alarms: per person per year | 0.09 |  |  |

| Gate | | Found |
| :--- | :---: | :--- |
| At least 30 events to test on? | ✅ | 33 |
| No more false alarms than staff agreed to bear? | ✅ | 0.09 per person per year. The limit is 0.1 |
| Catches more than one simple limit? | ❌ | 3 more per 100 events (95% range -6 to 12) |
| Is there time to act? | ❌ | 180 days of warning, typically |
| Does every alarm have an owner? | ✅ | the liver clinic (7 days) then the transplant center |

Old teaching data. It shows whether the code finds what is already known, not that a tool is ready.

## Stronger engines to put inside

| Project | What it adds | Licence |
| :--- | :--- | :--- |
| [cyclops](https://github.com/VectorInstitute/cyclops) | Watches a clinical model after launch | Read the licence |
| [evidently](https://github.com/evidentlyai/evidently) | Warns when today's patients look different | Any use, with credit |
| [mimic-code](https://github.com/MIT-LCP/mimic-code) | Ready-made definitions for intensive care, such as sepsis | Any use, with credit |
| [pyod](https://github.com/yzhao062/pyod) | Flags what doesn't fit the pattern | Any use, with credit |

We haven't run these. Keep the same `fit`, `test` and `decide`, and the screen and report follow.

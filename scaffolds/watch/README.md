# Getting worse

[All eleven](../README.md) · **The code: `watch`** · [What it is built from](../../library/by-task/watch.md)

**Is it time to call for help?** It fits 155 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#watch).

## In the clinic

Surgical ward. 3:20 am. The night nurse. The observations chart is open. A new set has just been saved. Call the rapid response team for a ward patient whose risk score is rising?

[**Try it**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/watch/example/). Made-up people, never for patient care. Or make your own copy:

```bash
python -m cdss new medica-056
```

## How it works

Table: one row per person per hour. `id`, `when` (hours), the facts, and `event` (1 in the hour the bad thing happened).
It looks at the latest value, where it is heading and how jumpy it is. The alarm line is set by how many false alarms your staff can bear, not
by a formula. Every alarm has an owner and a deadline: if nobody answers, it moves up. After an answered alarm it stays quiet for a while.
There is a second, higher line, `urgent_above`, and a list of readings in `urgent_if` that are an emergency by themselves. Past either one, the
call goes straight to the last name on the ladder, now, and it never goes quiet.

**It has to beat:** one limit on one vital sign.

**What a person decides, and the model can't change:** `urgent_if` in [`example/config.json`](example/config.json).

Code: [`scaffold.py`](scaffold.py), about 97 lines. Example: [settings](example/config.json), [report](example/report.md).

## On real people

Is it time to refer this person with liver disease for a transplant? 312 people over up to 14 years ([data](https://github.com/vincentarelbundock/Rdatasets), from Murtaugh and colleagues 1994).

| Measure | This tool | Compared with |
| :--- | ---: | :--- |
| **Caught in time.** Of every 100 people who had death or transplant, it warned about 82 in the 730 days before. | 82 in 100 | One limit on bilirubin, with as many false alarms: 79 in 100 |
| **Warning.** When it does warn, staff usually have about 180 days to act. | 179.5 days |  |
| **False alarms.** That is about 9 false alarms a year for every 100 people watched. | 0.09 a year |  |

| Test it must pass | | Found |
| :--- | :---: | :--- |
| At least 30 events to test on? | ✅ | 33 |
| No more false alarms than staff agreed to bear? | ✅ | 0.09 per person per year. The limit is 0.1 |
| Catches more than one simple limit? | ❌ | 3 more per 100 events (95% range -6 to 12) |
| Is there time to act? | ❌ | 180 days of warning, typically |
| Does every alarm have an owner? | ✅ | the liver clinic (7 days) then the transplant center |

Old teaching data. It shows whether the code finds what is already known. It doesn't show that a tool is ready.

## The code, research and data behind it

[**Everything for this task**](../../library/by-task/watch.md): what runs in our code today, what shaped it, open data to train on, and what is missing.

**Worth adding.** We found these and haven't run them. Each could go inside this tool:

| Project | What it adds | Can I build on it? |
| :--- | :--- | :--- |
| [cyclops](https://github.com/VectorInstitute/cyclops) | Watches a clinical model after launch | Research only |
| [evidently](https://github.com/evidentlyai/evidently) | Warns when today's patients look different | Any use, with credit |
| [mimic-code](https://github.com/MIT-LCP/mimic-code) | Ready-made definitions for intensive care, such as sepsis | Any use, with credit |

Keep the same `fit`, `test` and `decide`, and the screen and report follow.

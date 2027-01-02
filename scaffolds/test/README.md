# Investigation

The `test` scaffold

[← All scaffolds](../README.md)

**Would one more test change the plan?** It fits 1,390 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#test).

[**Try it: Use D-dimer, go straight to CT angiography, or do neither when a lung clot is possible?**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/test/example/) Made-up people.

```bash
python -m cdss new --scaffold test --question "Use D-dimer, go straight to CT angiography, or do neither when a lung clot is possible?" --facts "first fact; second fact; third fact" --options "first option / second option" --folder my-tool
```

## How it works

Table: one row per person. The facts, one column per test result (named in `tests`), and `outcome` (1 they had it, 0 they didn't).
For each test it imagines the results this person might get, taken from real people with a similar chance. If no likely result would change
what you do, the test isn't worth it. It picks one test at a time, and says when to stop.

**It has to beat:** every test for everyone, and none.

Code: [`scaffold.py`](scaffold.py), about 66 lines. Example: [`example/config.json`](example/config.json), [report](example/report.md).

## On real people

Is an exercise test worth doing for chest pain? 918 people from five older datasets ([data](https://github.com/vincentarelbundock/Rdatasets), from Detrano and colleagues 1989, and others).

| Measure | This tool | Rival | |
| :--- | ---: | ---: | :--- |
| Tests per person: how many it asks for | 0.35 | 2 | every test for everyone |
| Good done: right treatment, minus harm and the cost of testing, per 100 people | 37.8 | 35.57 | every test for everyone |

| Gate | | Found |
| :--- | :---: | :--- |
| At least 100 people had the condition? | ✅ | 247 in the training set |
| At least as good as testing everyone for everything? | ✅ | +2.2 per 100 people (95% range +0.3 to +4.5) |
| Better than no tests at all? | ✅ | +4.2 per 100 people (95% range +1.1 to +7.0) |
| Does testing less miss many more people? | ✅ | It misses 11% of people with it. Every test for everyone misses 15% |

Old teaching data. It shows whether the code finds what is already known, not that a tool is ready.

## Stronger engines to put inside

| Project | What it adds | Licence |
| :--- | :--- | :--- |
| [SEFA](https://github.com/a-norcliffe/SEFA) | Newest open method for picking the next fact to buy | Any use, with credit |
| [DiagGym](https://github.com/MAGIC-AI4Med/DiagGym) | A pretend clinic where a model orders tests and learns | Read the licence |
| [pyro](https://github.com/pyro-ppl/pyro) | Designs the most useful next measurement | Any use, with credit |
| [catsim](https://github.com/douglasrizzo/catsim) | Adaptive exams: the next question depends on the last answer | Any use, with credit |

We haven't run these. Keep the same `fit`, `test` and `decide`, and the screen and report follow.

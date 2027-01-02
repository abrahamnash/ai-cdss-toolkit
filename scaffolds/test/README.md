# Investigation

[All eleven](../README.md) · **The code: `test`** · [What it is built from](../../library/by-task/test.md)

**Would one more test change the plan?** It fits 1,390 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#test).

## In the clinic

Emergency department. 9:40 pm. The emergency doctor. The order screen for blood tests and scans is open. Use D-dimer, go straight to CT angiography, or do neither when a lung clot is possible?

[**Try it**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/test/example/). Made-up people, never for patient care. Or make your own copy:

```bash
python -m cdss new emerge-092
```

## How it works

Table: one row per person. The facts, one column per test result (named in `tests`), and `outcome` (1 they had it, 0 they didn't).
For each test it imagines the results this person might get, taken from real people with a similar chance. If no likely result would change
what you do, the test isn't worth it. It picks one test at a time, and says when to stop. `steps_ahead: 2` also counts what a test saves you
later, such as a blood test that spares most people a scan. In `never_if`, rule out a test by its name, or "stop" to forbid stopping here.

**It has to beat:** every test for everyone, and none.

**What a person decides, and the model can't change:** `never_if` in [`example/config.json`](example/config.json).

Code: [`scaffold.py`](scaffold.py), about 83 lines. Example: [settings](example/config.json), [report](example/report.md).

## On real people

Is an exercise test worth doing for chest pain? 918 people from five older datasets ([data](https://github.com/vincentarelbundock/Rdatasets), from Detrano and colleagues 1989, and others).

| Measure | This tool | Compared with |
| :--- | ---: | :--- |
| **Tests per person.** It asks for about 0.4 tests for each person. | 0.35 tests | Every test for everyone: 2 tests |
| **Good done.** For every 100 people, it does as much good as treating 38 sick people correctly, after taking away the harm of needless treatment and testing. | 37.8 per 100 | Every test for everyone: 35.57 per 100 |

| Test it must pass | | Found |
| :--- | :---: | :--- |
| At least 100 people had the condition? | ✅ | 247 in the training set |
| At least as good as testing everyone for everything? | ✅ | +2.2 per 100 people (95% range +0.3 to +4.5) |
| Better than no tests at all? | ✅ | +4.2 per 100 people (95% range +1.1 to +7.0) |
| Does testing less miss many more people? | ✅ | It misses 11% of people with it. Every test for everyone misses 15% |

Old teaching data. It shows whether the code finds what is already known. It doesn't show that a tool is ready.

## The code, research and data behind it

[**Everything for this task**](../../library/by-task/test.md): what runs in our code today, what shaped it, open data to train on, and what is missing.

**Worth adding.** We found these and haven't run them. Each could go inside this tool:

| Project | What it adds | Can I build on it? |
| :--- | :--- | :--- |
| [SEFA](https://github.com/a-norcliffe/SEFA) | Newest open method for picking the next fact to buy | Any use, with credit |
| [DiagGym](https://github.com/MAGIC-AI4Med/DiagGym) | A pretend clinic where a model orders tests and learns | Read the licence |
| [pyro](https://github.com/pyro-ppl/pyro) | Designs the most useful next measurement | Any use, with credit |

Keep the same `fit`, `test` and `decide`, and the screen and report follow.

# Treatment, or place of care

The `choose` scaffold

[← All scaffolds](../README.md)

**This or that?** It fits 5,805 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#choose).

[**Try it: Restore rhythm early or only slow the rate when recent atrial fibrillation causes few symptoms?**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/choose/example/) Made-up people.

```bash
python -m cdss new --scaffold choose --question "Restore rhythm early or only slow the rate when recent atrial fibrillation causes few symptoms?" --facts "first fact; second fact; third fact" --options "first option / second option" --folder my-tool
```

## How it works

Table: one row per person. The facts, `action` (which option they got), and `outcome` (1 the bad thing happened, 0 it didn't).
It asks two questions in order. Which option is better on average? And does the best option truly differ between people? Usually it doesn't,
or the data can't show it. Then everyone gets the same advice, and the tool says so.

**It has to beat:** the same option for everyone.

Code: [`scaffold.py`](scaffold.py), about 52 lines. Example: [`example/config.json`](example/config.json), [report](example/report.md).

## On real people

Which treatment after surgery for stage II or III colon cancer? 915 people in a randomized trial ([data](https://github.com/vincentarelbundock/Rdatasets), from Moertel and colleagues 1990).

| Measure | This tool | Rival | |
| :--- | ---: | ---: | :--- |
| If everyone got it: chance of cancer returning or death within five years if everyone got the best one: levamisole with fluorouracil | 0.42 | 0.55 | levamisole, the next best |
| Choosing person by person: cases of cancer returning or death within five years avoided per 100 people, compared with the same for all | -0.91 |  |  |

| Gate | | Found |
| :--- | :---: | :--- |
| Enough people on every option? | ❌ | Watch: 85, Levamisole: 93, Levamisole with fluorouracil: 96 |
| Could anyone have got either option? | ✅ | Yes, every kind of person got each one sometimes |
| Does the best option beat the next best? | ❌ | Levamisole with fluorouracil against levamisole: 12.5 fewer per 100 people (95% range 4.3 more to 26.0 fewer) |

Old teaching data. It shows whether the code finds what is already known, not that a tool is ready.

## Stronger engines to put inside

| Project | What it adds | Licence |
| :--- | :--- | :--- |
| [EconML](https://github.com/py-why/EconML) | The strongest open engine for who benefits from what | Read the licence |
| [dowhy](https://github.com/py-why/dowhy) | Makes you write down your assumptions, then tries to break them | Any use, with credit |
| [grf](https://github.com/grf-labs/grf) | Causal forests, with honest ranges | Any use, but share your changes |
| [auton-survival](https://github.com/autonlab/auton-survival) | The same question when the outcome is time | Any use, with credit |
| [SCIGAN](https://github.com/ioanabica/SCIGAN) | From the Cambridge groups: effects of a dose, not only yes or no | Any use, with credit |

We haven't run these. Keep the same `fit`, `test` and `decide`, and the screen and report follow.

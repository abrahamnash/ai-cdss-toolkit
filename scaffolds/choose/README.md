# Treatment

[All eleven](../README.md) · **The code: `choose`** · [What it is built from](../../library/by-task/choose.md)

**This or that?** It fits 5,805 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#choose).

## In the clinic

Heart clinic. Tuesday, 10:20 am. The cardiologist, with the patient in the room. The visit note and the ECG are open. Restore rhythm early or only slow the rate when recent atrial fibrillation causes few symptoms?

[**Try it**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/choose/example/). Made-up people, never for patient care. Or make your own copy:

```bash
python -m cdss new cardio-176
```

## How it works

Table: one row per person. The facts, `action` (which option they got), and `outcome` (1 the bad thing happened, 0 it didn't).
It asks two questions in order. Which option is better on average? And does the best option truly differ between people? Usually it doesn't,
or the data can't show it. Then everyone gets the same advice, and the tool says so. A safety rule in `never_if` takes an option off the table,
whatever the model says.

**It has to beat:** the same option for everyone.

**What a person decides, and the model can't change:** `never_if` in [`example/config.json`](example/config.json).

Code: [`scaffold.py`](scaffold.py), about 71 lines. Example: [settings](example/config.json), [report](example/report.md).

## On real people

Which treatment after surgery for stage II or III colon cancer? 915 people in a randomized trial ([data](https://github.com/vincentarelbundock/Rdatasets), from Moertel and colleagues 1990).

| Measure | This tool | Compared with |
| :--- | ---: | :--- |
| **If everyone got the best one.** If 100 people all got this option (levamisole with fluorouracil), about 42 would have cancer returning or death within five years. | 42 in 100 | If everyone got the next best, levamisole: 55 in 100 |
| **Choosing person by person.** Choosing for each person, in place of the same for all, adds about 0.9 cases of cancer returning or death within five years for every 100 people. | -0.91 per 100 |  |

| Test it must pass | | Found |
| :--- | :---: | :--- |
| Enough people on every option? | ❌ | Watch: 85, Levamisole: 93, Levamisole with fluorouracil: 96 |
| Could anyone have got either option? | ✅ | Yes, every kind of person got each one sometimes |
| Does the best option beat the next best? | ❌ | Levamisole with fluorouracil against levamisole: 12.5 fewer per 100 people (95% range 4.3 more to 26.0 fewer) |

Old teaching data. It shows whether the code finds what is already known. It doesn't show that a tool is ready.

## The code, research and data behind it

[**Everything for this task**](../../library/by-task/choose.md): what runs in our code today, what shaped it, open data to train on, and what is missing.

**Worth adding.** We found these and haven't run them. Each could go inside this tool:

| Project | What it adds | Can I build on it? |
| :--- | :--- | :--- |
| [EconML](https://github.com/py-why/EconML) | The strongest open engine for who benefits from what | Read the licence |
| [dowhy](https://github.com/py-why/dowhy) | Makes you write down your assumptions, then tries to break them | Any use, with credit |
| [grf](https://github.com/grf-labs/grf) | Causal forests, with honest ranges | Any use, but share your changes |

Keep the same `fit`, `test` and `decide`, and the screen and report follow.

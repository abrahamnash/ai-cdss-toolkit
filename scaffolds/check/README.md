# Safety and eligibility

[All eleven](../README.md) · **The code: `check`** · [What it is built from](../../library/by-task/check.md)

**Is it safe, and do they qualify?** It fits 631 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#check).

## In the clinic

Heart procedure room. 7:30 am, two hours before the procedure. The nurse doing the checklist. The procedure checklist is open beside the medication history. Go ahead with planned cardioversion when anticoagulant doses were missed?

[**Try it**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/check/example/). Made-up people, never for patient care. Or make your own copy:

```bash
python -m cdss new cardio-413
```

## How it works

No machine learning. Rules a clinician can read, one per line in config.json:

    {"name": "Blood thinner", "if": "hours since last dose < 48", "then": "stop", "because": "Bleeding risk", "source": "where it came from"}

`then` is stop, ask or go. Before any patient, the rules themselves are checked: does any pair contradict, can each one ever fire, and is there
a person they say nothing about? A blank fact is never read as "no". Table, to test on: the facts, and `unsafe` (1 a reviewer would have stopped it).

**It has to beat:** a reviewer.

**What a person decides, and the model can't change:** `rules` in [`example/config.json`](example/config.json).

Code: [`scaffold.py`](scaffold.py), about 56 lines. Example: [settings](example/config.json), [report](example/report.md).

## The code, research and data behind it

[**Everything for this task**](../../library/by-task/check.md): what runs in our code today, what shaped it, open data to train on, and what is missing.

**Worth adding.** We found these and haven't run them. Each could go inside this tool:

| Project | What it adds | Can I build on it? |
| :--- | :--- | :--- |
| [clinical_quality_language](https://github.com/cqframework/clinical_quality_language) | The health standard for writing rules | Any use, with credit |
| [z3](https://github.com/Z3Prover/z3) | Proves that two rules never contradict | Read the licence |
| [catala](https://github.com/CatalaLang/catala) | Law written so that a judge and a computer read the same text | Any use, with credit |

Keep the same `fit`, `test` and `decide`, and the screen and report follow.

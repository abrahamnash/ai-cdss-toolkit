# Safety and eligibility

The `check` scaffold

[← All scaffolds](../README.md)

**Is it safe, and do they qualify?** It fits 631 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#check).

[**Try it: Go ahead with planned cardioversion when anticoagulant doses were missed?**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/check/example/) Made-up people.

```bash
python -m cdss new --scaffold check --question "Go ahead with planned cardioversion when anticoagulant doses were missed?" --facts "first fact; second fact; third fact" --options "first option / second option" --folder my-tool
```

## How it works

No machine learning. Rules a clinician can read, one per line in config.json:

    {"name": "Blood thinner", "if": "hours since last dose < 48", "then": "stop", "because": "Bleeding risk", "source": "where it came from"}
`then` is stop, ask or go. Before any patient, the rules themselves are checked: does any pair contradict, can each one ever fire, and is there
a person they say nothing about? A blank fact is never read as "no". Table, to test on: the facts, and `unsafe` (1 a reviewer would have stopped it).

**It has to beat:** a reviewer.

Code: [`scaffold.py`](scaffold.py), about 64 lines. Example: [`example/config.json`](example/config.json), [report](example/report.md).

## Stronger engines to put inside

| Project | What it adds | Licence |
| :--- | :--- | :--- |
| [clinical_quality_language](https://github.com/cqframework/clinical_quality_language) | The health standard for writing rules | Any use, with credit |
| [z3](https://github.com/Z3Prover/z3) | Proves that two rules never contradict | Read the licence |
| [catala](https://github.com/CatalaLang/catala) | Law written so that a judge and a computer read the same text | Any use, with credit |
| [clinical_trial_patient_matching](https://github.com/som-shahlab/clinical_trial_patient_matching) | Checks trial rules against a patient's notes | No licence: ask first |

We haven't run these. Keep the same `fit`, `test` and `decide`, and the screen and report follow.

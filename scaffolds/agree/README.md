# Consent and goals of care

The `agree` scaffold

[← All scaffolds](../README.md)

**What does this person want?** It fits 591 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#agree).

[**Try it: Choose home dialysis or in-center hemodialysis for a patient starting dialysis?**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/agree/example/) Made-up people.

```bash
python -m cdss new --scaffold agree --question "Choose home dialysis or in-center hemodialysis for a patient starting dialysis?" --facts "first fact; second fact; third fact" --options "first option / second option" --folder my-tool
```

## How it works

It never predicts what someone wants from who they are. It asks. A few short choices ("would you rather...") show what they would trade for
what, and it picks each next question to learn the most. Then it lays out the real options in that light. The person can overrule all of it.
Table, for a sensible starting point: past choices. `id`, and for each thing that matters the difference between choice A and B (`d_<name>`),
and `chose_a` (1 or 0). `options` in config.json say what each option brings, from trials.

**It has to beat:** assuming they are like most people.

Code: [`scaffold.py`](scaffold.py), about 71 lines. Example: [`example/config.json`](example/config.json), [report](example/report.md).

## Stronger engines to put inside

| Project | What it adds | Licence |
| :--- | :--- | :--- |
| [biogeme](https://github.com/michelbierlaire/biogeme) | Measures what people would trade for what | Any use, with credit |
| [spa](https://github.com/ustunb/spa) | Combines preferences without hiding disagreement | Any use, with credit |
| [preliz](https://github.com/arviz-devs/preliz) | Turns what an expert believes into numbers | Any use, with credit |

We haven't run these. Keep the same `fit`, `test` and `decide`, and the screen and report follow.

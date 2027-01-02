# Consent and goals of care

[All eleven](../README.md) · **The code: `agree`** · [What it is built from](../../library/by-task/agree.md)

**What does this person want?** It fits 591 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#agree).

## In the clinic

Kidney clinic. Thursday, 3:00 pm, a long visit. The patient, a relative and the kidney nurse. The care plan is open. The screen is turned so the patient can see it. Choose home dialysis or in-center hemodialysis for a patient starting dialysis?

[**Try it**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/agree/example/). Made-up people, never for patient care. Or make your own copy:

```bash
python -m cdss new nephro-054
```

## How it works

It never predicts what someone wants from who they are. It asks. A few short choices ("would you rather...") show what they would trade for
what, and it picks each next question to learn the most. Then it lays out the real options in that light. The person can overrule all of it.
Table, for a sensible starting point: past choices. `id`, and for each thing that matters the difference between choice A and B (`d_<name>`),
and `chose_a` (1 or 0). `options` in config.json say what each option brings, from trials.

**It has to beat:** assuming they are like most people.

Code: [`scaffold.py`](scaffold.py), about 75 lines. Example: [settings](example/config.json), [report](example/report.md).

## The code, research and data behind it

[**Everything for this task**](../../library/by-task/agree.md): what runs in our code today, what shaped it, open data to train on, and what is missing.

**Worth adding.** We found these and haven't run them. Each could go inside this tool:

| Project | What it adds | Can I build on it? |
| :--- | :--- | :--- |
| [biogeme](https://github.com/michelbierlaire/biogeme) | Measures what people would trade for what | Any use, with credit |
| [spa](https://github.com/ustunb/spa) | Combines preferences without hiding disagreement | Any use, with credit |
| [preliz](https://github.com/arviz-devs/preliz) | Turns what an expert believes into numbers | Any use, with credit |

Keep the same `fit`, `test` and `decide`, and the screen and report follow.

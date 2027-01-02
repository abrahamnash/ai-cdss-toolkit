# Three easy ways in

| | What to do | You need |
| --- | --- | --- |
| **1. Add a paper, open project or dataset** | One row in [`library/by-task/sources.csv`](library/by-task/sources.csv) | A link, and ten minutes |
| **2. Correct a decision** | [Say what is wrong](https://github.com/abrahamnash/clinical-decision-atlas/issues/new?template=correct-a-decision.yml), in your own specialty | No code |
| **3. Run a stronger engine** | Put it inside one of the [eleven tools](scaffolds/README.md), and see whether it wins | Python |

## 1. Add what's missing

1. Open the page for your [clinical task](library/by-task/README.md). It says what we looked for and what is missing.
2. Add one row to `sources.csv`. Each page ends with a row to copy.
3. Say how far it got: **Used** (it runs in ours today), **Read** (it shaped a choice we made) or **Worth adding** (found, and not run by us).
4. Run `python library/by-task/build.py`, then open a pull request. If a row has a slip, it names the line.

**How we check it.** We open the link, read the licence, and test that anything marked Used is really called in our code. No licence means we link to it and don't copy it.

## 2. Correct a decision

Give its ID, such as `cardio-176`, what is wrong, and a link to the guidance. You can also [try an example tool](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/) and say what you would never accept on a ward.

## 3. Run a stronger engine

1. Pick a task and one of its projects marked "worth adding".
2. Run it on the same people as ours: `python -m scaffolds.real.run` shows how.
3. Keep it only if it clearly beats the simple model, and its reasons pass the tests in [`cdss/trust.py`](cdss/trust.py).
4. Add a test. `pip install -e ".[test]"`, then `python -m pytest`, must pass.

## Build a tool

```
pip install -e .
python -m cdss find "your problem"
python -m cdss new <id>
```

Keep it in your own repo. This one holds only what is true for every tool. Then add a line to [who is building what](https://github.com/abrahamnash/clinical-decision-atlas/blob/main/community/tools.csv).

## Rules

- No patient data, even if it looks anonymous. Share totals.
- No doses. No copied guideline text: name the document and link to it.
- A missing fact is never read as "no". Keep it visible.
- An AI check is not a clinician's review. Say which one it was.

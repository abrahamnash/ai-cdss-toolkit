# How to join in

| You are | The most useful thing you can do |
| --- | --- |
| **A developer** | Make a tool for one decision, then make one made-up part real. Or put a stronger engine inside a [scaffold](scaffolds/README.md) |
| **A clinician** | [Try a scaffold](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/) and say what is wrong. No code needed |
| **An explainability researcher** | Add a method to [`cdss/xai.py`](cdss/xai.py), or break one that is there |
| **A data person** | Match a decision to a dataset in [`open-data/`](open-data/README.md) |
| **A reader** | Add a paper, or correct one, in [`library/`](library/README.md) |

## Build a tool

```
pip install -e .
python -m cdss find "your problem"
python -m cdss new <id>
```

1. Keep it in **your own repo**. This one holds only the general parts.
2. Follow the six steps in its README. The first is to find a clinician who faces that decision.
3. Add a line to the [list of who is building what](https://github.com/abrahamnash/clinical-decision-atlas/blob/main/community/tools.csv).
4. If you made something general, such as a new ingredient, an explanation method or a check, bring it back here.

## Change the toolkit

- `python -m pytest` must pass. Add a test for what you change.
- **Start simple.** A black box is welcome when it clearly beats the readable model on the same people.
- **Test the explanation, not only the answer.** [`cdss/trust.py`](cdss/trust.py) shows how.
- **"Nobody knows" is never "no".** Keep missing facts visible.
- Say where outside code came from, and its licence. Without a licence, link to it and don't copy it.

## Never

- No patient data, even if it looks anonymous. Share totals.
- No doses.
- No copied guideline text. Name the document and link to it.
- No claim that a kit works on patients until it has been tested on them.
- An AI check is not a clinician's review. Say which one it was.

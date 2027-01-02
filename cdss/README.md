# The engine

The parts inside every tool: models, explanations, and the checks on them. The [scaffolds](../scaffolds/README.md) are built from these. **Start there**, unless you want to change a part.

A tool works in three layers. Swap any part for your own.

| Layer | File | What it holds |
| :--- | :--- | :--- |
| **1. Works it out** | [`ingredients.py`](ingredients.py) | How likely is it now, or by a given date? Is this number heading the wrong way? Is the change real, or noise? `choose_model()` keeps the model you can read, unless a complex one is clearly better |
| | [`facts.py`](facts.py) | Finds a blank, an impossible value, a wrong unit, or a person unlike those it learned from |
| | [`open_tables/`](open_tables/README.md) | How much 123 lab tests swing in one healthy person |
| **2. Shows why** | [`xai.py`](xai.py) | The facts that moved the answer, what would flip it, the rule it follows, and similar patients |
| | [`trust.py`](trust.py) | Tests the explanation itself. Does it add up? Is it steady? |
| **3. Puts it in words** | [`translate.py`](translate.py) | Turns model output into sentences a clinician reads |
| | [`language.py`](language.py), [`check.py`](check.py) | A language model may reword those sentences. Every number is checked, and a slip brings back the fixed sentence |

[`decisions.py`](decisions.py) joins the parts into five worked decisions. See them run:

```bash
python examples/five_decisions.py       # all five, side by side
python examples/engineer_to_doctor.py   # from model output to plain words
python -m cdss kit infect-027           # a teaching kit: three layers, in the smallest code
```

Which paper or project each part comes from: [what every tool is built from](../library/by-task/README.md).

Changing something? Add a test, then run `python -m pytest`.

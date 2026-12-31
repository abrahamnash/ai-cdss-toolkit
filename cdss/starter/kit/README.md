# {question}

**{kind}** Atlas id: `{id}`

> A starting point, not a tool. It runs, and **every number in it is invented**. Research only, never for a real patient.

```
python run.py            # all three layers, for one invented person
python run.py --page     # the same, as a page you can open
python -m pytest         # is it still honest?
```

It needs the [AI-CDSS toolkit](https://github.com/abrahamnash/ai-cdss-toolkit): `pip install -e path/to/ai-cdss-toolkit`.

## What it looks at

{facts}

## What it chooses between

{options}

## Three layers, one file each

| Layer | File | Its job |
| --- | --- | --- |
| **1. Machine learning base** | [`layer1_base.py`](layer1_base.py) | Works out the answer |
| **2. Interpretability and explainability (XAI)** | [`layer2_xai.py`](layer2_xai.py) | Shows why, and tests whether the reasons can be trusted |
| **3. Language** | [`layer3_words.py`](layer3_words.py) | Says it plainly. Every number is checked |

## Make it real, in this order

1. **Ask a clinician if this is the right question.** Change `kit.json` until they say yes.
2. **Write the safety rules.** They outrank every model. Give each one a source.
3. **Set the facts:** real units, usual values, and how each is recorded. See [`data/SHAPE.md`](data/SHAPE.md).
4. **Find data.** Start with the toolkit's `open-data/`. Never put patient data in this folder.
5. **Fit the readable model first.** Keep it unless the black box is clearly better on people neither has seen.
6. **Compare with a simple guess.** If you can't beat it, say so, and let the rules carry the tool.
7. **Test it where it is wrong,** on a second hospital, before anyone sees it.
8. **Fill in `reviewed_by_clinician`.** Only a clinician may.

## Share it

Put it in its own repo, keep this README honest about what is still invented, and add a line to `community/tools.csv` in the [Clinical Decision Atlas](https://github.com/abrahamnash/clinical-decision-atlas), so nobody builds it twice.

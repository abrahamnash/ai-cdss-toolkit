[← All prototypes](../README.md)

# The Right Bed

<a href="https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/right-bed/"><img src="https://abrahamnash.github.io/clinical-decision-atlas/assets/tools/right-bed.svg" width="420" alt="The Right Bed"></a>

**Intensive care, ward or home?** Emergency department, 2:10 am. Pneumonia on the X-ray. The doctor on call has to ask for a bed.

**[Open the tool](https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/right-bed/)** &nbsp;·&nbsp; [Read about it on the site](https://abrahamnash.github.io/clinical-decision-atlas/tools/right-bed/)

> **Research only. No clinician has reviewed it. Never use it for patient care.** Every patient is made up.

## At a glance

| | |
| :--- | :--- |
| **Statistics and rules** | CURB-65; The signs of severe pneumonia; What no score holds |
| **Machine learning** (learns from past patients) | None. No model was trained |
| **Explainable AI** (shows why) | Safety rules, in words; For and against each option; What would change the answer |
| **Language model** (writes in plain words) | None runs. The words are fixed sentences |

## What runs inside

| | What | How |
| :--- | :--- | :--- |
| **1. Works it out** | | |
| Rules | **[CURB-65](https://doi.org/10.1136/thorax.58.5.377)** | Five signs. How likely is death within 30 days? |
| Rules | **[The signs of severe pneumonia](https://doi.org/10.1164/rccm.201908-1581ST)** | Nine signs. Three or more point to intensive care, even when CURB-65 is low |
| Rules | **What no score holds** | Oxygen need, keeping tablets down, someone at home, and what the person wants |
| **2. Shows why** | | |
| Explanation | **Safety rules, in words** | Each rule is one readable line. When one applies, it outranks everything else and says why |
| Explanation | **For and against each option** | Lists the facts that count for and against every choice, not only the one it suggests |
| Explanation | **[What would change the answer](https://arxiv.org/abs/1711.00399)** | Moves one fact at a time to find the nearest value that gives a different answer. The method is called a counterfactual |
| **3. Puts it in words** | | |
| Fixed sentences | **Our own sentences, filled in from the facts** | A check throws out any number that isn't in the record |

**What could make it better:** a model that learns who gets worse in the first day, trained on emergency visits. [The data for it](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/open-data/ten.md#3-the-right-bed).

## The research behind it

- [ATS and IDSA guideline on pneumonia, 2019: the signs of severe pneumonia](https://doi.org/10.1164/rccm.201908-1581ST)
- [CURB-65, tested in three countries, 2003](https://doi.org/10.1136/thorax.58.5.377)
- [How well the severe signs predict intensive care, 2014](https://doi.org/10.1183/09031936.00089513)

## Its limits

- **Not for:** Pneumonia that started in hospital, weak immunity, children, pregnancy, and people who have chosen comfort care only. For the decision to go home, the guideline prefers a longer score (the Pneumonia Severity Index) to the short one used here.
- **Tested on:** Automatic tests on made-up people. No real records.

## Change it

| File | Holds |
| :--- | :--- |
| [`logic.js`](logic.js) | The rules for this one decision, short enough to read aloud |
| [`demo.json`](demo.json) | The made-up people, the facts, the options and the safety rules |

After a change, run `python prototypes/build.py`, then `python -m pytest prototypes`.

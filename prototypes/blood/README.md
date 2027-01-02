[← All prototypes](../README.md)

# Blood or Wait

<a href="https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/blood/"><img src="https://abrahamnash.github.io/clinical-decision-atlas/assets/tools/blood.svg" width="420" alt="Blood or Wait"></a>

**Give blood, or wait?** Medical ward, 8:20 am. The morning count is back, and it has dropped again. The resident is about to order blood.

**[Open the tool](https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/blood/)** &nbsp;·&nbsp; [Read about it on the site](https://abrahamnash.github.io/clinical-decision-atlas/tools/blood/)

> **Research only. No clinician has reviewed it. Never use it for patient care.** Every patient is made up.

## At a glance

| | |
| :--- | :--- |
| **Statistics and rules** | The line for this person; Change or chance?; Signs of bleeding come first |
| **Machine learning** (learns from past patients) | None. No model was trained |
| **Explainable AI** (shows why) | Safety rules, in words; For and against each option; What would change the answer |
| **Language model** (writes in plain words) | None runs. The words are fixed sentences |

## What runs inside

| | What | How |
| :--- | :--- | :--- |
| **1. Works it out** | | |
| Rules | **[The line for this person](https://doi.org/10.1001/jama.2023.12914)** | 7 for most, 8 with heart disease or after bone surgery |
| Statistics | **[Change or chance?](https://doi.org/10.1515/cclm-2019-0658)** | Compares a drop with how far this test moves by itself from day to day |
| Rules | **Signs of bleeding come first** | Bleeding, a fast heart or low pressure outrank any number |
| **2. Shows why** | | |
| Explanation | **Safety rules, in words** | Each rule is one readable line. When one applies, it outranks everything else and says why |
| Explanation | **For and against each option** | Lists the facts that count for and against every choice, not only the one it suggests |
| Explanation | **[What would change the answer](https://arxiv.org/abs/1711.00399)** | Moves one fact at a time to find the nearest value that gives a different answer. The method is called a counterfactual |
| **3. Puts it in words** | | |
| Fixed sentences | **Our own sentences, filled in from the facts** | A check throws out any number that isn't in the record |

**What could make it better:** a forecast of tomorrow's hemoglobin for this person, so fewer repeat tests are needed. [The data for it](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/open-data/ten.md#2-tests-blood-and-scans).

## The research behind it

- [AABB international guideline on red cells, 2023: the lines of 7 and 8](https://doi.org/10.1001/jama.2023.12914)
- [MINT trial, 2023: blood after a heart attack](https://doi.org/10.1056/NEJMoa2307983)
- [How much hemoglobin swings in a healthy person, 2019](https://doi.org/10.1515/cclm-2019-0658)

## Its limits

- **Not for:** Fast bleeding or unstable patients, heart surgery, cancer and blood disorders, brain injury, pregnancy, children, sickle cell disease and people on regular transfusion. Their thresholds differ.
- **Tested on:** Automatic tests on made-up people. No real records.

## Change it

| File | Holds |
| :--- | :--- |
| [`logic.js`](logic.js) | The rules for this one decision, short enough to read aloud |
| [`demo.json`](demo.json) | The made-up people, the facts, the options and the safety rules |

After a change, run `python prototypes/build.py`, then `python -m pytest prototypes`.

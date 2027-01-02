[← All prototypes](../README.md)

# Kidney at 2 am

<a href="https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/kidney-offer/"><img src="https://abrahamnash.github.io/clinical-decision-atlas/assets/tools/kidney-offer.svg" width="420" alt="Kidney at 2 am"></a>

**A kidney is offered. Take it, or wait?** Transplant doctor’s phone, 2:05 am. The organ desk needs an answer by 3 am.

**[Open the tool](https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/kidney-offer/)** &nbsp;·&nbsp; [Read about it on the site](https://abrahamnash.github.io/clinical-decision-atlas/tools/kidney-offer/)

> **Research only. No clinician has reviewed it. Never use it for patient care.** Every patient is made up.

## At a glance

| | |
| :--- | :--- |
| **Statistics and rules** | Two futures, month by month |
| **Machine learning** (learns from past patients) | None. No model was trained |
| **Explainable AI** (shows why) | Safety rules, in words; For and against each option; What would change the answer |
| **Language model** (writes in plain words) | None runs. The words are fixed sentences |

## What runs inside

| | What | How |
| :--- | :--- | :--- |
| **1. Works it out** | | |
| Statistics | **[Two futures, month by month](https://doi.org/10.1111/ajt.12830)** | Follows 100 people like this one for ten years, twice: take this kidney, or wait. Doctors call it a Markov model. Every rate in it is made up |
| **2. Shows why** | | |
| Explanation | **Safety rules, in words** | Each rule is one readable line. When one applies, it outranks everything else and says why |
| Explanation | **For and against each option** | Lists the facts that count for and against every choice, not only the one it suggests |
| Explanation | **[What would change the answer](https://arxiv.org/abs/1711.00399)** | Moves one fact at a time to find the nearest value that gives a different answer. The method is called a counterfactual |
| **3. Puts it in words** | | |
| Fixed sentences | **Our own sentences, filled in from the facts** | A check throws out any number that isn't in the record |

**What could make it better:** real rates from a transplant registry, learned for each kind of patient and donor. [The data for it](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/open-data/ten.md#10-organ-offers).

## The research behind it

- [Higher-score kidneys or waiting: survival in US adults, 2014](https://doi.org/10.1111/ajt.12830)
- [What happened to people whose offers were turned down, 2019](https://doi.org/10.1001/jamanetworkopen.2019.10312)

## Its limits

- **Not for:** Any real offer: every rate in the model is made up. Children, living donors, two-kidney or kidney-with-pancreas offers, and donors with hepatitis C. The donor score is the US one. Canadian programmes allocate in their own way.
- **Tested on:** Automatic tests on made-up people. No real records.

## Change it

| File | Holds |
| :--- | :--- |
| [`logic.js`](logic.js) | The rules for this one decision, short enough to read aloud |
| [`demo.json`](demo.json) | The made-up people, the facts, the options and the safety rules |

After a change, run `python prototypes/build.py`, then `python -m pytest prototypes`.

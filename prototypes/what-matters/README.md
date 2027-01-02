[← All prototypes](../README.md)

# What Matters

<a href="https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/what-matters/"><img src="https://abrahamnash.github.io/clinical-decision-atlas/assets/tools/what-matters.svg" width="420" alt="What Matters"></a>

**Is it time to ask what matters?** Medical ward, 9:10 am, on the round. Here again. Nobody has written down what this person would want.

**[Open the tool](https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/what-matters/)** &nbsp;·&nbsp; [Read about it on the site](https://abrahamnash.github.io/clinical-decision-atlas/tools/what-matters/)

> **Research only. No clinician has reviewed it. Never use it for patient care.** Every patient is made up.

## At a glance

| | |
| :--- | :--- |
| **Statistics and rules** | Is the talk due?; Is today a good day? |
| **Machine learning** (learns from past patients) | None. No model was trained |
| **Explainable AI** (shows why) | Safety rules, in words; For and against each option; What would change the answer |
| **Language model** (writes in plain words) | None runs. The words are fixed sentences |

## What runs inside

| | What | How |
| :--- | :--- | :--- |
| **1. Works it out** | | |
| Rules | **[Is the talk due?](https://doi.org/10.1136/bmjqs-2018-009285)** | One illness that can't be cured, and two signs that things are changing |
| Rules | **Is today a good day?** | Checks for a plan on file, a clear mind, and whether the person said no |
| **2. Shows why** | | |
| Explanation | **Safety rules, in words** | Each rule is one readable line. When one applies, it outranks everything else and says why |
| Explanation | **For and against each option** | Lists the facts that count for and against every choice, not only the one it suggests |
| Explanation | **[What would change the answer](https://arxiv.org/abs/1711.00399)** | Moves one fact at a time to find the nearest value that gives a different answer. The method is called a counterfactual |
| **3. Puts it in words** | | |
| Fixed sentences | **Our own sentences, filled in from the facts** | A check throws out any number that isn't in the record |

**What could make it better:** a model that finds people who were never asked, by reading notes. It should never forecast a date of death to them. [The data for it](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/open-data/ten.md#6-goals-of-care).

## The research behind it

- [Serious illness talks in cancer clinics, a trial, 2019](https://doi.org/10.1001/jamainternmed.2019.0077)
- [A computer prompt to have the talk, a trial, 2023](https://doi.org/10.1001/jamaoncol.2022.6303)
- [Finding inpatients who may need it, two hospitals, 2019](https://doi.org/10.1136/bmjqs-2018-009285)

## Its limits

- **Not for:** Decisions about treatment today. Those need consent from the person, or from whoever decides for them by law. Children. A crisis, where the team at the bedside decides.
- **Tested on:** Automatic tests on made-up people. No real records.

## Change it

| File | Holds |
| :--- | :--- |
| [`logic.js`](logic.js) | The rules for this one decision, short enough to read aloud |
| [`demo.json`](demo.json) | The made-up people, the facts, the options and the safety rules |

After a change, run `python prototypes/build.py`, then `python -m pytest prototypes`.

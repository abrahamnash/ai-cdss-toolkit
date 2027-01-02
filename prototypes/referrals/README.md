[← All prototypes](../README.md)

# The Referral Pile

<a href="https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/referrals/"><img src="https://abrahamnash.github.io/clinical-decision-atlas/assets/tools/referrals.svg" width="420" alt="The Referral Pile"></a>

**Eight letters. Who is seen first?** Stomach and bowel clinic, Monday, 8:30 am. The clinic doctor has ten minutes for the pile, and three same-week places.

**[Open the tool](https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/referrals/)** &nbsp;·&nbsp; [Read about it on the site](https://abrahamnash.github.io/clinical-decision-atlas/tools/referrals/)

> **Research only. No clinician has reviewed it. Never use it for patient care.** Every patient is made up.

## At a glance

| | |
| :--- | :--- |
| **Statistics and rules** | Warning signs, in order; The test nobody did |
| **Machine learning** (learns from past patients) | None. No model was trained |
| **Explainable AI** (shows why) | Safety rules, in words; For and against each option; What would change the answer |
| **Language model** (writes in plain words) | None runs. The words are fixed sentences |

## What runs inside

| | What | How |
| :--- | :--- | :--- |
| **1. Works it out** | | |
| Rules | **[Warning signs, in order](https://doi.org/10.1155/2006/343686)** | Emergency today, same week, this month, or written advice. The first that fits decides |
| Rules | **[The test nobody did](https://doi.org/10.1136/gutjnl-2022-327985)** | Asks for the one test that would settle it, before anyone is moved down |
| **2. Shows why** | | |
| Explanation | **Safety rules, in words** | Each rule is one readable line. When one applies, it outranks everything else and says why |
| Explanation | **For and against each option** | Lists the facts that count for and against every choice, not only the one it suggests |
| Explanation | **[What would change the answer](https://arxiv.org/abs/1711.00399)** | Moves one fact at a time to find the nearest value that gives a different answer. The method is called a counterfactual |
| **3. Puts it in words** | | |
| Fixed sentences | **Our own sentences, filled in from the facts** | A check throws out any number that isn't in the record |

**What could make it better:** a language model to pull these facts from a real letter, and a model checked against what the specialist found. [The data for it](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/open-data/ten.md#9-who-is-seen-first).

## The research behind it

- [Canadian consensus on waiting times for stomach and bowel care, 2006](https://doi.org/10.1155/2006/343686)
- [British joint guideline on the stool blood test, 2022](https://doi.org/10.1136/gutjnl-2022-327985)
- [American guideline on low iron, 2020](https://doi.org/10.1053/j.gastro.2020.06.046)
- [Written advice for older adults in Ontario, 2023](https://doi.org/10.1002/nop2.1476)

## Its limits

- **Not for:** Children, pregnancy, known bowel or liver disease already under a specialist, and screening with no symptoms. The stool blood test threshold is the British one. Each Canadian province sets its own.
- **Tested on:** Automatic tests on made-up people. No real records.

## Change it

| File | Holds |
| :--- | :--- |
| [`logic.js`](logic.js) | The rules for this one decision, short enough to read aloud |
| [`demo.json`](demo.json) | The made-up people, the facts, the options and the safety rules |

After a change, run `python prototypes/build.py`, then `python -m pytest prototypes`.

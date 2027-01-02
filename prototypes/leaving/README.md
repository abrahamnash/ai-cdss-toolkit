[← All prototypes](../README.md)

# Safe Home

<a href="https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/leaving/"><img src="https://abrahamnash.github.io/clinical-decision-atlas/assets/tools/leaving.svg" width="420" alt="Safe Home"></a>

**Leaving tomorrow. Who needs help at home?** Heart and lung ward, 2 pm. Six people go home tomorrow. The discharge nurse has two home visits left this week.

**[Open the tool](https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/leaving/)** &nbsp;·&nbsp; [Read about it on the site](https://abrahamnash.github.io/clinical-decision-atlas/tools/leaving/)

> **Research only. No clinician has reviewed it. Never use it for patient care.** Every patient is made up.

## At a glance

| | |
| :--- | :--- |
| **Statistics and rules** | The HOSPITAL score; Which help fits |
| **Machine learning** (learns from past patients) | None. No model was trained |
| **Explainable AI** (shows why) | Safety rules, in words; For and against each option; What would change the answer |
| **Language model** (writes in plain words) | None runs. The words are fixed sentences |

## What runs inside

| | What | How |
| :--- | :--- | :--- |
| **1. Works it out** | | |
| Statistics | **[The HOSPITAL score](https://doi.org/10.1001/jamainternmed.2015.8462)** | Seven facts, 13 points: the chance of coming back within 30 days. Others worked out the points from past patients |
| Rules | **[Which help fits](https://doi.org/10.1002/ejhf.765)** | A visit, a pharmacist or a call, each tied to what would bring this person back |
| **2. Shows why** | | |
| Explanation | **Safety rules, in words** | Each rule is one readable line. When one applies, it outranks everything else and says why |
| Explanation | **For and against each option** | Lists the facts that count for and against every choice, not only the one it suggests |
| Explanation | **[What would change the answer](https://arxiv.org/abs/1711.00399)** | Moves one fact at a time to find the nearest value that gives a different answer. The method is called a counterfactual |
| **3. Puts it in words** | | |
| Fixed sentences | **Our own sentences, filled in from the facts** | A check throws out any number that isn't in the record |

**What could make it better:** a model of who gains from a visit, not only who is at risk. It needs a trial, or records of what help each person got. [The data for it](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/open-data/ten.md#4-leaving-hospital-safely).

## The research behind it

- [53 trials of help after heart failure, compared, 2017](https://doi.org/10.1002/ejhf.765)
- [HOSPITAL score, tested in nine hospitals, 2016](https://doi.org/10.1001/jamainternmed.2015.8462)
- [Pharmacist trial, Denmark, 2018](https://doi.org/10.1001/jamainternmed.2017.8274)
- [US heart failure guideline, 2022: early follow-up](https://doi.org/10.1161/CIR.0000000000001063)
- [GOLD report on COPD, 2023](https://doi.org/10.1183/13993003.00239-2023)
- [PACT-HF trial, ten Ontario hospitals, 2019: a package with home visits](https://doi.org/10.1001/jama.2019.0710)

## Its limits

- **Not for:** People going to a nursing home or to palliative care, children, and stays for childbirth or mental illness. The return score was tested in adults leaving medical wards.
- **Tested on:** Automatic tests on made-up people. No real records.

## Change it

| File | Holds |
| :--- | :--- |
| [`logic.js`](logic.js) | The rules for this one decision, short enough to read aloud |
| [`demo.json`](demo.json) | The made-up people, the facts, the options and the safety rules |

After a change, run `python prototypes/build.py`, then `python -m pytest prototypes`.

[← All prototypes](../README.md)

# Ward Watch

<a href="https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/ward-watch/"><img src="https://abrahamnash.github.io/clinical-decision-atlas/assets/tools/ward-watch.svg" width="420" alt="Ward Watch"></a>

**Four in the morning. Who first?** Ward 7, 4 am. One doctor, 28 beds. The night readings are in, and eight patients are on the list.

**[Open the tool](https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/ward-watch/)** &nbsp;·&nbsp; [Read about it on the site](https://abrahamnash.github.io/clinical-decision-atlas/tools/ward-watch/)

> **Research only. No clinician has reviewed it. Never use it for patient care.** Every patient is made up.

## At a glance

| | |
| :--- | :--- |
| **Statistics and rules** | An early warning score; Which way it is heading; What the nurse notices |
| **Machine learning** (learns from past patients) | None. No model was trained |
| **Explainable AI** (shows why) | Safety rules, in words; For and against each option; What would change the answer |
| **Language model** (writes in plain words) | None runs. The words are fixed sentences |

## What runs inside

| | What | How |
| :--- | :--- | :--- |
| **1. Works it out** | | |
| Rules | **[An early warning score](https://doi.org/10.1016/j.resuscitation.2012.12.016)** | Seven readings, 0 to 20 points. This is NEWS2, used in many British hospitals |
| Statistics | **Which way it is heading** | Compares tonight's score with the last three |
| Rules | **[What the nurse notices](https://doi.org/10.1038/s41591-025-03609-7)** | Worry counts, and a missing reading is never read as a good one |
| **2. Shows why** | | |
| Explanation | **Safety rules, in words** | Each rule is one readable line. When one applies, it outranks everything else and says why |
| Explanation | **For and against each option** | Lists the facts that count for and against every choice, not only the one it suggests |
| Explanation | **[What would change the answer](https://arxiv.org/abs/1711.00399)** | Moves one fact at a time to find the nearest value that gives a different answer. The method is called a counterfactual |
| **3. Puts it in words** | | |
| Fixed sentences | **Our own sentences, filled in from the facts** | A check throws out any number that isn't in the record |

**What could make it better:** a model that reads the whole night's trend. It must catch more people than the score, for the same number of alarms. [The data for it](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/open-data/ten.md#5-spotting-decline-early).

## The research behind it

- [The early warning score, tested on 35,585 admissions, 2013](https://doi.org/10.1016/j.resuscitation.2012.12.016)
- [Scoring oxygen in COPD, 2019](https://doi.org/10.1136/thoraxjnl-2019-213470)
- [CONCERN trial: what nurses notice, in 74 units, 2025](https://doi.org/10.1038/s41591-025-03609-7)

## Its limits

- **Not for:** Children, pregnancy and spinal cord injury. The score here is the British NEWS2. A hospital that uses another early warning score would put its own in.
- **Tested on:** Automatic tests on made-up people. No real records.

## Change it

| File | Holds |
| :--- | :--- |
| [`logic.js`](logic.js) | The rules for this one decision, short enough to read aloud |
| [`demo.json`](demo.json) | The made-up people, the facts, the options and the safety rules |

After a change, run `python prototypes/build.py`, then `python -m pytest prototypes`.

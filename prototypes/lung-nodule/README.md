[← All prototypes](../README.md)

# Nothing Lost

<a href="https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/lung-nodule/"><img src="https://abrahamnash.github.io/clinical-decision-atlas/assets/tools/lung-nodule.svg" width="420" alt="Nothing Lost"></a>

**The scan saw something. Did anyone act?** Follow-up desk, Monday, 9 am. Five old scans mention a spot on the lung. The tool has read each report, and looked for what happened next.

**[Open the tool](https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/lung-nodule/)** &nbsp;·&nbsp; [Read about it on the site](https://abrahamnash.github.io/clinical-decision-atlas/tools/lung-nodule/)

> **Research only. No clinician has reviewed it. Never use it for patient care.** Every patient is made up.

## At a glance

| | |
| :--- | :--- |
| **Statistics and rules** | Reads the old report; When was the next scan due?; Did anyone act? |
| **Machine learning** (learns from past patients) | None. No model was trained |
| **Explainable AI** (shows why) | Safety rules, in words; For and against each option; What would change the answer |
| **Language model** (writes in plain words) | None runs. The words are fixed sentences |

## What runs inside

| | What | How |
| :--- | :--- | :--- |
| **1. Works it out** | | |
| Rules | **Reads the old report** | Finds the size and kind of the spot by matching words, and keeps the words it came from |
| Rules | **[When was the next scan due?](https://doi.org/10.1148/radiol.2017161659)** | The Fleischner Society's timetable, by size and kind |
| Rules | **Did anyone act?** | Looks for a booking, a later scan, or an older scan that shows no growth |
| **2. Shows why** | | |
| Explanation | **Safety rules, in words** | Each rule is one readable line. When one applies, it outranks everything else and says why |
| Explanation | **For and against each option** | Lists the facts that count for and against every choice, not only the one it suggests |
| Explanation | **[What would change the answer](https://arxiv.org/abs/1711.00399)** | Moves one fact at a time to find the nearest value that gives a different answer. The method is called a counterfactual |
| **3. Puts it in words** | | |
| Fixed sentences | **Our own sentences, filled in from the facts** | A check throws out any number that isn't in the record |

**What could make it better:** a language model to read reports written in any style, checked against a person's reading. [The data for it](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/open-data/ten.md#8-missed-follow-up).

## The research behind it

- [Fleischner Society guideline on lung nodules, 2017](https://doi.org/10.1148/radiol.2017161659)
- [How often nodule follow-up is missed, 2016](https://doi.org/10.1513/AnnalsATS.201511-745OC)

## Its limits

- **Not for:** Nodules found by a lung screening programme, which follow that programme’s own rules. More than one nodule. People under 35, with cancer before or with weak immunity are sent to the lung clinic with no timetable.
- **Tested on:** Automatic tests on made-up people. No real records.

## Change it

| File | Holds |
| :--- | :--- |
| [`logic.js`](logic.js) | The rules for this one decision, short enough to read aloud |
| [`demo.json`](demo.json) | The made-up people, the facts, the options and the safety rules |

After a change, run `python prototypes/build.py`, then `python -m pytest prototypes`.

[← All prototypes](../README.md)

# Keep, Space or Stop

<a href="https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/asthma-injection/"><img src="https://abrahamnash.github.io/clinical-decision-atlas/assets/tools/asthma-injection.svg" width="420" alt="Keep, Space or Stop"></a>

**Well for a year. Keep the injection?** Severe asthma clinic, 10:30 am. A yearly review. The injection is costly and a burden, and it may be what keeps the attacks away.

**[Open the tool](https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/asthma-injection/)** &nbsp;·&nbsp; [Read about it on the site](https://abrahamnash.github.io/clinical-decision-atlas/tools/asthma-injection/)

> **Research only. No clinician has reviewed it. Never use it for patient care.** Every patient is made up.

## At a glance

| | |
| :--- | :--- |
| **Statistics and rules** | Is it working?; Is it safe to space out? |
| **Machine learning** (learns from past patients) | None. No model was trained |
| **Explainable AI** (shows why) | Safety rules, in words; For and against each option; What would change the answer |
| **Language model** (writes in plain words) | None runs. The words are fixed sentences |

## What runs inside

| | What | How |
| :--- | :--- | :--- |
| **1. Works it out** | | |
| Rules | **Is it working?** | Attacks or daily steroid tablets on treatment mean the whole plan needs another look |
| Rules | **[Is it safe to space out?](https://doi.org/10.1183/13993003.00404-2024)** | A year well, light symptoms, inhalers truly taken, and no near-fatal attack |
| **2. Shows why** | | |
| Explanation | **Safety rules, in words** | Each rule is one readable line. When one applies, it outranks everything else and says why |
| Explanation | **For and against each option** | Lists the facts that count for and against every choice, not only the one it suggests |
| Explanation | **[What would change the answer](https://arxiv.org/abs/1711.00399)** | Moves one fact at a time to find the nearest value that gives a different answer. The method is called a counterfactual |
| **3. Puts it in words** | | |
| Fixed sentences | **Our own sentences, filled in from the facts** | A check throws out any number that isn't in the record |

**What could make it better:** a model of who stays well on a longer gap, from pooled trials. The largest here had 73 people. [The data for it](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/open-data/ten.md#7-high-cost-drugs).

## The research behind it

- [OPTIMAL trial: a longer gap between injections, 2024](https://doi.org/10.1183/13993003.00404-2024)
- [COMET trial: stopping after three years or more, 2022](https://doi.org/10.1183/13993003.00396-2021)

## Its limits

- **Not for:** Other asthma injections (omalizumab, dupilumab, tezepelumab), children, pregnancy, and people who take the injection for another illness. A longer gap is outside the schedule these drugs were approved with.
- **Tested on:** Automatic tests on made-up people. No real records.

## Change it

| File | Holds |
| :--- | :--- |
| [`logic.js`](logic.js) | The rules for this one decision, short enough to read aloud |
| [`demo.json`](demo.json) | The made-up people, the facts, the options and the safety rules |

After a change, run `python prototypes/build.py`, then `python -m pytest prototypes`.

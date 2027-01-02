<div align="center">

<!--repos-->
[1. The decisions](https://github.com/abrahamnash/clinical-decision-atlas) &nbsp;→&nbsp; **2. The code** &nbsp;→&nbsp; tools: [Drip to tablet](https://github.com/abrahamnash/iv-to-oral-cdss), [Gaucher bone](https://github.com/abrahamnash/gaucher-cdss)
<!--/repos-->

<a href="https://abrahamnash.github.io/ai-cdss-toolkit/"><img src="assets/hero.svg" alt="AI-CDSS toolkit. From one medical decision to a tool that helps make it." width="100%"></a>

**Open code that turns a medical decision into a tested, explained tool. The doctor decides.**

[![Checks](https://github.com/abrahamnash/ai-cdss-toolkit/actions/workflows/check.yml/badge.svg)](https://github.com/abrahamnash/ai-cdss-toolkit/actions/workflows/check.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-1f6fb8)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-1f6fb8)](pyproject.toml)

[**See it move**](https://abrahamnash.github.io/ai-cdss-toolkit/) &nbsp;·&nbsp; [Scaffolds](scaffolds/README.md) &nbsp;·&nbsp; [The one prompt](prompts/BUILD.md) &nbsp;·&nbsp; [Labs](library/labs/README.md) &nbsp;·&nbsp; [Open data](open-data/README.md) &nbsp;·&nbsp; [Contribute](CONTRIBUTING.md)

| **11** | **12,810** | **1,104** | **7,325** |
| :---: | :---: | :---: | :---: |
| ready-made tools to start from | decisions they fit | open projects from 66 labs | medical datasets |

</div>

> [!NOTE]
> **Research only, never for patient care.** No clinician has reviewed it yet. *AI-CDSS* means AI clinical decision support system: software that helps with one medical decision.

## Build one

```bash
pip install -e .
python -m cdss find "cardioversion"      # search 12,810 decisions
python -m cdss new cardio-003            # make a working tool for one
```

You get a folder with a screen, an honest test report, a study plan and a page for the hospital. It runs on made-up people until you give it your own table.

**Want an AI to do the whole job?** Paste [**the one prompt**](prompts/BUILD.md) into a coding assistant and name a decision. It finds the evidence, builds the tool, tests it, and tells you if it isn't good enough.

## One for each clinical task

Eleven **scaffolds**: ready-made code for diagnosis, investigation, treatment, dose and the rest. Each **learns from your table, tests itself against a simple rival, gives its reasons, and refuses when it should.**

<a href="https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/"><img src="assets/scaffolds.webp" alt="Screens from six tools: restoring heart rhythm or slowing the rate, reading a chest X-ray, filling operating rooms, a patient getting worse on a ward, adjusting insulin, and lost results. All people are made up." width="100%"></a>

| Clinical task | It answers | Scaffold |
| :--- | :--- | :--- |
| **Risk and prognosis** | How likely is it? | [`estimate`](scaffolds/estimate/README.md) |
| **Investigation** | Would one more test change the plan? | [`test`](scaffolds/test/README.md) |
| **Diagnosis** | What does this scan, trace or note show? | [`read`](scaffolds/read/README.md) |
| **Treatment** | Which medicine, operation or place of care? | [`choose`](scaffolds/choose/README.md) |
| **Start, stop or wait** | Today, later, or not at all? | [`time`](scaffolds/time/README.md) |
| **Dose** | How much, and when to adjust? | [`dose`](scaffolds/dose/README.md) |
| **Safety and eligibility** | Is it safe to go ahead? Do they qualify? | [`check`](scaffolds/check/README.md) |
| **Consent and goals of care** | What does this person want? | [`agree`](scaffolds/agree/README.md) |
| **Beds and waiting lists** | Who goes next? | [`allocate`](scaffolds/allocate/README.md) |
| **Getting worse** | Is it time to call for help? | [`watch`](scaffolds/watch/README.md) |
| **Follow-up** | Has this result or referral been lost? | [`chase`](scaffolds/chase/README.md) |

[**Try all eleven**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/)

<img src="assets/actions.webp" alt="Dots, each a medical decision, flow from 42 fields of medicine into clinical tasks: risk, investigation, diagnosis, medicine, surgery, timing, dose, safety, consent, discharge, beds, getting worse and follow-up" width="100%">

### Do they work?

On real patients, in public data: **one of five passed every gate. The other four turned themselves down.** That is the point of the gates. [See the numbers](scaffolds/README.md#what-happened-on-real-people). The other six have only met made-up people.

## How a tool is built

![One layer on screen: tap a fact to take it away and watch the answer change](assets/layers.webp)

| Layer | Its job |
| :--- | :--- |
| **1. Work it out** | Statistics and machine learning. Simple first. A black box has to win its place |
| **2. Show why** | Explainable AI (XAI): the reasons, what would change the answer, and a test of whether the reasons are true |
| **3. Say it plainly** | Fixed sentences, or a language model whose every number is checked |
| **4. Fit the ward** | One screen, and a standard link into hospital records (CDS Hooks) |

```mermaid
flowchart LR
    A["<b>Decision</b><br/>from the Atlas"] --> B["<b>Scaffold</b><br/>the right kind<br/>of code"]
    B --> C["<b>Your data</b><br/>stays on your<br/>computer"]
    C --> D{"<b>Gates</b><br/>better than<br/>today?"}
    D -->|yes| E["<b>Silent test</b><br/>then a<br/>fair trial"]
    D -->|no| F["<b>Not ready</b><br/>and it says why"]
    style A fill:#0b4a94,color:#fff,stroke:#0b4a94
    style B fill:#1f6fb8,color:#fff,stroke:#1f6fb8
    style C fill:#1f6fb8,color:#fff,stroke:#1f6fb8
    style D fill:#1f6fb8,color:#fff,stroke:#1f6fb8
    style E fill:#157a55,color:#fff,stroke:#157a55
    style F fill:#a45b00,color:#fff,stroke:#a45b00
```

## Tools built this way

| Tool | The decision | Stage |
| :--- | :--- | :--- |
| [**Drip to tablet**](https://github.com/abrahamnash/iv-to-oral-cdss) | Who could switch from antibiotics by drip to tablets today? | [Working prototype](https://abrahamnash.github.io/iv-to-oral-cdss/) |
| [**Gaucher bone**](https://github.com/abrahamnash/gaucher-cdss) | Is this bone getting worse on MRI, and what could come next? | [Working prototype](https://abrahamnash.github.io/gaucher-cdss/) |
| [First antibiotic](projects/first-antibiotic/README.md) | Which antibiotic to start with, before the lab knows? | Plan, with open data ready |
| [Surgery scheduling](projects/surgery-scheduling/README.md) | Who goes to the operating room next? | Plan |

## Find your way

| I want to | Go to |
| :--- | :--- |
| **See it, without code** | [The web pages](https://abrahamnash.github.io/ai-cdss-toolkit/) |
| **Start a tool** | [`scaffolds/`](scaffolds/README.md), or let an AI do it with [the one prompt](prompts/BUILD.md) |
| **Find data** | [`open-data/`](open-data/README.md): 7,325 datasets |
| **Find papers, code and labs** | [`library/`](library/README.md): with [66 labs](library/labs/README.md), [hospitals](library/hospitals/README.md) and [who is working on what](library/landscape/README.md) |
| **See what already exists** for a problem | [`matches/`](matches/README.md) |
| **See finished tools** | [`projects/`](projects/README.md) |
| **Change the engine** | [`cdss/`](cdss/README.md), with [worked examples](examples/) |
| **Pick up the work** | [`HANDOFF.md`](HANDOFF.md) |

The decisions live in the [Clinical Decision Atlas](https://github.com/abrahamnash/clinical-decision-atlas).

---

<sub>No patient data here. AI found, wrote and checked almost everything in this repo. MIT licence.</sub>

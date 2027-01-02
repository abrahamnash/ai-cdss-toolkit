# From a moment in the clinic to the code

**We map the decisions physicians make, then build one tool for each kind.** This folder shows, for all eleven kinds, what runs inside the tool, which research it comes from, and what is still missing.

## The idea, and the papers behind it

- **[Intelligent Protocols: Human-AI Collaboration in the Next Era of Clinical Decision Support, Abraham Nash (draft)](https://github.com/abrahamnash/sovereign-health/blob/main/papers/Intelligent-Protocols.pdf).** Care is a scaffold of protocols with decision points. AI does some tasks by itself and works beside people on others. Explanation, language and design sit on top.
- **[Artificial intelligence framework for simulating clinical decision-making, Bennett and Hauser 2013](https://doi.org/10.1016/j.artmed.2012.12.003).** One general method plans, and plans again as new facts arrive in the health record. Its gains came from a simulation, so nobody has shown them in care.
- **[Integrated multimodal artificial intelligence framework for healthcare applications, Soenksen 2022](https://doi.org/10.1038/s41746-022-00689-4).** Tables, signals, text and pictures from one record, joined for 12 tasks. Using them together beat using one kind alone. We found it while writing this page, and [its code](https://github.com/lrsoenksen/HAIM) is open (Apache-2.0).

So every tool here has the same shape. Many sources feed the record: notes, results, scans, traces, orders and devices. The tool runs over it in **three layers**:

1. **Works it out.** Statistics and machine learning.
2. **Shows why.** The facts that moved the answer, and what would change it.
3. **Puts it in words.** Today these are our own fixed sentences. A language model has to earn its place.

A screen sits on top, and the clinician decides. You can swap any layer for your own. Each page below follows one chain:

```mermaid
%%{init: {"flowchart": {"rankSpacing": 16, "padding": 8}}}%%
flowchart LR
  M["A moment<br/>in clinic"] --> D["The<br/>decision"] --> T["Our<br/>tool"] --> C["The code<br/>inside it"] --> R["Research<br/>behind it"] --> A["The<br/>data"] --> G["What is<br/>missing"]
  classDef default fill:transparent,stroke:#8b8b8b
```

## The eleven tasks

In the order a patient meets them.

| Clinical task | A moment in the clinic | Used | Read | Worth adding | Biggest gap |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [**Risk and prognosis**](estimate.md) | Discharge after a COPD flare-up: who needs extra help at home? | 15 | 8 | 14 | Chances that stay true at a second hospital |
| [**Investigation**](test.md) | A possible lung clot in the emergency department: which test first, if any? | 9 | 7 | 13 | Real cases with every test and its order |
| [**Diagnosis**](read.md) | A full reading list: which chest X-ray should be looked at first? | 9 | 7 | 14 | It has only seen made-up pictures |
| [**Treatment**](choose.md) | New atrial fibrillation in clinic: restore the rhythm, or slow the rate? | 13 | 8 | 13 | Open trials that name each person's treatment |
| [**Start, stop or wait**](time.md) | Day three of IV antibiotics on a ward round: switch to tablets today? | 14 | 7 | 12 | No real patients yet, and no open ward data |
| [**Dose**](dose.md) | A week of home sugar readings: raise, hold or lower the insulin? | 8 | 6 | 14 | Many people with repeated doses and levels |
| [**Safety and eligibility**](check.md) | Two missed blood thinner doses before a planned heart shock: go ahead? | 6 | 6 | 12 | Real near misses, and rules a clinician has signed |
| [**Consent and goals of care**](agree.md) | Starting dialysis: at home or at a center? | 7 | 4 | 12 | Real choices by people facing the decision |
| [**Beds and waiting lists**](allocate.md) | A free operating slot at 7:40 am: who can take it? | 7 | 5 | 14 | A real list, with agreed harm scores |
| [**Getting worse**](watch.md) | 4 am, breathing rate climbing: call the team now? | 9 | 6 | 13 | Hourly data from ordinary wards |
| [**Follow-up**](chase.md) | Results still pending at discharge: who will look at them? | 6 | 4 | 9 | Open data on what was sent and never closed |

**Used** means its method or code runs in ours today. **Read** means it shaped a choice we made. **Worth adding** means we found it and haven't run it.

## Find something

| To find | Do this |
| :--- | :--- |
| A paper, project or dataset | Open [`sources.csv`](sources.csv) and type in GitHub's "Search this file" box |
| A decision, such as *blood thinner* | `python -m cdss find "blood thinner"`, or [the Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/) |
| Every kind of tool | `python -m cdss scaffolds` |
| The wider library | [Search the web page](https://abrahamnash.github.io/clinical-decision-atlas/library/) |

## Add something

`sources.csv` is the only file you need to edit. Each row is one source for one task. Then run:

```bash
pip install -e .
python library/by-task/build.py
```

It rewrites the eleven pages, this one and `sources.json`. If a row has a slip, it names the line. The words around the tables are in [`pages.json`](pages.json).

## How far to trust it

311 rows: 103 Used, 68 Read and 140 Worth adding. Some sources serve more than one task. An AI chose and described them. The last column, `checked`, says how each was checked and when. A test runs each tool and confirms that every function named under Used is truly called. Most papers were read as summaries, so open the source before you quote it.

*Research only. No clinician has reviewed it. Never use it for patient care.*

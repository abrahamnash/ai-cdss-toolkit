# Dose

**How much, and when to adjust?**

[All eleven tasks](README.md) · [Every decision of this kind](https://abrahamnash.github.io/clinical-decision-atlas/map/#dose) · [Add something](#add-something)

## In the clinic

- **Diabetes clinic by phone, 10 am.** The nurse has a week of home sugar readings, the insulin record and the kidney result open. [Raise, hold or lower long-acting insulin from this week's home readings?](https://abrahamnash.github.io/clinical-decision-atlas/map/#endocr-283) `endocr-283`
- **Anticoagulation clinic, 3 pm.** The pharmacist has one INR slightly out of range, the last ten results and a new medicine on the list. [Change the warfarin dose for a single INR slightly out of range?](https://abrahamnash.github.io/clinical-decision-atlas/map/#hemato-006) `hemato-006`
- **Ward, 5 pm.** The first drug level is back. The pharmacist has the level, the kidney trend and the infusion times open. [Change the vancomycin dose after the first levels?](https://abrahamnash.github.io/clinical-decision-atlas/map/#medica-031) `medica-031`

## The tool

**In:** What the person was on, what followed each time, and the steps a clinician allows.

**Out:** Keep, go up one step or go down one step, with the chance of being in range or too low. It can only pick from the clinician's list.

```text
  The record                                 Our card
┌───────────────────────────────────────┐  ┌─────────────────────────────────┐
│ DIABETES CLINIC   69 kg   M   made-up │  │ Go up one step, from 5 to 6     │
│                                       │  │                                 │
│ Problems   Type 2 diabetes, 18 years  │  │ Next reading about 6.2          │
│ Kidney     eGFR 77 mL/min             │  │ most likely 5.2 to 7.2          │
│                                       │  │                                 │
│ Fasting glucose, mmol/L   (4.4-7.2)   │  │ In range:  95 in 100            │
│            8.9  8.4  7.9  7.6  H      │  │ Too low:   under 1 in 100       │
│ Insulin    Step 5 of the agreed plan  │  │                                 │
│                                       │  │ A reading far from 6.2 means he │
│ Orders     [ Keep ]  [ Next step ]    │  │ responds in his own way.        │
└───────────────────────────────────────┘  └─────────────────────────────────┘
```

Made-up patient, made-up limits. The numbers come from our example.

[**Try the example**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/dose/example/) · [Read the code](../../scaffolds/dose/scaffold.py) · [What it scored](../../scaffolds/dose/README.md)

## What it is built from

Many sources feed the record. The tool runs over it in three layers, and a screen sits on top.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 24, "rankSpacing": 28}}}%%
flowchart TB
  S["<b>Sources</b><br/>Home readings, drug levels, drug chart"] --> R["<b>The record</b><br/>What was given, and what followed"] --> T
  subgraph T["The tool"]
    direction LR
    A["<b>1 Works it out</b><br/>Mixed models<br/>EM algorithm<br/>Learning one person from a few levels<br/>SciPy<br/>and 1 more"] --> B["<b>2 Shows why</b><br/>Shows the expected reading and its range at each step"] --> C["<b>3 Puts it in words</b><br/>Our own fixed sentences"]
  end
  T --> V["<b>Screen</b><br/>One step at a time, from the agreed plan"] --> D(["<b>Up a step, down a step, or hold?</b><br/>The clinician decides"])
  X["<b>Tests it</b><br/>Bootstrap ranges<br/>Distance from the crowd"] -.-> T
  classDef default fill:transparent,stroke:#8b8b8b
  style T fill:transparent,stroke:#8b8b8b
```

### Used: this runs in our code today

| Layer | Source | What it gives | Where it runs |
| :--- | :--- | :--- | :--- |
| **Data** | [Seizure drug in newborns, Grasela and Donn 1985](https://doi.org/10.1159/000457062) | 59 newborns with drug levels. Our tool failed here: too few people with repeat readings | [`newborn`](../../scaffolds/real/run.py) |
| **1 Works it out** | [Mixed models, Laird and Ware 1982](https://doi.org/10.2307/2529876) | Learns what is typical, and how much people differ from it | [`Tool.fit`](../../scaffolds/dose/scaffold.py) |
|  | [EM algorithm, Dempster 1977](https://doi.org/10.1111/j.2517-6161.1977.tb01600.x) | Goes back and forth between the person and the typical until both settle | [`Tool.fit`](../../scaffolds/dose/scaffold.py) |
|  | [Learning one person from a few levels, Sheiner and Beal 1982](https://doi.org/10.1002/jps.2600711209) | Starts from the typical person, then moves towards this one with each reading. Ours is the straight-line version | [`Tool.person`](../../scaffolds/dose/scaffold.py) |
|  | [SciPy](https://github.com/scipy/scipy) | Turns a guess and its spread into the chance of being in range, or too low | [`Tool.chances`](../../scaffolds/dose/scaffold.py) |
|  | [NumPy](https://github.com/numpy/numpy) | Does all the matrix sums | [`Tool.fit`](../../scaffolds/dose/scaffold.py) |
| **Tests it** | [Bootstrap ranges, Efron 1979](https://doi.org/10.1214/aos/1176344552) | Redraws the people many times to put an honest range on each score | [`bootstrap`](../../scaffolds/core.py) |
|  | [Distance from the crowd, Mahalanobis 1936](https://doi.org/10.1007/s13171-019-00164-5) | Spots a person whose mix of facts is rare, so the tool can warn that it is guessing | [`check_facts`](../../cdss/facts.py) |

## What shaped it

**Read:** these shaped our choices. None of their code is in ours.

| Layer | Source | What we took from it |
| :--- | :--- | :--- |
| **1 Works it out** | [Machine-learned sepsis dosing, Tang 2026](https://doi.org/10.1038/s41746-026-03034-1) | The studies looked back at old records and were never tried live. So we only suggest steps a clinician wrote |
|  | [NOR-DRUM B trial, Syversen 2021](https://doi.org/10.1001/jama.2021.21316) | Planned level checks kept disease under control better. Proof that timing and steps can help |
|  | [TARGET trial, Hagel 2022](https://doi.org/10.1007/s00134-021-06609-6) | More people reached the drug level, and they did no better. A good level is a means to an end |
|  | [Automated tacrolimus dosing, Kuypers 2026](https://doi.org/10.1002/cpt.70090) | Dosing software inside the record hit the target more often than doctors did |
| **Screen** | [Doctors and unsafe doses, Festor 2025](https://doi.org/10.1371/journal.pdig.0000726) | A mock intensive care unit showed how clinicians handle unsafe AI doses. The person is the last safety check |
| **Tests it** | [What dosing software needs, Kantasiripitak 2020](https://doi.org/10.3389/fphar.2020.00620) | Ten products scored by experts. A ready checklist for ours |

## Worth adding

Found, and not run by us yet.

### A stronger engine, or an idea for one

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [posologyr, Brest](https://github.com/levenc/posologyr) | A true drug-level model that learns from a few blood levels, in R | Any use, but share your changes (AGPL-3.0) |
| [mapbayr, Toulouse](https://github.com/FelicienLL/mapbayr) | Works out how one person clears a drug. Can average several models | Any use, but share your changes (GPL-3.0) |
| [mrgsolve](https://github.com/metrumresearchgroup/mrgsolve) | Simulates how a drug rises and falls in the body | Any use, but share your changes (GPL-2.0 or later) |
| [SCIGAN, Bica and van der Schaar](https://github.com/ioanabica/SCIGAN) | Estimates the effect of an amount, and not only yes or no | Any use, with credit (MIT) |
| [GPyTorch](https://github.com/cornellius-gp/gpytorch) | Smooth curves with honest doubt, for when a straight line is wrong | Any use, with credit (MIT) |
| [Drug modelling meets machine learning, Stankevičiūtė with van der Schaar 2023](https://doi.org/10.1007/s40262-023-01310-x) | A map of where each field can help the other | Read it and cite it |

### A way to show reasons, and to say them

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [LoopAlgorithm](https://github.com/LoopKit/LoopAlgorithm) | Draws the forecast behind each insulin change, with hard safety stops | Read the terms first (MIT, with exceptions) |
| [Chart Search AI, OpenMRS](https://github.com/openmrs/openmrs-module-chartsearchai) | Answers a question from the record and shows which entry each claim came from | Read the terms first (MPL-2.0 in its readme) |

### A better test, screen or link to the record

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [mipdtrial, InsightRX](https://github.com/InsightRX/mipdtrial) | Simulates a whole trial of a dosing tool before any patient | Any use, with credit (MIT) |
| [simglucose](https://github.com/jxx123/simglucose) | 30 virtual people with type 1 diabetes to test insulin rules on | Any use, with credit (MIT) |

## Data to train it

**The table must hold:** One row per reading: who, when, what they were on, and the reading that followed. Three or more readings each, from at least 50 people.

| Dataset | What is in it | Can I build on it? |
| :--- | :--- | :--- |
| [Seizure drug in newborns, Grasela and Donn 1985](https://doi.org/10.1159/000457062) **Used** | 59 newborns with drug levels. Our tool failed here: too few people with repeat readings | Any use, but share your changes (GPL-3.0, through Rdatasets) |
| [Hai Phong vancomycin sets](https://zenodo.org/records/19415578) | Doses, drug levels and early kidney harm for one antibiotic. Open today | Any use, with credit (CC BY 4.0) |
| [Shanghai diabetes sets](https://pmc.ncbi.nlm.nih.gov/articles/PMC9849330) | 112 people, with sugar every 15 minutes, meals and insulin | Read the terms first (Paper CC BY 4.0, data licence not seen) |
| [Warfarin dose data (IWPC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2722908) | 5,700 people and the dose each ended on. One dose each, so it can't show a response over time | Read the terms first (Not stated) |
| [PK-DB](https://pmc.ncbi.nlm.nih.gov/articles/PMC7779054) | Drug levels over time from published studies of 10 drugs | Read the terms first (Data licence not stated) |

**What nobody has:** Large open sets with every dose, its exact time and the level that followed. Most hospital data hold the order and miss the time it was given.

[Search all 22,834 datasets](https://abrahamnash.github.io/ai-cdss-toolkit/open-data/catalog/)

## What's missing

Pick one. The sizes are our guesses.

1. **Run it on the Hai Phong vancomycin sets.** About a day.
   - **Look in:** Zenodo, open today, free to use with credit.
   - **Search for:** `vancomycin trough dose dataset Hai Phong`
   - **Good looks like:** Its guess of the next level beats "nothing changes", and nine in ten fall in its range.
   - **How to add it:** A new function in scaffolds/real/run.py.
2. **Put a true drug-level curve inside.** A week or more.
   - **Look in:** posologyr or mapbayr, both in R. Ours draws a straight line.
   - **Search for:** `one compartment model Bayesian forecasting`
   - **Good looks like:** On made-up people with a known curve, it beats the straight line.
   - **How to add it:** A second engine with the same `person` and `ahead`.
3. **Let it read the current step from the record.** About a day.
   - **Look in:** `from_fhir` in scaffolds/project.py reads results only. Ask this tool through the hospital doorway and it stops: it never receives the current step.
   - **Search for:** `FHIR MedicationRequest dosageInstruction`
   - **Good looks like:** The same card comes back from a record as from a table.
   - **How to add it:** scaffolds/project.py, with a test that fails today.
4. **Write one agreed set of steps with a pharmacist.** About a day.
   - **Look in:** A hospital policy you have the right to share.
   - **Search for:** `insulin titration protocol adults`
   - **Good looks like:** Steps, limits and sources, signed off by a person.
   - **How to add it:** `settings` and `biggest_step` in config.json.

## Add something

1. Open [`sources.csv`](https://github.com/abrahamnash/ai-cdss-toolkit/edit/main/library/by-task/sources.csv) and copy this row under the other `dose` rows:

```csv
dose,data,data,Name of the dataset,https://doi.org/10.1234/example,Worth adding,"What is in it, in one plain line",,CC BY 4.0,"Any use, with credit",link opened 2027-01-31
```

2. Run `python library/by-task/build.py`. This page changes.
3. Open a pull request. [How we check it](../../CONTRIBUTING.md).

The columns, in order: `task`, `type`, `layer`, `name`, `link`, `use`, `what_it_gives`, `where_in_our_code`, `licence`, `can_i_build_on_it`, `checked`.

Layers: `data`, `1 works it out`, `2 shows why`, `3 puts it in words`, `screen`, `tests it`. Types: `paper`, `code`, `data`, `standard`, `existing tool`. `Used` needs the file and function in `where_in_our_code`.

---

Next to this: [Start, stop or wait](time.md) · [Safety and eligibility](check.md)

*Research only. No clinician has reviewed it. Never use it for patient care.*

# Getting worse

**Is it time to call for help?**

[All eleven tasks](README.md) · [Every decision of this kind](https://abrahamnash.github.io/clinical-decision-atlas/map/#watch) · [Add something](#add-something)

## In the clinic

- **Medical ward, 4:20 am.** The nurse has the observation chart open. Breathing has gone from 22 to 31 in seven hours and the next round is at 8. [Call the rapid response team for a ward patient whose risk score is rising?](https://abrahamnash.github.io/clinical-decision-atlas/map/#medica-056) `medica-056`
- **Care home, 9 pm.** One nurse for 30 residents. She has today's notes open: he ate nothing and won't get up. [Call the on-call clinician tonight about a resident who has changed, or wait until morning?](https://abrahamnash.github.io/clinical-decision-atlas/map/#geriat-295) `geriat-295`
- **Newborn intensive care, 11 pm.** The platelets are falling. The doctor has the X-rays from noon and from now side by side. [Call the surgeon now for a preterm baby with bowel disease who is getting worse?](https://abrahamnash.github.io/clinical-decision-atlas/map/#pediat-223) `pediat-223`

## The tool

**In:** The last hours of vital signs, and how many false alarms the staff can bear.

**Out:** Call or don't, the two signs behind it, who owns the alarm, and when it moves up.

```text
  The record                                   Our card
┌─────────────────────────────────────────┐  ┌───────────────────────────────────┐
│ WARD 3C   68 y   M   made-up   4:20 am  │  │ Look at this person now.          │
│                                         │  │ Call the rapid response team now. │
│            22:00  00:00  02:00  04:00   │  │                                   │
│ Breathing    22     25     27     31  H │  │ Cardiac arrest or intensive care  │
│ Systolic BP 108    103     93     82  L │  │ in the next 6 hours: 98%          │
│ Pulse       102    102    100     99    │  │                                   │
│ Oxygen %     93     94     93     94    │  │ Breathing 31, rising              │
│                                         │  │ Blood pressure 82, falling        │
│ Problems   Pneumonia, day 2             │  │                                   │
│ Limits     Full treatment               │  │ A very high chance goes straight  │
│                                         │  │ to the top, and never goes quiet. │
└─────────────────────────────────────────┘  └───────────────────────────────────┘
```

Made-up patient, made-up limits. The numbers come from our example.

[**Try the example**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/watch/example/) · [Read the code](../../scaffolds/watch/scaffold.py) · [What it scored](../../scaffolds/watch/README.md)

## What it is built from

Many sources feed the record. The tool runs over it in three layers, and a screen sits on top.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 24, "rankSpacing": 28}}}%%
flowchart TB
  S["<b>Sources</b><br/>Monitors, observation chart, blood results"] --> R["<b>The record</b><br/>The last hours, in order"] --> T
  subgraph T["The tool"]
    direction LR
    A["<b>1 Works it out</b><br/>Trends beat single readings<br/>Logistic regression<br/>scikit-learn"] --> B["<b>2 Shows why</b><br/>SHAP for a readable model"] --> C["<b>3 Puts it in words</b><br/>Our own fixed sentences"]
  end
  T --> V["<b>Screen</b><br/>One alarm, one owner, one deadline. Danger goes straight to the top"] --> D(["<b>Call for help now?</b><br/>The clinician decides"])
  X["<b>Tests it</b><br/>Ranking score (AUC)<br/>Bootstrap ranges<br/>Distance from the crowd<br/>Measuring drift"] -.-> T
  classDef default fill:transparent,stroke:#8b8b8b
  style T fill:transparent,stroke:#8b8b8b
```

### Used: this runs in our code today

| Layer | Source | What it gives | Where it runs |
| :--- | :--- | :--- | :--- |
| **Data** | [Liver disease visits, Murtaugh 1994](https://doi.org/10.1002/hep.1840200120) | 312 people seen for up to 14 years. Our tool failed its own tests here | [`liver`](../../scaffolds/real/run.py) |
| **1 Works it out** | [Trends beat single readings, Churpek 2016](https://doi.org/10.1016/j.resuscitation.2016.02.005) | Adding the slope of each vital sign helped in 269,999 admissions. We use the latest value, average, slope and swing | [`Tool.shape`](../../scaffolds/watch/scaffold.py) |
|  | [Logistic regression, Cox 1958](https://doi.org/10.1111/j.2517-6161.1958.tb00292.x) | Turns the last hours into a chance for the next ones | [`Tool.fit`](../../scaffolds/watch/scaffold.py) |
|  | [scikit-learn](https://github.com/scikit-learn/scikit-learn) | Runs the model | [`Tool.fit`](../../scaffolds/watch/scaffold.py) |
| **2 Shows why** | [SHAP for a readable model, Lundberg and Lee 2017](https://arxiv.org/abs/1705.07874) | For a model that only adds things up, each sign's push is exact. It names the two that pushed the alarm most | [`Tool.decide`](../../scaffolds/watch/scaffold.py) |
| **Tests it** | [Ranking score (AUC), Hanley and McNeil 1982](https://doi.org/10.1148/radiology.143.1.7063747) | How often someone with the problem is ranked above someone without it | [`auc`](../../scaffolds/core.py) |
|  | [Bootstrap ranges, Efron 1979](https://doi.org/10.1214/aos/1176344552) | Redraws whole events, to see if it truly catches more than one simple limit | [`bootstrap`](../../scaffolds/core.py) |
|  | [Distance from the crowd, Mahalanobis 1936](https://doi.org/10.1007/s13171-019-00164-5) | Spots a person whose mix of facts is rare, so the tool can warn that it is guessing | [`check_facts`](../../cdss/facts.py) |
|  | [Measuring drift, Kullback and Leibler 1951](https://doi.org/10.1214/aoms/1177729694) | Measures how far the people on the ward today differ from those the tool learned from, fact by fact | [`Scaffold.has_it_drifted`](../../scaffolds/core.py) |

## What shaped it

**Read:** these shaped our choices. None of their code is in ours.

| Layer | Source | What we took from it |
| :--- | :--- | :--- |
| **1 Works it out** | [Sepsis screening on 45 wards, Arabi 2025](https://doi.org/10.1001/jama.2024.25982) | A three-sign alert was followed by fewer deaths, and by more emergency calls. Simple can work |
|  | [CONCERN trial, Rossetti 2025](https://doi.org/10.1038/s41591-025-03609-7) | How often nurses write notes is a warning sign in itself |
| **Screen** | [CoMET trial, Keim-Malpass 2026](https://doi.org/10.1038/s41598-026-39051-z) | A risk picture on the wall with no duty to act gained nothing. So every alarm has an owner and a deadline |
| **Tests it** | [Did it warn before the doctor knew? Kamran 2024](https://doi.org/10.1056/AIoa2300032) | A well-known sepsis alert was no better than guessing once late alarms were left out. So we only count early ones |
|  | [Six early warning scores compared, Edelson 2024](https://doi.org/10.1001/jamanetworkopen.2024.38986) | A free bedside score beat a famous commercial one. Always race the simple rival |
|  | [Updating a model can spoil it, Vaid 2023](https://doi.org/10.7326/M23-0949) | In a simulation, models broke once staff acted on them. So record every alarm and what was done |

## Worth adding

Found, and not run by us yet.

### A stronger engine, or an idea for one

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [River](https://github.com/online-ml/river) | Learns one reading at a time, with alarms for change built in | Any use, with credit (BSD-3-Clause) |
| [MIMIC code](https://github.com/MIT-LCP/mimic-code) | Agreed definitions of sepsis, organ failure and more | Any use, with credit (MIT) |
| [circEWS, ETH Zurich](https://github.com/ratschlab/circEWS) | Early warning of failing circulation, from high-rate readings | Any use, with credit (MIT) |
| [Honest forecast ranges, van der Schaar lab](https://github.com/vanderschaarlab/conformal-rnn) | A range for each of the next hours, and not only one number | Ask the authors first (No licence found) |

### A way to show reasons, and to say them

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [Changing over time, in words, Bica with van der Schaar 2020](https://arxiv.org/abs/2007.13531) | Shows what a clinician seemed to be weighing when they acted or waited | Read it and cite it |
| [A language model reads the notes too, Shashikumar 2025](https://doi.org/10.1038/s41746-025-01689-w) | It adds what the notes say to the sepsis alarm. Fewer false alarms than the alarm alone | Read it and cite it |

### A better test, screen or link to the record

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [Evidently](https://github.com/evidentlyai/evidently) | Warns when today's patients no longer look like those it learned from | Any use, with credit (Apache-2.0) |
| [NannyML](https://github.com/NannyML/nannyml) | Guesses how well a model is doing before the outcomes are known | Any use, with credit (Apache-2.0) |
| [CyclOps, Vector Institute](https://github.com/VectorInstitute/cyclops) | Watches a clinical model after launch | Research only (Commons Clause: can't be sold) |

## Data to train it

**The table must hold:** One row per person per hour: the vital signs, and the hour the bad event happened. At least 30 events.

| Dataset | What is in it | Can I build on it? |
| :--- | :--- | :--- |
| [Liver disease visits, Murtaugh 1994](https://doi.org/10.1002/hep.1840200120) **Used** | 312 people seen for up to 14 years. Our tool failed its own tests here | Any use, but share your changes (GPL-3.0, through Rdatasets) |
| [PhysioNet Sepsis Challenge 2019](https://physionet.org/content/challenge-2019/) | 40,336 people, hour by hour, with the hour sepsis began. Open today | Any use, with credit (CC BY 4.0) |
| [eICU demo](https://physionet.org/content/eicu-crd-demo/) | Over 2,500 intensive care stays from 20 US hospitals. Open today | Any use, but share your changes (ODbL 1.0) |
| [HiRID](https://physionet.org/content/hirid/) | Almost 34,000 Swiss intensive care stays with very frequent readings | Research only (PhysioNet, training and agreement) |
| [Getting worse after surgery, Mestrom 2023](https://doi.org/10.1371/journal.pone.0286818) | Who needed intensive care without warning after an operation | Any use (CC0 on Dryad, by the site's rule) |

**What nobody has:** Open data from ordinary wards, where most of these calls are made. Nearly everything open comes from intensive care.

[Search all 22,834 datasets](https://abrahamnash.github.io/ai-cdss-toolkit/open-data/catalog/)

## What's missing

Pick one. The sizes are our guesses.

1. **Run it on 40,336 people from PhysioNet 2019.** About a day.
   - **Look in:** PhysioNet, open today. Hour by hour, with the hour sepsis began.
   - **Search for:** `PhysioNet Challenge 2019 sepsis training set`
   - **Good looks like:** Does it catch more than one simple limit, for the same false alarms?.
   - **How to add it:** A new function in scaffolds/real/run.py.
2. **Let it read hours of readings from the record.** About a day.
   - **Look in:** `from_fhir` in scaffolds/project.py keeps only the newest value, and this tool needs the last eight hours.
   - **Search for:** `FHIR Observation search date sort`
   - **Good looks like:** The same alarm from a record as from a table.
   - **How to add it:** scaffolds/project.py, with a test that fails today.
3. **Find ward vital signs.** About an hour.
   - **Look in:** Dryad and Zenodo. Start from the Mestrom 2023 row above.
   - **Search for:** `general ward vital signs deterioration dataset`
   - **Good looks like:** Every few hours or better, outside intensive care, with calls or transfers marked.
   - **How to add it:** Add a row to sources.csv with type `data`, and use `Worth adding`.

## Add something

1. Open [`sources.csv`](https://github.com/abrahamnash/ai-cdss-toolkit/edit/main/library/by-task/sources.csv) and copy this row under the other `watch` rows:

```csv
watch,data,data,Name of the dataset,https://doi.org/10.1234/example,Worth adding,"What is in it, in one plain line",,CC BY 4.0,"Any use, with credit",link opened 2027-01-31
```

2. Run `python library/by-task/build.py`. This page changes.
3. Open a pull request. [How we check it](../../CONTRIBUTING.md).

The columns, in order: `task`, `type`, `layer`, `name`, `link`, `use`, `what_it_gives`, `where_in_our_code`, `licence`, `can_i_build_on_it`, `checked`.

Layers: `data`, `1 works it out`, `2 shows why`, `3 puts it in words`, `screen`, `tests it`. Types: `paper`, `code`, `data`, `standard`, `existing tool`. `Used` needs the file and function in `where_in_our_code`.

---

Next to this: [Beds and waiting lists](allocate.md) · [Follow-up](chase.md)

*Research only. No clinician has reviewed it. Never use it for patient care.*

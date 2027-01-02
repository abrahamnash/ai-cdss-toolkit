# Beds and waiting lists

**Who goes next, and who gets the bed?**

[All eleven tasks](README.md) · [Every decision of this kind](https://abrahamnash.github.io/clinical-decision-atlas/map/#allocate) · [Add something](#add-something)

## In the clinic

- **Operating room desk, 7:40 am.** A patient has a fever and the slot is free. The coordinator has the waiting list, the room times and the ward list open. [Which waiting patient fills an operating slot canceled at short notice?](https://abrahamnash.github.io/clinical-decision-atlas/map/#hospit-051) `hospit-051`
- **Intensive care, 2 am.** One bed and three referrals. The doctor has each patient's vital signs, lactate and ward note open. [Which of several patients referred to ICU gets the only open bed tonight?](https://abrahamnash.github.io/clinical-decision-atlas/map/#hospit-017) `hospit-017`
- **Bed meeting, 1 pm.** The flow manager has the bed board open: four people need the next clean bed. [Who gets the next clean ward bed: an emergency, recovery room, ICU or transfer patient?](https://abrahamnash.github.io/clinical-decision-atlas/map/#hospit-001) `hospit-001`

## The tool

**In:** The people waiting, how much waiting hurts each one, how long each case takes, and the hours there are.

**Out:** A plan for the day, who still waits, and the one person to watch.

```text
  The record                                    Our card
┌──────────────────────────────────────────┐  ┌───────────────────────────────────┐
│ OPERATING LIST   Tuesday   made-up       │  │ Start with c18. 9 of 16 fit.      │
│                                          │  │                                   │
│ ID     Kind     Waited   Harm of waiting │  │ Room 1   c19 c27 c21 c24          │
│ c18    medium   9 days   high            │  │          432 of 480 min           │
│ c22    medium   4 days   medium          │  │ Room 2   c18 c26 c22 c30 c20      │
│ c19    long     1 day    high            │  │          480 of 480 min           │
│ c28    long     5 days   medium          │  │                                   │
│ ...    12 more                           │  │ 7 wait. Watch c28: 5 days so far. │
│                                          │  │                                   │
│ Rooms  Room 1  480 min                   │  │ Move anyone you disagree with.    │
│        Room 2  480 min                   │  │                                   │
└──────────────────────────────────────────┘  └───────────────────────────────────┘
```

Made-up patient, made-up limits. The numbers come from our example.

[**Try the example**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/allocate/example/) · [Read the code](../../scaffolds/allocate/scaffold.py) · [What it scored](../../scaffolds/allocate/README.md)

## What it is built from

Many sources feed the record. The tool runs over it in three layers, and a screen sits on top.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 24, "rankSpacing": 28}}}%%
flowchart TB
  S["<b>Sources</b><br/>Waiting list, room times, bed board"] --> R["<b>The record</b><br/>Who waits, and for how long"] --> T
  subgraph T["The tool"]
    direction LR
    A["<b>1 Works it out</b><br/>HiGHS solver<br/>The method behind HiGHS<br/>SciPy<br/>How long operations really take<br/>and 1 more"] --> B["<b>2 Shows why</b><br/>Shows who waits, and what would let them in"] --> C["<b>3 Puts it in words</b><br/>Our own fixed sentences"]
  end
  T --> V["<b>Screen</b><br/>A plan you can move by hand"] --> D(["<b>Who goes next?</b><br/>The clinician decides"])
  X["<b>Tests it</b><br/>Shuffle test<br/>Bootstrap ranges"] -.-> T
  classDef default fill:transparent,stroke:#8b8b8b
  style T fill:transparent,stroke:#8b8b8b
```

### Used: this runs in our code today

| Layer | Source | What it gives | Where it runs |
| :--- | :--- | :--- | :--- |
| **1 Works it out** | [HiGHS solver](https://github.com/ERGO-Code/HiGHS) | Finds the best list for the hours there are, and proves it. It comes inside SciPy | [`Tool.plan`](../../scaffolds/allocate/scaffold.py) |
|  | [The method behind HiGHS, Huangfu and Hall 2018](https://doi.org/10.1007/s12532-017-0130-5) | How the solver works so fast | [`Tool.plan`](../../scaffolds/allocate/scaffold.py) |
|  | [SciPy](https://github.com/scipy/scipy) | Hands our plan to the solver, and turns a typical length into a safe one | [`Tool.plan`](../../scaffolds/allocate/scaffold.py) |
|  | [How long operations really take, Strum 2000](https://doi.org/10.1097/00000542-200004000-00035) | Times have a long tail, and a log scale fits it. Studied in 40,076 operations | [`Tool.fit`](../../scaffolds/allocate/scaffold.py) |
|  | [Rare kinds borrow from the rest, Efron and Morris 1975](https://doi.org/10.1080/01621459.1975.10479864) | Two past cases say little, so their average is pulled towards everyone's | [`Tool.fit`](../../scaffolds/allocate/scaffold.py) |
| **Tests it** | [Shuffle test, Pitman 1937](https://doi.org/10.2307/2984124) | Shuffles the group labels to see if a gap between groups could be luck. This is the fairness check | [`Tool.shuffled`](../../scaffolds/allocate/scaffold.py) |
|  | [Bootstrap ranges, Efron 1979](https://doi.org/10.1214/aos/1176344552) | Redraws the people many times to put an honest range on each score | [`bootstrap`](../../scaffolds/core.py) |

## What shaped it

**Read:** these shaped our choices. None of their code is in ours.

| Layer | Source | What we took from it |
| :--- | :--- | :--- |
| **1 Works it out** | [A model with only three beds, Singh 2023](https://doi.org/10.1093/jamia/ocad006) | A good model does less good when beds run out. So we test the whole plan, with its limits |
|  | [Ventilators by gain per day, Anderson 2023](https://doi.org/10.1111/poms.13934) | In a simulation, counting how long each person will need the bed saved more lives and narrowed the gap between groups |
|  | [Beds needed in the next hours, King 2022](https://doi.org/10.1038/s41746-022-00649-y) | Adds up each person's chance of admission, live at a London hospital |
|  | [Which waiting caller gets the ambulance? Spangler 2026](https://doi.org/10.1371/journal.pmed.1004770) | A randomized trial of this very question. The tool may help staff tell high risk from low |
| **Tests it** | [Older people and the UK liver score, Attia 2024](https://doi.org/10.1016/S2666-7568(24)00044-8) | A score can favor one age group by accident. So equal need must mean an equal chance |

## Worth adding

Found, and not run by us yet.

### A stronger engine, or an idea for one

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [OR-Tools, Google](https://github.com/google/or-tools) | A stronger solver for rooms, staff, kit and days together | Any use, with credit (Apache-2.0) |
| [patientflow, UCL and UCLH](https://github.com/UCL-CORU/patientflow) | Turns each person's chance of coming or going into beds needed tonight | Any use, with credit (MIT) |
| [organsync, van der Schaar lab](https://github.com/vanderschaarlab/organsync) | Matches donated organs with people who wait | Ask the authors first (No licence found) |
| [Timefold](https://github.com/TimefoldAI/timefold-solver) | Staff rotas within the rules | Any use, with credit (Apache-2.0) |
| [NHSRwaitinglist](https://github.com/nhs-r-community/NHSRwaitinglist) | Is the list growing faster than the hospital can work? In R | Any use, with credit (MIT) |
| [Operation times with little history, Dexter 2005](https://doi.org/10.1097/00000542-200512000-00023) | Uses the surgeon's own booked time when there are few past cases | Read it and cite it |
| [Priority that grows with waiting, Stanford 2014](https://doi.org/10.1007/s11134-013-9382-6) | The theory behind "nobody waits for ever". Ours is a simple version with no proof | Read it and cite it |

### A way to show reasons, and to say them

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [Readable queue rules for organs, Berrevoets with van der Schaar 2021](http://proceedings.mlr.press/v139/berrevoets21a/berrevoets21a.pdf) | Learns who goes next, and shows the rule it used | Read it and cite it |
| [Reasons in sentences, Zytek 2024](https://arxiv.org/abs/2412.05145) | A person passed over deserves a plain answer. One language model writes it, another marks it | Read it and cite it |

### A better test, screen or link to the record

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [Ciw](https://github.com/CiwPython/Ciw) | Tries the new order on a pretend hospital first | Any use, with credit (MIT) |
| [AllSim, van der Schaar lab](https://github.com/vanderschaarlab/AllSim) | A pretend world for testing rules that share out organs or beds | Any use, with credit (MIT) |

## Data to train it

**The table must hold:** Past days: each case, its kind, how long it took, how long the person had waited, and a harm score that clinicians agreed.

| Dataset | What is in it | Can I build on it? |
| :--- | :--- | :--- |
| [Operation times in 212 German hospitals](https://zenodo.org/record/7147921) | How long operations take by type, from 2 million of them. Spreads only, with no single cases. Open today | Any use, with credit (CC BY 4.0) |
| [MOVER](https://mover.ics.uci.edu) | Real operations with times, drugs and problems afterwards, from one US center | Read the terms first (Own agreement) |
| [INSPIRE](https://physionet.org/content/inspire/) | About 130,000 operations in South Korea, with times and results | Research only (PhysioNet, training and agreement) |

**What nobody has:** An open waiting list with single people, the date each was listed, and the harm that came from waiting.

[Search all 22,834 datasets](https://abrahamnash.github.io/ai-cdss-toolkit/open-data/catalog/)

## What's missing

Pick one. The sizes are our guesses.

1. **Use real German operation times.** About a day.
   - **Look in:** Zenodo, open today: how long operations take, from 2 million of them.
   - **Search for:** `surgical case mix duration distributions Germany`
   - **Good looks like:** Made-up days built from real times. Its guesses of how long cases take stay honest.
   - **How to add it:** `Tool.demo` or a file in scaffolds/real.
2. **Try the plan on a pretend hospital.** A week or more.
   - **Look in:** Ciw, or AllSim from the van der Schaar lab.
   - **Search for:** `discrete event simulation operating room emergency arrivals`
   - **Good looks like:** Six months of made-up days. Does anyone wait for ever? Is any group passed over?.
   - **How to add it:** A script in scaffolds/real, with the picture in its report.
3. **Plan beds over nights, and not only one day.** A week or more.
   - **Look in:** OR-Tools and patientflow above.
   - **Search for:** `bed assignment integer programming length of stay`
   - **Good looks like:** A bed is used for as many nights as the person needs it.
   - **How to add it:** A second `plan` in scaffolds/allocate/scaffold.py.
4. **Write a harm score with five clinicians.** A week or more.
   - **Look in:** Published scores for one specialty.
   - **Search for:** `elective surgery prioritisation score validation`
   - **Good looks like:** Five people score the same 20 cases, and we report how often they agree.
   - **How to add it:** `harm_per_day` in the example, with the source.

## Add something

1. Open [`sources.csv`](https://github.com/abrahamnash/ai-cdss-toolkit/edit/main/library/by-task/sources.csv) and copy this row under the other `allocate` rows:

```csv
allocate,data,data,Name of the dataset,https://doi.org/10.1234/example,Worth adding,"What is in it, in one plain line",,CC BY 4.0,"Any use, with credit",link opened 2027-01-31
```

2. Run `python library/by-task/build.py`. This page changes.
3. Open a pull request. [How we check it](../../CONTRIBUTING.md).

The columns, in order: `task`, `type`, `layer`, `name`, `link`, `use`, `what_it_gives`, `where_in_our_code`, `licence`, `can_i_build_on_it`, `checked`.

Layers: `data`, `1 works it out`, `2 shows why`, `3 puts it in words`, `screen`, `tests it`. Types: `paper`, `code`, `data`, `standard`, `existing tool`. `Used` needs the file and function in `where_in_our_code`.

---

Next to this: [Consent and goals of care](agree.md) · [Getting worse](watch.md)

*Research only. No clinician has reviewed it. Never use it for patient care.*

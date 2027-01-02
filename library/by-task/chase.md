# Follow-up

**Who follows this up, and has it been lost?**

[All eleven tasks](README.md) · [Every decision of this kind](https://abrahamnash.github.io/clinical-decision-atlas/map/#chase) · [Add something](#add-something)

## In the clinic

- **Discharge desk, 3 pm.** The resident has the discharge summary open. Two tests are still marked "pending", and the patient is putting on her coat. [Who acts on test results still pending at discharge?](https://abrahamnash.github.io/clinical-decision-atlas/map/#medica-053) `medica-053`
- **Skin clinic, Monday 9 am.** The nurse has the list of biopsies sent in the last month open. One has no result after three weeks. [Which step when a skin biopsy result has not come back on time?](https://abrahamnash.github.io/clinical-decision-atlas/map/#dermat-294) `dermat-294`
- **Outpatient IV antibiotics, 10 am.** The pharmacist has the weekly safety tests open. One person's blood test never arrived. [Who chases the weekly blood tests when home antibiotic results have not arrived?](https://abrahamnash.github.io/clinical-decision-atlas/map/#infect-451) `infect-451`

## The tool

**In:** Everything that was sent: what, when, who by, and whether it came back.

**Out:** The few that are probably lost, worst first, each with one named owner.

```text
  The record                                Our card
┌──────────────────────────────────────┐  ┌──────────────────────────────────┐
│ SENT AND WAITING   25 open   made-up │  │ Chase 1 of 25. Start with r5644. │
│                                      │  │                                  │
│ ID      What        Sent     Owner   │  │ A biopsy, open for 21 days.      │
│ r5644   Biopsy      21 days  Dr B    │  │ Chance it is lost: 94%           │
│ r5888   Referral    28 days  Dr A    │  │                                  │
│ r5544   Referral    18 days  Dr A    │  │ Now with: the head of service,   │
│ r5671   Biopsy       1 day   Dr B    │  │ because it has waited too long.  │
│ r5565   Blood test   today   Dr A    │  │                                  │
│ ...     20 more                      │  │ Close it only when someone has   │
│                                      │  │ read it and acted.               │
│ Filter  [ Overdue ]  [ Mine ]        │  │                                  │
└──────────────────────────────────────┘  └──────────────────────────────────┘
```

Made-up patient, made-up limits. The numbers come from our example.

[**Try the example**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/chase/example/) · [Read the code](../../scaffolds/chase/scaffold.py) · [What it scored](../../scaffolds/chase/README.md)

## What it is built from

Many sources feed the record. The tool runs over it in three layers, and a screen sits on top.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 24, "rankSpacing": 28}}}%%
flowchart TB
  S["<b>Sources</b><br/>Lab, scans, referrals"] --> R["<b>The record</b><br/>What was sent, and what came back"] --> T
  subgraph T["The tool"]
    direction LR
    A["<b>1 Works it out</b><br/>Some never come back<br/>Bayes' rule<br/>Rare kinds borrow from the rest<br/>SciPy<br/>and 1 more"] --> B["<b>2 Shows why</b><br/>Shows how long it has been, against the usual wait"] --> C["<b>3 Puts it in words</b><br/>Our own fixed sentences"]
  end
  T --> V["<b>Screen</b><br/>A short list, worst first"] --> D(["<b>Who chases what, today?</b><br/>The clinician decides"])
  X["<b>Tests it</b><br/>Bootstrap ranges"] -.-> T
  classDef default fill:transparent,stroke:#8b8b8b
  style T fill:transparent,stroke:#8b8b8b
```

### Used: this runs in our code today

| Layer | Source | What it gives | Where it runs |
| :--- | :--- | :--- | :--- |
| **1 Works it out** | [Some never come back, Boag 1949](https://doi.org/10.1111/j.2517-6161.1949.tb00020.x) | Built for cancer cures: one group has a time, another group never will. Ours is the simple version, for lost results | [`Tool.fit`](../../scaffolds/chase/scaffold.py) |
|  | [Bayes' rule, Bayes 1763](https://doi.org/10.1098/rstl.1763.0053) | The longer it stays open, the more likely it is lost and not only slow | [`Tool.lost`](../../scaffolds/chase/scaffold.py) |
|  | [Rare kinds borrow from the rest, Efron and Morris 1975](https://doi.org/10.1080/01621459.1975.10479864) | A kind with few past items leans on the average of all | [`Tool.fit`](../../scaffolds/chase/scaffold.py) |
|  | [SciPy](https://github.com/scipy/scipy) | The chance that a slow one would still be open today | [`Tool.lost`](../../scaffolds/chase/scaffold.py) |
|  | [NumPy](https://github.com/numpy/numpy) | Learns the usual wait for each kind | [`Tool.fit`](../../scaffolds/chase/scaffold.py) |
| **Tests it** | [Bootstrap ranges, Efron 1979](https://doi.org/10.1214/aos/1176344552) | Redraws the people many times to put an honest range on each score | [`bootstrap`](../../scaffolds/core.py) |

## What shaped it

**Read:** these shaped our choices. None of their code is in ours.

| Layer | Source | What we took from it |
| :--- | :--- | :--- |
| **1 Works it out** | [C the Signs in London practices, Black 2023](https://doi.org/10.1136/bmjoq-2023-002354) | Tracks each cancer referral until the person is seen. Staff found that part useful |
|  | [iLFT, Dundee, Dillon 2019](https://doi.org/10.1016/j.jhep.2019.05.033) | After an odd liver test, the lab runs the next tests itself. The surest follow-up is one nobody has to remember |
|  | [Advice given and not followed, Churpek 2026](https://doi.org/10.1001/jamanetworkopen.2026.22554) | A kidney warning brought a specialist sooner, and most advice was never carried out. So an item closes only when someone has acted |
| **3 Puts it in words** | [Letters to the right clinic, Kang 2026](https://doi.org/10.1038/s41746-026-03067-6) | A language model in one hospital in Seoul picked the right specialist for referral letters, with a person in the loop |

## Worth adding

Found, and not run by us yet.

### A stronger engine, or an idea for one

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [Chasing possible cancers, Murphy 2015](https://doi.org/10.1200/JCO.2015.61.1301) | A randomized trial of this very idea. Chasing found results got 73% of people their next test, against 52% | Read it and cite it |
| [Results pending at discharge, Dalal 2014](https://doi.org/10.1136/amiajnl-2013-002030) | An automatic email doubled the share of doctors who knew the result: 76%, against 38% | Read it and cite it |
| [How often are results missed? Callen 2012](https://doi.org/10.1007/s11606-011-1949-5) | Gathers the evidence on tests nobody followed up. All of it from the US | Read it and cite it |
| [lifelines](https://github.com/CamDavidsonPilon/lifelines) | Has a ready "some never come back" model that also handles items still open | Any use, with credit (MIT) |
| [Temporal](https://github.com/temporalio/temporal) | Makes sure every step happens, and tries again if it didn't | Any use, with credit (MIT) |

### A way to show reasons, and to say them

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [PM4Py](https://github.com/process-intelligence-solutions/pm4py) | Draws the path each item really took from its time stamps, so you can see where things stick | Any use, but share your changes (AGPL-3.0) |

### A better test, screen or link to the record

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [FHIR Task and ServiceRequest](https://hl7.org/fhir/task.html) | How a record says "this was asked for, it belongs to her, and it isn't done". We don't read these yet | Any use (CC0) |

## Data to train it

**The table must hold:** One row per thing sent: its kind, the day it was sent, the day it was closed, or blank if it never was. Old enough that "blank" truly means lost.

| Dataset | What is in it | Can I build on it? |
| :--- | :--- | :--- |
| [US veterans' appointment waits, Griffith](https://pmc.ncbi.nlm.nih.gov/articles/PMC8166772) | 41 million requests with days to approval, booking and visit. Requests never booked were left out, and those are the lost ones | Read the terms first (Open download, licence not stated) |
| [Emergency department event log](https://physionet.org/content/mimicel-ed/) | Each step of each emergency visit with its time | Research only (PhysioNet, training and agreement) |

**What nobody has:** An open table with the time each referral was sent and closed that keeps the ones never booked. The US veterans' file left those out.

[Search all 22,834 datasets](https://abrahamnash.github.io/ai-cdss-toolkit/open-data/catalog/)

## What's missing

Pick one. The sizes are our guesses.

1. **Find a dataset with the time each referral was sent and closed.** About an hour.
   - **Look in:** Zenodo, Dryad, national health data sites, hospital audit papers.
   - **Search for:** `referral completion timestamps dataset`, `specimen turnaround time dataset`
   - **Good looks like:** Date sent, date closed, kind, and the lost ones left in.
   - **How to add it:** Add a row to sources.csv with type `data`, and use `Worth adding`.
2. **Stop counting recent items as lost.** About a day.
   - **Look in:** `Tool.fit` in scaffolds/chase/scaffold.py treats every blank as lost, even one sent yesterday. lifelines has a model that handles this.
   - **Search for:** `mixture cure model right censoring lifelines`
   - **Good looks like:** On made-up items with a known loss rate, it finds that rate even when many are still open.
   - **How to add it:** `Tool.fit`, with a test that fails today. The lifelines row becomes `Used`.
3. **Read open orders from the record.** A week or more.
   - **Look in:** FHIR `Task` and `ServiceRequest`.
   - **Search for:** `FHIR ServiceRequest status active Task owner`
   - **Good looks like:** A list of what was sent and by whom, from a made-up record.
   - **How to add it:** scaffolds/project.py.
4. **Test it on the emergency department event log.** About a day.
   - **Look in:** PhysioNet, after training and an agreement.
   - **Search for:** `MIMICEL event log emergency department`
   - **Good looks like:** The usual wait for each step, and the steps that never ended.
   - **How to add it:** scaffolds/real. Totals only.

## Add something

1. Open [`sources.csv`](https://github.com/abrahamnash/ai-cdss-toolkit/edit/main/library/by-task/sources.csv) and copy this row under the other `chase` rows:

```csv
chase,data,data,Name of the dataset,https://doi.org/10.1234/example,Worth adding,"What is in it, in one plain line",,CC BY 4.0,"Any use, with credit",link opened 2027-01-31
```

2. Run `python library/by-task/build.py`. This page changes.
3. Open a pull request. [How we check it](../../CONTRIBUTING.md).

The columns, in order: `task`, `type`, `layer`, `name`, `link`, `use`, `what_it_gives`, `where_in_our_code`, `licence`, `can_i_build_on_it`, `checked`.

Layers: `data`, `1 works it out`, `2 shows why`, `3 puts it in words`, `screen`, `tests it`. Types: `paper`, `code`, `data`, `standard`, `existing tool`. `Used` needs the file and function in `where_in_our_code`.

---

Next to this: [Getting worse](watch.md)

*Research only. No clinician has reviewed it. Never use it for patient care.*

# Safety and eligibility

**Is it safe to go ahead, and do they qualify?**

[All eleven tasks](README.md) · [Every decision of this kind](https://abrahamnash.github.io/clinical-decision-atlas/map/#check) · [Add something](#add-something)

## In the clinic

- **Procedure room, 8:15 am.** The patient is on the table for a planned shock to the heart. The nurse has the medication record open and two doses are blank. [Go ahead with planned cardioversion when anticoagulant doses were missed?](https://abrahamnash.github.io/clinical-decision-atlas/map/#cardio-413) `cardio-413`
- **Day unit, 11 am.** A marrow biopsy is booked for noon. The doctor has the last blood thinner dose, the platelets and the kidney result open. [Go ahead with a marrow biopsy today in a patient on a blood thinner?](https://abrahamnash.github.io/clinical-decision-atlas/map/#hemato-309) `hemato-309`
- **Clinic, Friday 4 pm.** A refill request for methotrexate. The safety blood tests are seven weeks old. [Refill methotrexate or leflunomide when the safety blood tests are overdue?](https://abrahamnash.github.io/clinical-decision-atlas/map/#rheuma-286) `rheuma-286`

## The tool

**In:** Facts and a short list of rules a clinician can read, each with its source.

**Out:** Stop, ask or go, with the rule that fired. If a blank fact could change the answer, it asks for that fact and nothing else.

```text
  The record                                  Our card
┌────────────────────────────────────────┐  ┌────────────────────────────────┐
│ DAY PROCEDURES   70 y   M   made-up    │  │ Stop. Don't shock yet.         │
│                                        │  │                                │
│ Procedure   Cardioversion, 8:30 am     │  │ Rule: long gap since last dose │
│ Meds        Blood thinner, twice a day │  │ Why:  the blood thinner may    │
│ Last dose   38 hours ago            H  │  │       have worn off            │
│ Missed      (blank)                    │  │ Limit: 36 hours (made up)      │
│ Kidney      eGFR 101 mL/min            │  │                                │
│                                        │  │ If you disagree, ask a senior  │
│ Checklist   [x] Consent                │  │ and write down why.            │
│             [x] Fasting                │  │                                │
│             [ ] Blood thinner taken    │  │                                │
└────────────────────────────────────────┘  └────────────────────────────────┘
```

Made-up patient, made-up limits. The numbers come from our example.

[**Try the example**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/check/example/) · [Read the code](../../scaffolds/check/scaffold.py) · [What it scored](../../scaffolds/check/README.md)

## What it is built from

Many sources feed the record. The tool runs over it in three layers, and a screen sits on top.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 24, "rankSpacing": 28}}}%%
flowchart TB
  S["<b>Sources</b><br/>Drug chart, blood results, checklist"] --> R["<b>The record</b><br/>Facts, with the blanks marked"] --> T
  subgraph T["The tool"]
    direction LR
    A["<b>1 Works it out</b><br/>Yes<br/>NumPy"] --> B["<b>2 Shows why</b><br/>The rule that fired is the reason"] --> C["<b>3 Puts it in words</b><br/>The rule's own words"]
  end
  T --> V["<b>Screen</b><br/>A line on the checklist"] --> D(["<b>Stop, ask, or go ahead?</b><br/>The clinician decides"])
  X["<b>Tests it</b><br/>Checking a rule book for gaps and clashes<br/>Bootstrap ranges"] -.-> T
  classDef default fill:transparent,stroke:#8b8b8b
  style T fill:transparent,stroke:#8b8b8b
```

### Used: this runs in our code today

| Layer | Source | What it gives | Where it runs |
| :--- | :--- | :--- | :--- |
| **Data** | [FHIR](https://hl7.org/fhir/) | The way hospital records share data. We read results, newest first, and ask again if the unit is not the one we expect | [`from_fhir`](../../scaffolds/project.py) |
| **1 Works it out** | [Yes, no and unknown, Kleene 1938](https://doi.org/10.2307/2267778) | Logic with a third value. A blank fact is never read as "no" | [`Tool.run`](../../scaffolds/check/scaffold.py) |
|  | [NumPy](https://github.com/numpy/numpy) | Builds the made-up people that cover every limit | [`Tool.corners`](../../scaffolds/check/scaffold.py) |
| **Screen** | [CDS Hooks](https://cds-hooks.org/) | The doorway into the record: open a patient, and our answer comes back as a card | [`card`](../../scaffolds/project.py) |
| **Tests it** | [Checking a rule book for gaps and clashes, Suwa 1982](https://ojs.aaai.org/aimagazine/index.php/aimagazine/article/view/377/313) | Built for a cancer drug system at Stanford. We try every side of every limit and look for rules that clash or can never fire | [`Tool.audit`](../../scaffolds/check/scaffold.py) |
|  | [Bootstrap ranges, Efron 1979](https://doi.org/10.1214/aos/1176344552) | The lowest share of unsafe cases it is likely to catch | [`bootstrap`](../../scaffolds/core.py) |

## What shaped it

**Read:** these shaped our choices. None of their code is in ours.

| Layer | Source | What we took from it |
| :--- | :--- | :--- |
| **1 Works it out** | [Safer prescribing in Scotland, Dreischulte 2016](https://doi.org/10.1056/NEJMsa1508955) | A list of fixable risks, with paid time to fix them, cut risky prescribing |
|  | [Arden Syntax, Jenders 2018](https://doi.org/10.1016/j.artmed.2016.08.001) | One rule per file, readable by clinicians, for over 25 years. The model for our plain rules |
| **3 Puts it in words** | [Rules carry out the guideline, Lu 2026](https://arxiv.org/abs/2610.15912) | Let a language model read the text and let fixed rules decide. More reasoning wasn't always better |
| **Screen** | [Fewer, sharper drug alerts, Bakker 2024](https://doi.org/10.1016/S0140-6736(23)02465-0) | Keeping only the clashes that matter cut risky drug pairs in Dutch intensive care. Few rules beat many |
|  | [Six times the alerts, far fewer heeded, Wright 2018](https://doi.org/10.1007/s11606-018-4415-9) | A new record system flooded staff with alerts. So we count how often safe people are bothered |
|  | [A child harmed after poor alerts, Carspecken 2013](https://doi.org/10.1542/peds.2012-3252) | What alert fatigue looks like for one patient |

## Worth adding

Found, and not run by us yet.

### A stronger engine, or an idea for one

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [Clinical Quality Language tools](https://github.com/cqframework/clinical_quality_language) | The health standard for writing rules. Reading it would open up hundreds of shared rules | Any use, with credit (Apache-2.0) |
| [CQL Services, AHRQ and MITRE](https://github.com/AHRQ-CDS/AHRQ-CDS-Connect-CQL-SERVICES) | Serves those rules inside the record, and notes whether advice was taken | Any use, with credit (Apache-2.0) |
| [SNOMED drug safety demo](https://github.com/IHTSDO/snomed-fhir-cds-service) | Drug clash, allergy and condition rules kept in a spreadsheet | Any use, with credit (Apache-2.0) |
| [ICE vaccine advisor](https://github.com/cdsframework/ice) | Works out which vaccines are due. A full, working rule book to learn from | Any use, but share changes to it (LGPL-3.0) |
| [Trial matching, Shah lab](https://github.com/som-shahlab/clinical_trial_patient_matching) | A language model checks trial rules against a person's notes | Ask the authors first (No licence found) |

### A way to show reasons, and to say them

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [Catala](https://github.com/CatalaLang/catala) | From tax law. The rule and its source text sit side by side, so a reader can check both | Any use, with credit (Apache-2.0) |

### A better test, screen or link to the record

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [LOINC codes](https://loinc.org/) | One number for each lab test and vital sign. Every fact in config.json still needs its code | Read the terms first (Own free licence) |
| [SMART on FHIR client](https://github.com/smart-on-fhir/client-py) | Logs in to a record system and reads one person's drugs, allergies and conditions | Any use, with credit (Apache-2.0) |
| [Z3](https://github.com/Z3Prover/z3) | Proves that two rules never clash, even with too many facts to try one by one | Any use, with credit (MIT) |

## Data to train it

**The table must hold:** The facts at the time, and whether a reviewer would have stopped it. At least 30 unsafe cases, or nobody can say how many it misses.

| Dataset | What is in it | Can I build on it? |
| :--- | :--- | :--- |
| [TREC trial matching 2022](https://trec.nist.gov/data/trials2022.html) | 50 made-up patients judged eligible or excluded for thousands of real trials | Read the terms first (Public, US government) |
| [Synthea](https://synthea.mitre.org/downloads) | Made-up whole-life records in FHIR, with drugs, allergies and conditions. Good for testing the door to the record | Any use, with credit (Apache-2.0 for the generator) |
| [MIMIC-IV demo in FHIR](https://physionet.org/content/mimic-iv-fhir-demo/) | 100 real, anonymous people in the format hospitals use, with their drug orders. Open today | Any use, but share your changes (ODbL 1.0) |

**What nobody has:** Open records of near misses: cases stopped in time, with the reason. Hospitals hold them and rarely share them.

[Search all 22,834 datasets](https://abrahamnash.github.io/ai-cdss-toolkit/open-data/catalog/)

## What's missing

Pick one. The sizes are our guesses.

1. **Read drugs, allergies and problems from the record.** About a day.
   - **Look in:** `from_fhir` in scaffolds/project.py reads results only.
   - **Search for:** `FHIR MedicationRequest AllergyIntolerance Condition`
   - **Good looks like:** A rule such as "on a blood thinner" fills itself in from a made-up Synthea patient.
   - **How to add it:** scaffolds/project.py, with a made-up record as the test.
2. **Run the rules on the MIMIC-IV demo in FHIR.** About a day.
   - **Look in:** PhysioNet, 100 real anonymous people, open today.
   - **Search for:** `MIMIC-IV on FHIR MedicationRequest`
   - **Good looks like:** How often each rule fires, and how often it has to ask.
   - **How to add it:** A script in scaffolds/real. Totals only.
3. **Import one shared rule written in CQL.** A week or more.
   - **Look in:** CDS Connect and the CQL tools above.
   - **Search for:** `CQL library example anticoagulant`
   - **Good looks like:** The same answer from their engine and ours on 1,000 made-up people.
   - **How to add it:** A reader that turns a small part of CQL into our plain lines.
4. **Write the real rules for one procedure.** A week or more.
   - **Look in:** A guideline you may quote, and a clinician to check it.
   - **Search for:** `periprocedural anticoagulation guideline`
   - **Good looks like:** Every rule has a source and a named reviewer. None is made up.
   - **How to add it:** `rules` in config.json.

## Add something

1. Open [`sources.csv`](https://github.com/abrahamnash/ai-cdss-toolkit/edit/main/library/by-task/sources.csv) and copy this row under the other `check` rows:

```csv
check,data,data,Name of the dataset,https://doi.org/10.1234/example,Worth adding,"What is in it, in one plain line",,CC BY 4.0,"Any use, with credit",link opened 2027-01-31
```

2. Run `python library/by-task/build.py`. This page changes.
3. Open a pull request. [How we check it](../../CONTRIBUTING.md).

The columns, in order: `task`, `type`, `layer`, `name`, `link`, `use`, `what_it_gives`, `where_in_our_code`, `licence`, `can_i_build_on_it`, `checked`.

Layers: `data`, `1 works it out`, `2 shows why`, `3 puts it in words`, `screen`, `tests it`. Types: `paper`, `code`, `data`, `standard`, `existing tool`. `Used` needs the file and function in `where_in_our_code`.

---

Next to this: [Dose](dose.md) · [Consent and goals of care](agree.md)

*Research only. No clinician has reviewed it. Never use it for patient care.*

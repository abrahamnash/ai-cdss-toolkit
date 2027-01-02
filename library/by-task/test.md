# Investigation

**Would one more test change the plan?**

[All eleven tasks](README.md) · [Every decision of this kind](https://abrahamnash.github.io/clinical-decision-atlas/map/#test) · [Add something](#add-something)

## In the clinic

- **Emergency department, 2 pm.** The doctor has the triage note, the oxygen level and the heart tracing open. Sharp chest pain since this morning. [Use D-dimer, go straight to CT angiography, or do neither when a lung clot is possible?](https://abrahamnash.github.io/clinical-decision-atlas/map/#emerge-092) `emerge-092`
- **Surgical ward, 3 am.** A nurse calls about a fever. The night doctor opens the observation chart, the line record and last week's cultures. [Take blood cultures from a feverish ward patient now, sample the likely source, or do both?](https://abrahamnash.github.io/clinical-decision-atlas/map/#infect-322) `infect-322`
- **Intensive care round, 9 am.** The team has the next day's standing blood tests and chest X-ray open. The patient has been stable for three days. [Keep daily blood tests and chest X-rays in a stable ICU patient, or order only when needed?](https://abrahamnash.github.io/clinical-decision-atlas/map/#critic-147) `critic-147`

## The tool

**In:** The facts, any results already back, and what each test costs the person.

**Out:** The next test worth doing, what its result could change, or "no more tests".

```text
  The record                                  Our card
┌────────────────────────────────────────┐  ┌──────────────────────────────────┐
│ EMERGENCY   73 y   M   made-up patient │  │ Chance of a lung clot now: 16%   │
│                                        │  │ Line for treating: 26%           │
│ Complaint   Chest pain, 6 hours        │  │                                  │
│ Vitals      Pulse    74 /min           │  │ Next: leg ultrasound             │
│             Oxygen   96 %              │  │ It would change the plan in      │
│ Clot score  5.4 points                 │  │ 20 of 100 people like this.      │
│                                        │  │                                  │
│ Orders      [ ] D-dimer                │  │ After it: under 1%, or up to 57% │
│             [ ] Leg ultrasound         │  │ One test at a time.              │
│             [ ] CT angiogram           │  │                                  │
└────────────────────────────────────────┘  └──────────────────────────────────┘
```

Made-up patient, made-up limits. The numbers come from our example.

[**Try the example**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/test/example/) · [Read the code](../../scaffolds/test/scaffold.py) · [What it scored](../../scaffolds/test/README.md)

## What it is built from

Many sources feed the record. The tool runs over it in three layers, and a screen sits on top.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 24, "rankSpacing": 28}}}%%
flowchart TB
  S["<b>Sources</b><br/>Triage note, vital signs, results so far"] --> R["<b>The record</b><br/>The chance now, and tests to choose from"] --> T
  subgraph T["The tool"]
    direction LR
    A["<b>1 Works it out</b><br/>Treatment threshold<br/>Value of information<br/>Logistic regression<br/>scikit-learn"] --> B["<b>2 Shows why</b><br/>Shows what each result would do to the chance"] --> C["<b>3 Puts it in words</b><br/>Our own fixed sentences"]
  end
  T --> V["<b>Screen</b><br/>A card beside the order list"] --> D(["<b>Which test next, or none?</b><br/>The clinician decides"])
  X["<b>Tests it</b><br/>Bootstrap ranges<br/>Distance from the crowd"] -.-> T
  classDef default fill:transparent,stroke:#8b8b8b
  style T fill:transparent,stroke:#8b8b8b
```

### Used: this runs in our code today

| Layer | Source | What it gives | Where it runs |
| :--- | :--- | :--- | :--- |
| **Data** | [FHIR](https://hl7.org/fhir/) | The way hospital records share data. We read results, newest first, and ask again if the unit is not the one we expect | [`from_fhir`](../../scaffolds/project.py) |
|  | [Chest pain in five older studies, Detrano 1989 and others](https://doi.org/10.1016/0002-9149(89)90524-9) | 918 people with resting and exercise heart tracings. Our tool passed all its tests here | [`heart`](../../scaffolds/real/run.py) |
| **1 Works it out** | [Treatment threshold, Pauker and Kassirer 1980](https://doi.org/10.1056/NEJM198005153022003) | Treat above a line set by the good of treating and the harm of treating for nothing. A test that can't cross the line isn't worth doing | [`Tool.line`](../../scaffolds/test/scaffold.py) |
|  | [Value of information, Howard 1966](https://doi.org/10.1109/TSSC.1966.300074) | Puts a value on a test before doing it: how much better the plan gets, on average | [`Tool.worth`](../../scaffolds/test/scaffold.py) |
|  | [Logistic regression, Cox 1958](https://doi.org/10.1111/j.2517-6161.1958.tb00292.x) | Works out the chance from the facts and any results already back | [`Tool.model`](../../scaffolds/test/scaffold.py) |
|  | [scikit-learn](https://github.com/scikit-learn/scikit-learn) | Runs one small model for each set of results in hand | [`Tool.model`](../../scaffolds/test/scaffold.py) |
| **Screen** | [CDS Hooks](https://cds-hooks.org/) | The doorway into the record: open a patient, and our answer comes back as a card | [`card`](../../scaffolds/project.py) |
| **Tests it** | [Bootstrap ranges, Efron 1979](https://doi.org/10.1214/aos/1176344552) | Redraws the people many times to put an honest range on each score | [`bootstrap`](../../scaffolds/core.py) |
|  | [Distance from the crowd, Mahalanobis 1936](https://doi.org/10.1007/s13171-019-00164-5) | Spots a person whose mix of facts is rare, so the tool can warn that it is guessing | [`check_facts`](../../cdss/facts.py) |

## What shaped it

**Read:** these shaped our choices. None of their code is in ours.

| Layer | Source | What we took from it |
| :--- | :--- | :--- |
| **1 Works it out** | [Neck X-ray rule trial, Stiell 2009](https://doi.org/10.1136/bmj.b4146) | A short bedside rule cut needless scans in 12 centers and missed no injuries. A clear line to stop testing works |
|  | [Doctors overrate the chance of disease, Morgan 2021](https://doi.org/10.1001/jamainternmed.2021.0269) | Clinicians guessed too high before and after tests. So the tool works out the chance and never asks for it |
|  | [MODIGLIANI lung clot trial, Freund 2021](https://doi.org/10.1001/jama.2021.20750) | A rule plus a blood test, raised with age, was no less safe. The pattern for our lung clot example |
|  | [Best order of several tests, Böttcher 2025](https://doi.org/10.1002/sim.70254) | The best first test depends on the chance of disease and on what treatment costs the person |
| **3 Puts it in words** | [Language models order too many tests, Aran 2026](https://doi.org/10.1056/AIoa2600537) | Their advice cost far more than the care doctors gave. So a language model never picks the test here |
| **Screen** | [Advice on scans changed nothing, Dijk 2025](https://doi.org/10.1001/jama.2024.27853) | Optional prompts in German hospitals didn't cut needless scans. So the answer comes as the plan itself |
| **Tests it** | [AFABench, Schütz 2025](https://arxiv.org/abs/2508.14734) | A fair race between methods that pick the next fact to buy |

## Worth adding

Found, and not run by us yet.

### A stronger engine, or an idea for one

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [SEFA, van der Schaar lab and others](https://github.com/a-norcliffe/SEFA) | Picks the next test by looking ahead to what it could show | Any use, with credit (MIT) |
| [ACTMED, van der Schaar lab](https://github.com/Sr933/actmed) | A language model imagines each result, and the test that would move the risk most wins | Any use, with credit (MIT) |
| [AFA4CATE, van der Schaar lab](https://github.com/vanderschaarlab/afa4cate) | Picks the test that makes the treatment choice clearer, which is closest to what we want | Any use, with credit (MIT) |
| [Dynamic selection (DIME)](https://github.com/iancovert/dynamic-selection) | Learns which fact tells most, one at a time | Any use, with credit (MIT) |
| [Risk-averse sensing, van der Schaar lab](https://github.com/vanderschaarlab/cvar_sensing) | Also decides when the next visit should be, with extra care for people it serves worst | Any use, with credit (BSD-3-Clause) |
| [catsim](https://github.com/douglasrizzo/catsim) | From adaptive exams: the next question depends on the last answer | Any use, with credit (BSD-3-Clause) |
| [DiagGym](https://github.com/MAGIC-AI4Med/DiagGym) | A pretend clinic where a model orders tests and sees what comes back | Any use, but share your changes (CC BY-SA) |
| [Personalized timely diagnosis, Schubert with van der Schaar 2023](https://arxiv.org/abs/2311.16195) | Sets out who to test, when, and with what, in one frame | Read it and cite it |

### A way to show reasons, and to say them

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [maxodiff, Monarch Initiative](https://github.com/monarch-initiative/maxodiff) | Pretends to do each test, then shows how the list of likely rare diseases would change | Any use, with credit (MIT) |
| [AgentMD, US National Library of Medicine](https://github.com/ncbi-nlp/Clinical-Tool-Learning) | Picks a published risk calculator, fills it in from a note, and lets code do the sum | Read the terms first (US public domain notice) |

## Data to train it

**The table must hold:** One row per person: the facts before testing, every test result, and what it turned out to be. People who skipped a test should be in there too, with the blank left blank.

| Dataset | What is in it | Can I build on it? |
| :--- | :--- | :--- |
| [Chest pain in five older studies, Detrano 1989 and others](https://doi.org/10.1016/0002-9149(89)90524-9) **Used** | 918 people with resting and exercise heart tracings. Our tool passed all its tests here | Any use, but share your changes (GPL-3.0, through Rdatasets) |
| [MIMIC-IV belly pain set](https://physionet.org/content/mimic-iv-ext-cdm/) | 2,400 real people with one of four causes of belly pain. Results can be shown one step at a time | Research only (PhysioNet, training and agreement) |
| [DDXPlus](https://github.com/mila-iqia/ddxplus) | About 1.3 million made-up people with symptoms and the true illness | Any use, with credit (CC BY) |
| [Emergency blood tests, Kristensen 2017](https://doi.org/10.1186/s13049-017-0458-x) | Over 12,000 emergency patients with routine blood tests and short-term deaths | Any use (CC0 on Dryad, by the site's rule) |

**What nobody has:** Open records where the tests were done in a known order, with a reason for each. MIMIC's belly pain set comes closest, and it needs an agreement.

[Search all 22,834 datasets](https://abrahamnash.github.io/ai-cdss-toolkit/open-data/catalog/)

## What's missing

Pick one. The sizes are our guesses.

1. **Race SEFA or ACTMED against our test picker.** A week or more.
   - **Look in:** Both projects are in the table above. Start with the chest pain data in scaffolds/real/run.py.
   - **Search for:** `active feature acquisition benchmark`
   - **Good looks like:** The same four gates, run on both. Fewer tests with no more missed cases.
   - **How to add it:** A new function in scaffolds/test/scaffold.py, and the row's `use` becomes `Used`.
2. **Use a stronger model for each step.** About an hour.
   - **Look in:** scaffolds/test/scaffold.py brings in boosted trees at the top and never uses them.
   - **Search for:** `HistGradientBoostingClassifier calibrated`
   - **Good looks like:** Better chances in the report, or the unused line is removed.
   - **How to add it:** One small change, with a test.
3. **Write the real harms and costs of three tests.** About a day.
   - **Look in:** Trials and reviews of lung clot testing.
   - **Search for:** `CT pulmonary angiography harm radiation kidney systematic review`
   - **Good looks like:** A number, its range and its source for each test, checked by a clinician.
   - **How to add it:** config.json in the example, with each `source` filled in.
4. **Find a second open set with several tests per person.** About an hour.
   - **Look in:** PhysioNet, Dryad, UCI.
   - **Search for:** `emergency department laboratory results outcome CC0`
   - **Good looks like:** Three or more tests each, with blanks left blank.
   - **How to add it:** Add a row to sources.csv with type `data`, and use `Worth adding`.

## Add something

1. Open [`sources.csv`](https://github.com/abrahamnash/ai-cdss-toolkit/edit/main/library/by-task/sources.csv) and copy this row under the other `test` rows:

```csv
test,data,data,Name of the dataset,https://doi.org/10.1234/example,Worth adding,"What is in it, in one plain line",,CC BY 4.0,"Any use, with credit",link opened 2027-01-31
```

2. Run `python library/by-task/build.py`. This page changes.
3. Open a pull request. [How we check it](../../CONTRIBUTING.md).

The columns, in order: `task`, `type`, `layer`, `name`, `link`, `use`, `what_it_gives`, `where_in_our_code`, `licence`, `can_i_build_on_it`, `checked`.

Layers: `data`, `1 works it out`, `2 shows why`, `3 puts it in words`, `screen`, `tests it`. Types: `paper`, `code`, `data`, `standard`, `existing tool`. `Used` needs the file and function in `where_in_our_code`.

---

Next to this: [Risk and prognosis](estimate.md) · [Diagnosis](read.md)

*Research only. No clinician has reviewed it. Never use it for patient care.*

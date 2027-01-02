# Treatment

**This or that, for this person?**

[All eleven tasks](README.md) · [Every decision of this kind](https://abrahamnash.github.io/clinical-decision-atlas/map/#choose) · [Add something](#add-something)

## In the clinic

- **Cardiology clinic, 11 am.** The doctor has the tracing, the heart scan report and the medication list open. Atrial fibrillation was found six weeks ago. [Restore rhythm early or only slow the rate when recent atrial fibrillation causes few symptoms?](https://abrahamnash.github.io/clinical-decision-atlas/map/#cardio-176) `cardio-176`
- **Emergency department, 9 pm.** A three-year-old with a cough. The doctor has the oxygen level, the chest film and the vaccine record open. [Admit a child with suspected pneumonia, or treat at home?](https://abrahamnash.github.io/clinical-decision-atlas/map/#pulmon-041) `pulmon-041`
- **Emergency department, midnight.** The CT report has just confirmed a lung clot. Kidney function and the blood thinner order screen are open. [Which first anticoagulant once a lung clot is confirmed in the emergency department?](https://abrahamnash.github.io/clinical-decision-atlas/map/#emerge-314) `emerge-314`

## The tool

**In:** The facts, and what happened to past people on each option.

**Out:** The chance of a bad outcome with each option, how sure that is, and the fact that would tip it. Or "best for everyone", if people don't clearly differ.

```text
  The record                                     Our card
┌───────────────────────────────────────────┐  ┌──────────────────────────────────┐
│ CARDIOLOGY CLINIC   73 y   F   made-up    │  │ Stroke, heart failure or death   │
│                                           │  │ within five years:               │
│ Problems   Atrial fibrillation, 3.5 y     │  │                                  │
│            High blood pressure            │  │ Restore the rhythm   21 in 100   │
│ Scan       Left atrium 44 mm (under 40) H │  │ Slow the rate        30 in 100   │
│ Score      Stroke risk 3                  │  │                                  │
│ Meds       Blood thinner                  │  │ Gap 9, likely 6 to 11            │
│                                           │  │ Tips at 4.4 years since it began │
│ Orders     [ ] Rhythm plan                │  │                                  │
│            [ ] Rate plan                  │  │ Ask what she minds most.         │
└───────────────────────────────────────────┘  └──────────────────────────────────┘
```

Made-up patient, made-up limits. The numbers come from our example.

[**Try the example**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/choose/example/) · [Read the code](../../scaffolds/choose/scaffold.py) · [What it scored](../../scaffolds/choose/README.md)

## What it is built from

Many sources feed the record. The tool runs over it in three layers, and a screen sits on top.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 24, "rankSpacing": 28}}}%%
flowchart TB
  S["<b>Sources</b><br/>Notes, scans, past treatments"] --> R["<b>The record</b><br/>Facts before the treatment"] --> T
  subgraph T["The tool"]
    direction LR
    A["<b>1 Works it out</b><br/>Doubly robust estimation<br/>Cross-fitting<br/>Propensity scores<br/>One model per option (T-learner)<br/>and 2 more"] --> B["<b>2 Shows why</b><br/>Counterfactuals"] --> C["<b>3 Puts it in words</b><br/>Our own fixed sentences"]
  end
  T --> V["<b>Screen</b><br/>Both options on one card"] --> D(["<b>Which option for this person?</b><br/>The clinician decides"])
  X["<b>Tests it</b><br/>Testing a policy on old records<br/>Bootstrap ranges<br/>Distance from the crowd"] -.-> T
  classDef default fill:transparent,stroke:#8b8b8b
  style T fill:transparent,stroke:#8b8b8b
```

### Used: this runs in our code today

| Layer | Source | What it gives | Where it runs |
| :--- | :--- | :--- | :--- |
| **Data** | [FHIR](https://hl7.org/fhir/) | The way hospital records share data. We read results, newest first, and ask again if the unit is not the one we expect | [`from_fhir`](../../scaffolds/project.py) |
|  | [Colon cancer trial, Moertel 1990](https://doi.org/10.1056/NEJM199002083220602) | A randomized trial whose answer is known. Our engine named the same winner, and the test was too small to prove it | [`colon`](../../scaffolds/real/run.py) |
| **1 Works it out** | [Doubly robust estimation, Robins 1994](https://doi.org/10.1080/01621459.1994.10476818) | Corrects twice for sicker people getting stronger treatment. If either correction is right, so is the average | [`Effects.scores`](../../scaffolds/effects.py) |
|  | [Cross-fitting, Chernozhukov 2018](https://doi.org/10.1111/ectj.12097) | Scores each person with models that never saw them, so the tool can't flatter itself | [`Effects.scores`](../../scaffolds/effects.py) |
|  | [Propensity scores, Rosenbaum and Rubin 1983](https://doi.org/10.1093/biomet/70.1.41) | How likely was this person to get each option? Needed for a fair comparison | [`Effects.learn_who`](../../scaffolds/effects.py) |
|  | [One model per option (T-learner), Künzel 2019](https://doi.org/10.1073/pnas.1804597116) | Learns what happens under each option by itself, then takes the difference for one person | [`Effects.fit`](../../scaffolds/effects.py) |
|  | [Logistic regression, Cox 1958](https://doi.org/10.1111/j.2517-6161.1958.tb00292.x) | Turns facts into a chance from 0 to 100%, with one weight per fact that anyone can read | [`outcome_model`](../../scaffolds/effects.py) |
|  | [scikit-learn](https://github.com/scikit-learn/scikit-learn) | Runs every model inside the engine | [`outcome_model`](../../scaffolds/effects.py) |
| **2 Shows why** | [Counterfactuals, Wachter 2017](https://arxiv.org/abs/1711.00399) | The smallest change in one fact that would favor another option | [`Tool.turning_point`](../../scaffolds/choose/scaffold.py) |
| **Screen** | [CDS Hooks](https://cds-hooks.org/) | The doorway into the record: open a patient, and our answer comes back as a card | [`card`](../../scaffolds/project.py) |
| **Tests it** | [Testing a policy on old records, Dudík 2011](https://arxiv.org/abs/1103.4601) | What would have happened had everyone followed the tool's advice? | [`Effects.value`](../../scaffolds/effects.py) |
|  | [Bootstrap ranges, Efron 1979](https://doi.org/10.1214/aos/1176344552) | Redraws the people many times to put an honest range on each score | [`bootstrap`](../../scaffolds/core.py) |
|  | [Distance from the crowd, Mahalanobis 1936](https://doi.org/10.1007/s13171-019-00164-5) | Spots a person whose mix of facts is rare, so the tool can warn that it is guessing | [`check_facts`](../../cdss/facts.py) |

## What shaped it

**Read:** these shaped our choices. None of their code is in ours.

| Layer | Source | What we took from it |
| :--- | :--- | :--- |
| **1 Works it out** | [PATH review, Selby 2025](https://doi.org/10.1001/jamanetworkopen.2025.22390) | Credible differences between people turned up in about a third of reports. So the tool asks for the average first |
|  | [Is average effect times risk enough? Rekkas 2023](https://doi.org/10.1186/s12874-023-01889-6) | The simple sum is hard to beat, and letting the effect change with risk helps |
|  | [Five drugs for type 2 diabetes, Dennis 2025](https://doi.org/10.1016/S0140-6736(24)02617-5) | A rare model of who does best on which drug that held up in new people, built from routine facts |
|  | [PETRUSHKA trial, Cipriani 2026](https://doi.org/10.1001/jama.2026.1327) | A tool that weighs the person's own worries kept more people on their antidepressant. Much data was missing |
|  | [Plan, act, plan again, Bennett and Hauser 2013](https://doi.org/10.1016/j.artmed.2012.12.003) | One general method that updates its plan each time a new fact reaches the record. Its gains came from a simulation |
| **Tests it** | [Personal effects failed in two big trials, Chen 2026](https://doi.org/10.1093/aje/kwag065) | None of the methods tried held up on new patients. So ours falls back to one option for all unless it wins |
|  | [A causal forest that didn't repeat, Raghavan 2022](https://doi.org/10.1016/j.annepidem.2021.07.003) | A pattern found in one diabetes trial was gone in its sister trial. Always test on a second trial |
|  | [Do copied trials match real ones? Wang 2023](https://doi.org/10.1001/jama.2023.4221) | Records can agree with trials when the design is copied closely. Often it can't be |

## Worth adding

Found, and not run by us yet.

### A stronger engine, or an idea for one

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [grf (causal forests)](https://github.com/grf-labs/grf) | Finds who gains most, with honest ranges. The rival to beat | Any use, but share your changes (GPL-3.0) |
| [EconML](https://github.com/py-why/EconML) | The widest open engine for who benefits from what, in Python | Any use, with credit (MIT) |
| [CATENets, van der Schaar lab](https://github.com/vanderschaarlab/CATENets) | Neural networks for how much each person gains | Any use, with credit (BSD-3-Clause) |
| [auton-survival](https://github.com/autonlab/auton-survival) | The same question when the outcome is time | Any use, with credit (MIT) |
| [Conformal meta-learners, Alaa and van der Laan](https://github.com/AlaaLab/conformal-metalearners) | Puts an honest range on one person's gain | Ask the authors first (No licence found) |

### A way to show reasons, and to say them

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [DoWhy](https://github.com/py-why/dowhy) | Makes you write down your assumptions, then tries to break them | Any use, with credit (MIT) |
| [Reading treatment effect models, Crabbé with van der Schaar 2022](https://arxiv.org/abs/2206.08363) | Tests whether a model finds the facts that truly change the effect | Read it and cite it |
| [Explingo, MIT](https://github.com/sibyl-dev/Explingo) | One language model writes the reasons and another marks them | Ask the authors first (No licence found) |

### A better test, screen or link to the record

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [predieval, Bern](https://github.com/esm-ispm-unibe-ch/predieval) | Marks a "who benefits" model, in R | Any use, but share your changes (GPL-2.0 or later) |
| [E-value, VanderWeele and Ding 2017](https://doi.org/10.7326/M16-2607) | How strong would a hidden reason have to be to explain the result away? One line of arithmetic | Read it and cite it |

## Data to train it

**The table must hold:** One row per person: the facts before treatment, which option they got, and what followed. Best of all, chance picked the option.

| Dataset | What is in it | Can I build on it? |
| :--- | :--- | :--- |
| [Colon cancer trial, Moertel 1990](https://doi.org/10.1056/NEJM199002083220602) **Used** | A randomized trial whose answer is known. Our engine named the same winner, and the test was too small to prove it | Any use, but share your changes (GPL-3.0, through Rdatasets) |
| [International Stroke Trial](https://datashare.ed.ac.uk/handle/10283/124) | 19,435 people with a stroke. Chance picked aspirin, heparin, both or neither. Open today | Any use, with credit (ODC-By) |
| [CRASH-2](https://datacompass.lshtm.ac.uk/id/eprint/34/) | 20,207 injured adults, and a drug that slows bleeding. The treatment column must be asked for | Read the terms first (CC BY 3.0, plus site terms) |
| [Project Data Sphere](https://data.projectdatasphere.org) | Cancer trials, person by person, from many companies | Read the terms first (Site terms) |

**What nobody has:** A recent open trial of rhythm against rate control, person by person. For most pairs of treatments, the files exist and can't be opened.

[Search all 22,834 datasets](https://abrahamnash.github.io/ai-cdss-toolkit/open-data/catalog/)

## What's missing

Pick one. The sizes are our guesses.

1. **Race a causal forest inside `fit`.** About a day.
   - **Look in:** The colon cancer trial in scaffolds/real/run.py. Use grf in R, or EconML in Python.
   - **Search for:** `EconML CausalForestDML binary outcome`
   - **Good looks like:** Does choosing person by person beat one option for all? Say so either way.
   - **How to add it:** A second engine in scaffolds/effects.py with the same `fit`, `held` and `value`.
2. **Run it on the International Stroke Trial.** About a day.
   - **Look in:** Edinburgh DataShare. 19,435 people, open today.
   - **Search for:** `International Stroke Trial aspirin 14 days death`
   - **Good looks like:** The tool finds the small gain from aspirin that the trial found, with an honest range.
   - **How to add it:** A new function in scaffolds/real/run.py.
3. **Say how strong a hidden reason would have to be.** About an hour.
   - **Look in:** The E-value paper in the table above. It is one line of arithmetic.
   - **Search for:** `E-value risk ratio formula`
   - **Good looks like:** One plain sentence in the report when chance didn't pick the option.
   - **How to add it:** `Tool.test` in scaffolds/choose/scaffold.py.
4. **Open ten trials that say "data available".** A week or more.
   - **Look in:** The 576 open trials in open-data/catalog.
   - **Search for:** `randomized trial data availability Dryad treatment arm`
   - **Good looks like:** For each: is the treatment column there, yes or no?.
   - **How to add it:** Add a row to sources.csv with type `data`, and use `Worth adding`.

## Add something

1. Open [`sources.csv`](https://github.com/abrahamnash/ai-cdss-toolkit/edit/main/library/by-task/sources.csv) and copy this row under the other `choose` rows:

```csv
choose,data,data,Name of the dataset,https://doi.org/10.1234/example,Worth adding,"What is in it, in one plain line",,CC BY 4.0,"Any use, with credit",link opened 2027-01-31
```

2. Run `python library/by-task/build.py`. This page changes.
3. Open a pull request. [How we check it](../../CONTRIBUTING.md).

The columns, in order: `task`, `type`, `layer`, `name`, `link`, `use`, `what_it_gives`, `where_in_our_code`, `licence`, `can_i_build_on_it`, `checked`.

Layers: `data`, `1 works it out`, `2 shows why`, `3 puts it in words`, `screen`, `tests it`. Types: `paper`, `code`, `data`, `standard`, `existing tool`. `Used` needs the file and function in `where_in_our_code`.

---

Next to this: [Diagnosis](read.md) · [Start, stop or wait](time.md)

*Research only. No clinician has reviewed it. Never use it for patient care.*

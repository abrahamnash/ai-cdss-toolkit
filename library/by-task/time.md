# Start, stop or wait

**Start, wait, stop, or look again when?**

[All eleven tasks](README.md) · [Every decision of this kind](https://abrahamnash.github.io/clinical-decision-atlas/map/#time) · [Add something](#add-something)

## In the clinic

- **Ward round, 8 am.** The resident has the medication list and the temperature chart open. Day three of IV antibiotics. [Switch from intravenous to oral antibiotics today?](https://abrahamnash.github.io/clinical-decision-atlas/map/#infect-027) `infect-027`
- **Intensive care round, 9:30 am.** The nurse reads out the lines still in place. The line record and the drug chart are open. [Remove the central line today, or keep it for ongoing need?](https://abrahamnash.github.io/clinical-decision-atlas/map/#critic-015) `critic-015`
- **Preoperative clinic, 2 pm.** The anesthesiologist has the home medicines and a month of blood pressures open. Surgery is on Thursday. [Hold or continue an ACE inhibitor or similar drug before surgery?](https://abrahamnash.github.io/clinical-decision-atlas/map/#anesth-191) `anesth-191`

## The tool

**In:** One row per person per day: that day's facts, and whether the team acted.

**Out:** Act today, wait, or too close to call, and when to look again.

```text
  The record                                Our card
┌──────────────────────────────────────┐  ┌───────────────────────────────────┐
│ WARD 7A   66 y   M   made-up   Day 3 │  │ If you switch today:    32 in 100 │
│                                      │  │ If you wait:            11 in 100 │
│ Problems     Pneumonia               │  │ (infection back, or line trouble) │
│ Meds         IV antibiotic   day 3   │  │                                   │
│                                      │  │ Keep the IV today.                │
│              Mon    Tue    Wed       │  │ The answer would change at a      │
│ Temp (C)     38.9   38.6   38.3  H   │  │ temperature of 37.5.              │
│ Pulse        118    114    110   H   │  │                                   │
│ White cells  14.2   12.0   10.1      │  │ Look again in 3 days.             │
│                                      │  │                                   │
│ Orders       [ Switch to tablets ]   │  │                                   │
└──────────────────────────────────────┘  └───────────────────────────────────┘
```

Made-up patient, made-up limits. The numbers come from our example.

[**Try the example**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/time/example/) · [Read the code](../../scaffolds/time/scaffold.py) · [What it scored](../../scaffolds/time/README.md)

## What it is built from

Many sources feed the record. The tool runs over it in three layers, and a screen sits on top.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 24, "rankSpacing": 28}}}%%
flowchart TB
  S["<b>Sources</b><br/>Observation chart, drug chart, daily bloods"] --> R["<b>The record</b><br/>One row for each day"] --> T
  subgraph T["The tool"]
    direction LR
    A["<b>1 Works it out</b><br/>A new small trial every day<br/>Doubly robust estimation<br/>Cross-fitting<br/>Propensity scores<br/>and 4 more"] --> B["<b>2 Shows why</b><br/>Counterfactuals"] --> C["<b>3 Puts it in words</b><br/>Our own fixed sentences"]
  end
  T --> V["<b>Screen</b><br/>A line under the drug chart"] --> D(["<b>Today, or wait?</b><br/>The clinician decides"])
  X["<b>Tests it</b><br/>Testing a policy on old records<br/>Bootstrap ranges<br/>Distance from the crowd"] -.-> T
  classDef default fill:transparent,stroke:#8b8b8b
  style T fill:transparent,stroke:#8b8b8b
```

### Used: this runs in our code today

| Layer | Source | What it gives | Where it runs |
| :--- | :--- | :--- | :--- |
| **Data** | [FHIR](https://hl7.org/fhir/) | The way hospital records share data. We read results, newest first, and ask again if the unit is not the one we expect | [`from_fhir`](../../scaffolds/project.py) |
| **1 Works it out** | [A new small trial every day, Hernán 2008](https://doi.org/10.1097/EDE.0b013e3181875e61) | Each day, compare "act today" with "wait" among people who still face the choice | [`Tool.table`](../../scaffolds/time/scaffold.py) |
|  | [Doubly robust estimation, Robins 1994](https://doi.org/10.1080/01621459.1994.10476818) | Corrects twice for sicker people getting stronger treatment. If either correction is right, so is the average | [`Effects.scores`](../../scaffolds/effects.py) |
|  | [Cross-fitting, Chernozhukov 2018](https://doi.org/10.1111/ectj.12097) | Scores each person with models that never saw them, so the tool can't flatter itself | [`Effects.scores`](../../scaffolds/effects.py) |
|  | [Propensity scores, Rosenbaum and Rubin 1983](https://doi.org/10.1093/biomet/70.1.41) | How likely was this person to get each option? Needed for a fair comparison | [`Effects.learn_who`](../../scaffolds/effects.py) |
|  | [One model per option (T-learner), Künzel 2019](https://doi.org/10.1073/pnas.1804597116) | Learns what happens under each option by itself, then takes the difference for one person | [`Effects.fit`](../../scaffolds/effects.py) |
|  | [Logistic regression, Cox 1958](https://doi.org/10.1111/j.2517-6161.1958.tb00292.x) | The chance of a bad outcome if you act, and if you wait | [`outcome_model`](../../scaffolds/effects.py) |
|  | [Ridge regression, Hoerl and Kennard 1970](https://doi.org/10.1080/00401706.1970.10488634) | Guesses how the gain from acting will change over the next days, to say when to look again | [`Tool.fit`](../../scaffolds/time/scaffold.py) |
|  | [scikit-learn](https://github.com/scikit-learn/scikit-learn) | Runs every model inside the engine | [`outcome_model`](../../scaffolds/effects.py) |
| **2 Shows why** | [Counterfactuals, Wachter 2017](https://arxiv.org/abs/1711.00399) | The smallest change in one fact that would turn "wait" into "act" | [`Tool.turning_point`](../../scaffolds/choose/scaffold.py) |
| **Screen** | [CDS Hooks](https://cds-hooks.org/) | The doorway into the record: open a patient, and our answer comes back as a card | [`card`](../../scaffolds/project.py) |
| **Tests it** | [Testing a policy on old records, Dudík 2011](https://arxiv.org/abs/1103.4601) | What would have happened had everyone followed the tool's advice? | [`Effects.value`](../../scaffolds/effects.py) |
|  | [Bootstrap ranges, Efron 1979](https://doi.org/10.1214/aos/1176344552) | Redraws whole people, so many days from one person don't look like many people | [`bootstrap`](../../scaffolds/core.py) |
|  | [Distance from the crowd, Mahalanobis 1936](https://doi.org/10.1007/s13171-019-00164-5) | Spots a person whose mix of facts is rare, so the tool can warn that it is guessing | [`check_facts`](../../cdss/facts.py) |

## What shaped it

**Read:** these shaped our choices. None of their code is in ours.

| Layer | Source | What we took from it |
| :--- | :--- | :--- |
| **1 Works it out** | [Copying a trial from records, Hernán and Robins 2016](https://doi.org/10.1093/aje/kwv254) | Write down the trial you wish you had, then follow it |
|  | [ADAPT-Sepsis trial, Dark 2025](https://doi.org/10.1001/jama.2024.26458) | A daily blood marker and a fixed rule shortened antibiotics safely. The pattern for "check again tomorrow" |
|  | [When to start vasopressin, Kalimouttou 2025](https://doi.org/10.1001/jama.2025.3046) | A learned timing rule looked better on old records from several hospitals. It still needs a trial |
|  | [Is special balancing needed? Huang 2024](https://arxiv.org/abs/2408.08815) | The costly step in many "what if" networks added little. So we began with something simple |
|  | [Plan, act, plan again, Bennett and Hauser 2013](https://doi.org/10.1016/j.artmed.2012.12.003) | One general method that updates its plan each time a new fact reaches the record. Its gains came from a simulation |
| **2 Shows why** | [AI for switching IV antibiotics, Bolton 2025](https://doi.org/10.1016/j.landig.2025.100912) | Clinicians trusted evidence and ease of use, and rarely needed the explanations |
| **Tests it** | [Immortal time bias, Suissa 2008](https://doi.org/10.1093/aje/kwm324) | Early studies credited a drug with the days people had to survive to get it. The daily table avoids that |

## Worth adding

Found, and not run by us yet.

### A stronger engine, or an idea for one

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [CloneCensorWeight, OHDSI](https://github.com/OHDSI/CloneCensorWeight) | Compares whole plans, such as "start within three days", without the usual timing trick | Any use, with credit (Apache-2.0) |
| [TrialEmulation, Cambridge and Roche](https://github.com/Causal-LDA/TrialEmulation) | Runs a chain of copied trials, in R. The closest match to our daily table | Any use, with credit (Apache-2.0) |
| [Counterfactual Recurrent Network, Bica and van der Schaar](https://github.com/ioanabica/Counterfactual-Recurrent-Network) | Forecasts what would follow a different plan, step by step | Any use, with credit (MIT) |
| [Causal Transformer, Feuerriegel lab](https://github.com/Valentyn1997/CausalTransformer) | A newer network for the same question | Any use, with credit (MIT) |
| [TemporAI, van der Schaar lab](https://github.com/vanderschaarlab/temporai) | One toolkit for people followed over time | Any use, with credit (Apache-2.0) |
| [d3rlpy](https://github.com/takuseno/d3rlpy) | Learns a whole plan from past care, with nobody experimented on | Any use, with credit (MIT) |
| [ruptures](https://github.com/deepcharles/ruptures) | Finds the moment a trend began to turn | Any use, with credit (BSD-2-Clause) |

### A way to show reasons, and to say them

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [Near-best choices, Wiens lab](https://github.com/MLD3/RL-Set-Valued-Policy) | Shows several choices that are almost as good, so the clinician still chooses | Ask the authors first (No licence found) |
| [LangExtract, Google](https://github.com/google/langextract) | Pulls facts from notes, such as "eating and drinking", and keeps the exact words they came from | Any use, with credit (Apache-2.0) |

## Data to train it

**The table must hold:** One row per person per day, while the choice is still open. The facts that day, whether the team acted, and what followed. Rows stop once someone has acted.

| Dataset | What is in it | Can I build on it? |
| :--- | :--- | :--- |
| [eICU demo](https://physionet.org/content/eicu-crd-demo/) | Over 2,500 intensive care stays from 20 US hospitals, with drug orders, routes and times. Open today | Any use, but share your changes (ODbL 1.0) |
| [CHAT sleep trial](https://sleepdata.org/datasets/chat) | 464 children: tonsil surgery now, or watch and wait, picked by chance | Read the terms first (Account and request) |
| [MIMIC-IV](https://physionet.org/content/mimiciv/) | Every order, dose and result with its time, from one US hospital | Research only (PhysioNet, training and agreement) |

**What nobody has:** Open hospital records from ordinary wards, day by day, with the day of the switch and any relapse after going home.

[Search all 22,834 datasets](https://abrahamnash.github.io/ai-cdss-toolkit/open-data/catalog/)

## What's missing

Pick one. The sizes are our guesses.

1. **Build the daily table from the eICU demo.** A week or more.
   - **Look in:** PhysioNet, open today. Drug orders carry a route, a start and a stop.
   - **Search for:** `eICU medication routeadmin drugstartoffset`
   - **Good looks like:** One row per person per day on IV antibiotics, made by a script anyone can run.
   - **How to add it:** scaffolds/real/run.py. The script goes in the repo and the rows never do.
2. **Compare whole plans, and not only today against tomorrow.** A week or more.
   - **Look in:** CloneCensorWeight and TrialEmulation in the table above.
   - **Search for:** `clone censor weight grace period`
   - **Good looks like:** On made-up people with a known answer, it finds the right day.
   - **How to add it:** A second engine beside `Tool.fit`, with its paper as `Used`.
3. **Race the Counterfactual Recurrent Network.** A week or more.
   - **Look in:** The project above, on our made-up people first.
   - **Search for:** `counterfactual recurrent network example`
   - **Good looks like:** Closer to the truth than our simple engine, or a clear note that it isn't.
   - **How to add it:** Change the row to `Used` only if it stays.
4. **Find a trial of "now or later".** About an hour.
   - **Look in:** Dryad, Zenodo, BioLINCC.
   - **Search for:** `randomized early versus delayed treatment individual patient data`
   - **Good looks like:** The date of each start, daily facts, and an outcome.
   - **How to add it:** Add a row to sources.csv with type `data`, and use `Worth adding`.

## Add something

1. Open [`sources.csv`](https://github.com/abrahamnash/ai-cdss-toolkit/edit/main/library/by-task/sources.csv) and copy this row under the other `time` rows:

```csv
time,data,data,Name of the dataset,https://doi.org/10.1234/example,Worth adding,"What is in it, in one plain line",,CC BY 4.0,"Any use, with credit",link opened 2027-01-31
```

2. Run `python library/by-task/build.py`. This page changes.
3. Open a pull request. [How we check it](../../CONTRIBUTING.md).

The columns, in order: `task`, `type`, `layer`, `name`, `link`, `use`, `what_it_gives`, `where_in_our_code`, `licence`, `can_i_build_on_it`, `checked`.

Layers: `data`, `1 works it out`, `2 shows why`, `3 puts it in words`, `screen`, `tests it`. Types: `paper`, `code`, `data`, `standard`, `existing tool`. `Used` needs the file and function in `where_in_our_code`.

---

Next to this: [Treatment](choose.md) · [Dose](dose.md)

*Research only. No clinician has reviewed it. Never use it for patient care.*

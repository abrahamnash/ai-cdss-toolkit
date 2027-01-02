# Risk and prognosis

**How likely is it, and is that high enough to act on?**

[All eleven tasks](README.md) · [Every decision of this kind](https://abrahamnash.github.io/clinical-decision-atlas/map/#estimate) · [Add something](#add-something)

## In the clinic

- **Respiratory ward, 11 am.** The resident is writing the discharge summary after a COPD flare-up. Open on the screen: past admissions, this week's blood gases, and the social history. [Is readmission likely enough after a COPD flare-up to arrange extra home support before discharge?](https://abrahamnash.github.io/clinical-decision-atlas/map/#pulmon-251) `pulmon-251`
- **Medical admissions, 7 pm.** The nurse and the admitting doctor have the new patient's problem list and home medicines open. Age 84, hearing aids, possible infection. [Is delirium likely enough to start a full prevention program for this new inpatient?](https://abrahamnash.github.io/clinical-decision-atlas/map/#medica-246) `medica-246`
- **Trauma meeting, 8 am.** The orthopedic team has the X-ray, the hemoglobin and last month's memory clinic letter open. [Is early death or confusion likely enough to put a hip fracture patient under shared geriatric care?](https://abrahamnash.github.io/clinical-decision-atlas/map/#orthop-249) `orthop-249`

## The tool

**In:** Facts already in the record: age, past admissions, results with their units.

**Out:** A chance, the line for acting, the three facts that moved it most, and what would change the answer.

```text
  The record                                        Our card
┌──────────────────────────────────────────────┐  ┌─────────────────────────────────┐
│ WARD 5B   74 y   F   made-up patient         │  │ Back in hospital within 30 days │
│                                              │  │                                 │
│ Problems    COPD, admitted day 4             │  │ 15 in 100                       │
│ Past year   4 admissions                     │  │ Line for acting: 25 in 100      │
│                                              │  │                                 │
│ Results     pCO2        50 mmHg   (35-45)  H │  │ + 4 admissions in the past year │
│             Walk test  300 m                 │  │ - 10 hours of help a week       │
│ Support     10 hours a week at home          │  │                                 │
│                                              │  │ A usual clinic visit is enough. │
│ Orders      [ Discharge today ]              │  │ Ask again if a fact changes.    │
└──────────────────────────────────────────────┘  └─────────────────────────────────┘
```

Made-up patient, made-up limits. The numbers come from our example.

[**Try the example**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/estimate/example/) · [Read the code](../../scaffolds/estimate/scaffold.py) · [What it scored](../../scaffolds/estimate/README.md)

## What it is built from

Many sources feed the record. The tool runs over it in three layers, and a screen sits on top.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 24, "rankSpacing": 28}}}%%
flowchart TB
  S["<b>Sources</b><br/>Notes, blood results, past admissions"] --> R["<b>The record</b><br/>Facts with units and dates"] --> T
  subgraph T["The tool"]
    direction LR
    A["<b>1 Works it out</b><br/>Logistic regression<br/>Boosted trees<br/>scikit-learn"] --> B["<b>2 Shows why</b><br/>SHAP values<br/>Counterfactuals"] --> C["<b>3 Puts it in words</b><br/>Our own fixed sentences"]
  end
  T --> V["<b>Screen</b><br/>A card in the record"] --> D(["<b>Extra support at home, or a usual visit?</b><br/>The clinician decides"])
  X["<b>Tests it</b><br/>Decision curves (net benefit)<br/>Deletion test<br/>Steady reasons<br/>Calibration error<br/>and 3 more"] -.-> T
  classDef default fill:transparent,stroke:#8b8b8b
  style T fill:transparent,stroke:#8b8b8b
```

### Used: this runs in our code today

| Layer | Source | What it gives | Where it runs |
| :--- | :--- | :--- | :--- |
| **Data** | [FHIR](https://hl7.org/fhir/) | The way hospital records share data. We read results, newest first, and ask again if the unit is not the one we expect | [`from_fhir`](../../scaffolds/project.py) |
|  | [Breast cancer in Rotterdam and Germany, Royston and Altman 2013](https://doi.org/10.1186/1471-2288-13-33) | Learn on 2,982 women in one country, test on 686 in another. Our tool failed two of its tests here. Its chances were 5.7 points off | [`breast`](../../scaffolds/real/run.py) |
| **1 Works it out** | [Logistic regression, Cox 1958](https://doi.org/10.1111/j.2517-6161.1958.tb00292.x) | Turns facts into a chance from 0 to 100%, with one weight per fact that anyone can read | [`readable`](../../cdss/ingredients.py) |
|  | [Boosted trees, Friedman 2001](https://doi.org/10.1214/aos/1013203451) | The strong but unreadable rival. It is used only when it clearly wins | [`black_box`](../../cdss/ingredients.py) |
|  | [scikit-learn](https://github.com/scikit-learn/scikit-learn) | Runs both models | [`black_box`](../../cdss/ingredients.py) |
| **2 Shows why** | [SHAP values, Lundberg and Lee 2017](https://arxiv.org/abs/1705.07874) | Splits one answer into a push up or down from each fact | [`Explainer.shap`](../../cdss/xai.py) |
|  | [Counterfactuals, Wachter 2017](https://arxiv.org/abs/1711.00399) | Finds the smallest change that would flip the answer | [`Explainer.counterfactual`](../../cdss/xai.py) |
| **Screen** | [CDS Hooks](https://cds-hooks.org/) | The doorway into the record: open a patient, and our answer comes back as a card | [`card`](../../scaffolds/project.py) |
| **Tests it** | [Decision curves (net benefit), Vickers and Elkin 2006](https://doi.org/10.1177/0272989X06295361) | Counts true finds, then takes off false alarms by how much you mind them. Shows if acting on the tool beats acting on everyone | [`net_benefit`](../../scaffolds/core.py) |
|  | [Deletion test, Petsiuk 2018](https://arxiv.org/abs/1806.07421) | Hides the top reasons and checks that the answer moves more than for random ones | [`deletion_test`](../../cdss/trust.py) |
|  | [Steady reasons, Alvarez-Melis and Jaakkola 2018](https://arxiv.org/abs/1806.08049) | Nudges the facts a little and checks that the top reason stays the same | [`steadiness`](../../cdss/trust.py) |
|  | [Calibration error, Naeini 2015](https://doi.org/10.1609/aaai.v29i1.9602) | The gap between the chance it gave and what happened. We cut people into ten groups of equal size | [`calibration`](../../scaffolds/core.py) |
|  | [Ranking score (AUC), Hanley and McNeil 1982](https://doi.org/10.1148/radiology.143.1.7063747) | How often someone with the problem is ranked above someone without it | [`auc`](../../scaffolds/core.py) |
|  | [Bootstrap ranges, Efron 1979](https://doi.org/10.1214/aos/1176344552) | Redraws the people many times to put an honest range on each score | [`bootstrap`](../../scaffolds/core.py) |
|  | [Distance from the crowd, Mahalanobis 1936](https://doi.org/10.1007/s13171-019-00164-5) | Spots a person whose mix of facts is rare, so the tool can warn that it is guessing | [`check_facts`](../../cdss/facts.py) |

## What shaped it

**Read:** these shaped our choices. None of their code is in ours.

| Layer | Source | What we took from it |
| :--- | :--- | :--- |
| **1 Works it out** | [No clear gain from machine learning, Christodoulou 2019](https://doi.org/10.1016/j.jclinepi.2019.02.004) | In fair comparisons, complex models ranked people no better. So ours must prove itself first |
|  | [COACH trial, Lee 2023](https://doi.org/10.1056/NEJMoa2211680) | A heart failure risk score tied to a clear plan and fast follow-up led to fewer deaths and admissions. So every line we draw has an action |
| **2 Shows why** | [Stop explaining black boxes, Rudin 2019](https://doi.org/10.1038/s42256-019-0048-x) | Why we start with a model people can read |
|  | [Limits of SHAP, Bilodeau 2024](https://doi.org/10.1073/pnas.2304406120) | Proof that these reasons can mislead. So we test them before showing them |
| **3 Puts it in words** | [Plain words against a chart, Hur 2025](https://doi.org/10.1038/s41746-025-01958-8) | 63 doctors followed advice more when a clinician's words went with the chart. Persuasive isn't the same as right, so our words are fixed and checked |
| **Tests it** | [A UK model in Canada, Qin with van der Schaar 2023](https://doi.org/10.1371/journal.pdig.0000179) | The ranking held up abroad and the action line did not. So both are checked at each new hospital |
|  | [How many people a test needs, Riley 2024](https://doi.org/10.1136/bmj-2023-074821) | Most outside tests are too small. Our floor of 100 events is the old rule of thumb, and this paper gives a better sum |
|  | [PROBAST+AI checklist, Moons 2025](https://doi.org/10.1136/bmj-2024-082505) | The questions a reviewer will ask about any risk model |

## Worth adding

Found, and not run by us yet.

### A stronger engine, or an idea for one

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [TabICL](https://github.com/soda-inria/tabicl) | A ready-trained model for small tables | Any use, with credit (BSD-3-Clause) |
| [AutoPrognosis, van der Schaar lab](https://github.com/vanderschaarlab/autoprognosis) | Builds and compares many risk models at once. A strong rival for our readable one | Any use, with credit (Apache-2.0) |
| [scikit-survival](https://github.com/sebp/scikit-survival) | For "how long", when some people were not followed to the end | Any use, but share your changes (GPL-3.0) |
| [RiskSLIM, Ustun lab](https://github.com/ustunb/riskslim) | Writes the model as a small points score you could keep on a card | Any use, with credit (BSD-3-Clause) |
| [MAPIE](https://github.com/scikit-learn-contrib/MAPIE) | Adds an honest "not sure" to any model | Any use, with credit (BSD-3-Clause) |
| [Conformal prediction, Angelopoulos and Bates 2021](https://arxiv.org/abs/2107.07511) | Lists every answer that can't be ruled out. Already written in cdss/ingredients.py, and this tool doesn't show it yet | Read it and cite it |

### A way to show reasons, and to say them

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [InterpretML](https://github.com/interpretml/interpret) | Strong boosted trees drawn as one curve per fact, which clinicians can read and edit | Any use, with credit (MIT) |
| [PECLIDES Neuro, Müller and Liò 2020](https://doi.org/10.3389/frai.2020.00023) | Pulls if-then rules out of a forest, and keeps more of those built on facts the clinician trusts | Read it and cite it |
| [AgentScore, van der Schaar lab](https://github.com/vanderschaarlab/agentscore-official) | A language model suggests bedside rules, and plain statistics decide which ones stay | Ask the authors first (no licence file, our list says MIT) |
| [SHAP narrative metrics, Antwerp](https://github.com/ADMAntwerp/SHAPnarrative-metrics) | Scores how faithfully a language model retells the reasons | Any use, with credit (MIT) |

### A better test, screen or link to the record

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [LOINC codes](https://loinc.org/) | One number for each lab test and vital sign. Every fact in config.json still needs its code | Read the terms first (Own free licence) |
| [Seismometer, Epic](https://github.com/epic-open-source/seismometer) | Checks a risk model on your own hospital's patients before launch | Any use, with credit (BSD-3-Clause) |

## Data to train it

**The table must hold:** One row per person: the facts as they were on the day of the decision, and whether the event happened. A date, so the newest people can be kept back for the test. At least 100 people who had the event.

| Dataset | What is in it | Can I build on it? |
| :--- | :--- | :--- |
| [Breast cancer in Rotterdam and Germany, Royston and Altman 2013](https://doi.org/10.1186/1471-2288-13-33) **Used** | Learn on 2,982 women in one country, test on 686 in another. Our tool failed two of its tests here. Its chances were 5.7 points off | Any use, but share your changes (GPL-3.0, through Rdatasets) |
| [Diabetes in 130 US hospitals](https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008) | Hospital stays with tests, drugs and return within 30 days, 1999 to 2008 | Any use, with credit (CC BY 4.0) |
| [MIMIC-IV](https://physionet.org/content/mimiciv/) | Full records from one US hospital: tests, drugs, vital signs and deaths | Research only (PhysioNet, training and agreement) |

**What nobody has:** A recent, open table for COPD discharge that holds help at home and walking distance. We didn't find one.

[Search all 22,834 datasets](https://abrahamnash.github.io/ai-cdss-toolkit/open-data/catalog/)

## What's missing

Pick one. The sizes are our guesses.

1. **Show "not sure" on the card.** About a day.
   - **Look in:** `RiskNow.still_possible` in cdss/ingredients.py. The limits are already worked out when the tool learns.
   - **Search for:** `conformal prediction binary classifier`
   - **Good looks like:** When both answers are still possible, `decide` says so, and a test covers it.
   - **How to add it:** Change scaffolds/estimate/scaffold.py, then move the conformal prediction row to `Used`.
2. **Fix the chances at the new hospital.** About a day.
   - **Look in:** The German breast cancer table in scaffolds/real/run.py, where the tool was 5.7 points off.
   - **Search for:** `logistic recalibration external validation`
   - **Good looks like:** The gap falls under 5 points, on people not used for the fix.
   - **How to add it:** A small `refit` step, with its paper as a new `Used` row.
3. **Race TabICL against our readable model.** About a day.
   - **Look in:** The same breast cancer tables.
   - **Search for:** `TabICL predict_proba example`
   - **Good looks like:** A line in the results that says which one won, and by how much. Losing is a good answer too.
   - **How to add it:** Change the row's `use` to `Used` only if it stays in the code.
4. **Find an open table for coming back to hospital.** About an hour.
   - **Look in:** Zenodo, Dryad, Figshare and the paper's own data statement.
   - **Search for:** `COPD readmission dataset CC BY`
   - **Good looks like:** Past admissions, blood gases and return within 30 days, one row per stay.
   - **How to add it:** Add a row to sources.csv with type `data`, and use `Worth adding`.

## Add something

1. Open [`sources.csv`](https://github.com/abrahamnash/ai-cdss-toolkit/edit/main/library/by-task/sources.csv) and copy this row under the other `estimate` rows:

```csv
estimate,data,data,Name of the dataset,https://doi.org/10.1234/example,Worth adding,"What is in it, in one plain line",,CC BY 4.0,"Any use, with credit",link opened 2027-01-31
```

2. Run `python library/by-task/build.py`. This page changes.
3. Open a pull request. [How we check it](../../CONTRIBUTING.md).

The columns, in order: `task`, `type`, `layer`, `name`, `link`, `use`, `what_it_gives`, `where_in_our_code`, `licence`, `can_i_build_on_it`, `checked`.

Layers: `data`, `1 works it out`, `2 shows why`, `3 puts it in words`, `screen`, `tests it`. Types: `paper`, `code`, `data`, `standard`, `existing tool`. `Used` needs the file and function in `where_in_our_code`.

---

Next to this: [Investigation](test.md)

*Research only. No clinician has reviewed it. Never use it for patient care.*

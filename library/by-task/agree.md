# Consent and goals of care

**What does this person want?**

[All eleven tasks](README.md) · [Every decision of this kind](https://abrahamnash.github.io/clinical-decision-atlas/map/#agree) · [Add something](#add-something)

## In the clinic

- **Kidney clinic, 2:30 pm.** A long visit. The nurse has the kidney trend, a note about work and travel, and the two options open, turned towards the patient. [Choose home dialysis or in-center hemodialysis for a patient starting dialysis?](https://abrahamnash.github.io/clinical-decision-atlas/map/#nephro-054) `nephro-054`
- **Orthopedic ward, 7 pm.** Surgery is tomorrow. The doctor has the frailty score, the memory clinic letter and an empty treatment limits form open. [Agree limits on CPR and intensive care before hip fracture surgery when risk of death is high?](https://abrahamnash.github.io/clinical-decision-atlas/map/#geriat-259) `geriat-259`
- **Heart team meeting, 1 pm.** The scan of the valve is open. Nobody has written down what the patient hopes for. [Offer valve replacement or palliative care to a very frail person with severe aortic stenosis?](https://abrahamnash.github.io/clinical-decision-atlas/map/#cardio-164) `cardio-164`

## The tool

**In:** A few "would you rather" answers from the person, and what each option brings, from trials.

**Out:** What matters most to them, which option fits it, and how sure that is. Their own words always win.

```text
  The record                                Our card
┌──────────────────────────────────────┐  ┌──────────────────────────────────┐
│ KIDNEY CLINIC   61 y   F   made-up   │  │ What matters most to her:        │
│                                      │  │ 1  being able to travel          │
│ Problems   Kidney failure, stage 5   │  │ 2  staff close by                │
│ Trend      eGFR  14 > 11 > 9 mL/min  │  │                                  │
│ Social     Works part-time, travels  │  │ Fits best:                       │
│ Capacity   Can decide          [x]   │  │ Home by night    66 of 100       │
│                                      │  │ At a center      34 of 100       │
│ Question 3 of up to 8                │  │                                  │
│   A lot more free days, or a bit     │  │ Both could fit. Talk it through. │
│   less equipment at home?            │  │                                  │
│   ( free days )   ( less equipment ) │  │                                  │
└──────────────────────────────────────┘  └──────────────────────────────────┘
```

Made-up patient, made-up limits. The numbers come from our example.

[**Try the example**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/agree/example/) · [Read the code](../../scaffolds/agree/scaffold.py) · [What it scored](../../scaffolds/agree/README.md)

## What it is built from

Many sources feed the record. The tool runs over it in three layers, and a screen sits on top.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 24, "rankSpacing": 28}}}%%
flowchart TB
  S["<b>Sources</b><br/>The person, family, earlier wishes"] --> R["<b>The record</b><br/>Their answers, in their words"] --> T
  subgraph T["The tool"]
    direction LR
    A["<b>1 Works it out</b><br/>Choice models<br/>Learning from a few answers<br/>EM algorithm<br/>Picking the best next question<br/>and 1 more"] --> B["<b>2 Shows why</b><br/>How often does each option win? Lahdelma 1998"] --> C["<b>3 Puts it in words</b><br/>Our own fixed questions and sentences"]
  end
  T --> V["<b>Screen</b><br/>Turned towards the patient"] --> D(["<b>What fits this person?</b><br/>The clinician decides"])
  X["<b>Tests it</b><br/>Bootstrap ranges"] -.-> T
  classDef default fill:transparent,stroke:#8b8b8b
  style T fill:transparent,stroke:#8b8b8b
```

### Used: this runs in our code today

| Layer | Source | What it gives | Where it runs |
| :--- | :--- | :--- | :--- |
| **1 Works it out** | [Choice models, McFadden 1974](https://eml.berkeley.edu/reprints/mcfadden/zarembka.pdf) | A few "would you rather" answers show how much each thing weighs for a person | [`Tool.update`](../../scaffolds/agree/scaffold.py) |
|  | [Learning from a few answers, MacKay 1992](https://doi.org/10.1162/neco.1992.4.5.720) | Updates the best guess after each answer, and keeps track of how unsure it is | [`Tool.update`](../../scaffolds/agree/scaffold.py) |
|  | [EM algorithm, Dempster 1977](https://doi.org/10.1111/j.2517-6161.1977.tb01600.x) | Learns from past people where to start with a new one | [`Tool.fit`](../../scaffolds/agree/scaffold.py) |
|  | [Picking the best next question, Chaloner and Verdinelli 1995](https://doi.org/10.1214/ss/1177009939) | Asks the question whose answer is hardest to guess, so fewer are needed | [`Tool.next_question`](../../scaffolds/agree/scaffold.py) |
|  | [NumPy](https://github.com/numpy/numpy) | Does all the sums | [`Tool.update`](../../scaffolds/agree/scaffold.py) |
| **2 Shows why** | [How often does each option win? Lahdelma 1998](https://doi.org/10.1016/S0377-2217(97)00163-X) | Tries thousands of ways to read the answers, and counts which option fits best | [`Tool.leaning`](../../scaffolds/agree/scaffold.py) |
| **Tests it** | [Bootstrap ranges, Efron 1979](https://doi.org/10.1214/aos/1176344552) | Redraws the people many times to put an honest range on each score | [`bootstrap`](../../scaffolds/core.py) |

## What shaped it

**Read:** these shaped our choices. None of their code is in ours.

| Layer | Source | What we took from it |
| :--- | :--- | :--- |
| **1 Works it out** | [PETRUSHKA trial, Cipriani 2026](https://doi.org/10.1001/jama.2026.1327) | A tool that weighs the person's own worries kept more people on treatment |
| **Screen** | [Decision aids, Cochrane review, Stacey 2024](https://doi.org/10.1002/14651858.CD001431.pub6) | People feel better informed and clearer about what matters to them. The strongest evidence behind this tool |
|  | [Cards for choosing an antidepressant, LeBlanc 2015](https://doi.org/10.1001/jamainternmed.2015.5214) | One card per worry, used together in the visit. Better choices in the same time, and no change in depression |
|  | [Showing a chance to people, Ancker 2025](https://doi.org/10.1177/23814683241255333) | Studies rarely agree on the best way. So test our screens with real patients |

## Worth adding

Found, and not run by us yet.

### A stronger engine, or an idea for one

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [Biogeme](https://github.com/michelbierlaire/biogeme) | The full toolkit for choice studies. Would allow "neither" and more than two options | Any use, with credit (MIT) |
| [Selective preference aggregation, Ustun lab](https://github.com/ustunb/spa) | Combines the wishes of several people, and says so when they disagree. For families | Any use, with credit (MIT) |
| [PreliZ](https://github.com/arviz-devs/preliz) | Turns what an expert believes into numbers, for a fairer starting point | Any use, with credit (Apache-2.0) |
| [What people want from dialysis, Walker 2018](https://doi.org/10.2215/CJN.06830617) | 143 people facing dialysis traded time, survival and freedom. Real numbers for our example | Read it and cite it |
| [Adaptive questions, Toubia 2004](https://doi.org/10.1509/jmkr.41.1.116.25082) | A sharper way to pick the next question, from marketing | Read it and cite it |

### A way to show reasons, and to say them

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [Some things come first, Hüyük with van der Schaar 2022](https://arxiv.org/abs/2202.10153) | For people who won't trade one thing at all. Our weights can't say that yet | Read it and cite it |
| [PreA chatbot trial, Tao 2026](https://doi.org/10.1038/s41591-025-04176-7) | A chatbot that talks with the person before they see the specialist. Tested in a randomized trial | Read it and cite it |

### A better test, screen or link to the record

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [Choice exercises inside decision aids, Weernink 2018](https://doi.org/10.1177/0272989X18765185) | What others built: 4 to 8 things that matter, with questions that adapt. Patients liked it, and staff time was the barrier | Read it and cite it |

## Data to train it

**The table must hold:** Past choices: who, which two options they saw, and which one they took. Then what each real option brings, from trials.

| Dataset | What is in it | Can I build on it? |
| :--- | :--- | :--- |
| [What matters to older adults, Groningen](https://doi.org/10.34894/UIFAMX) | Real choices by older Dutch adults about treatment, independence and cost. Open today | Any use, with credit (CC BY 4.0) |
| [Bowel screening choices, Cambridge](https://www.repository.cam.ac.uk/items/5ef07aba-c8dc-4bf6-ad63-fb09fb3d9f26) | 1,196 UK adults, two options per question, in a spreadsheet. Open today | Any use, with credit (CC BY 4.0) |
| [HIV care choices, Kenya](https://datadryad.org/dataset/doi:10.5061/dryad.crjdfn37g) | 242 patients and seven things that matter, from opening hours to staff attitude | Read the terms first (Dryad terms) |
| [Metastatic breast cancer choices, Edinburgh](https://www.research.ed.ac.uk/en/datasets/infobc-discrete-choice-experiment-data/) | 113 patients trading longer life against side effects | Read the terms first (Not stated on the page) |

**What nobody has:** Open choice data from people facing dialysis. Studies exist, such as Walker 2018, and we found no open file.

[Search all 22,834 datasets](https://abrahamnash.github.io/ai-cdss-toolkit/open-data/catalog/)

## What's missing

Pick one. The sizes are our guesses.

1. **Run it on real choices by older adults.** About a day.
   - **Look in:** The Groningen set above. Open today, free to use with credit.
   - **Search for:** `discrete choice experiment older adults treatment decision DataverseNL`
   - **Good looks like:** Asking beats assuming: it guesses a person's last two choices better than the average would.
   - **How to add it:** A new function in scaffolds/real/run.py.
2. **Do the same with the Cambridge bowel screening set.** About a day.
   - **Look in:** Cambridge's repository. 1,196 people, two options per question.
   - **Search for:** `STRAT-BCS discrete choice experiment`
   - **Good looks like:** The same gate, on a second group of people.
   - **How to add it:** The same function, with a second table.
3. **Fill in what each dialysis option truly brings.** A week or more.
   - **Look in:** Trials, kidney registries and patient groups.
   - **Search for:** `home versus in-center hemodialysis survival quality of life review`
   - **Good looks like:** A number, a range and a source for each thing that matters.
   - **How to add it:** `option_brings` and `brings_source` in config.json.
4. **Test the questions with five patients.** A week or more.
   - **Look in:** A patient group, with ethics advice first.
   - **Search for:** `think-aloud interview decision aid`
   - **Good looks like:** Did the questions make sense? Did the result feel like them?.
   - **How to add it:** Notes with no names, in docs/plans.

## Add something

1. Open [`sources.csv`](https://github.com/abrahamnash/ai-cdss-toolkit/edit/main/library/by-task/sources.csv) and copy this row under the other `agree` rows:

```csv
agree,data,data,Name of the dataset,https://doi.org/10.1234/example,Worth adding,"What is in it, in one plain line",,CC BY 4.0,"Any use, with credit",link opened 2027-01-31
```

2. Run `python library/by-task/build.py`. This page changes.
3. Open a pull request. [How we check it](../../CONTRIBUTING.md).

The columns, in order: `task`, `type`, `layer`, `name`, `link`, `use`, `what_it_gives`, `where_in_our_code`, `licence`, `can_i_build_on_it`, `checked`.

Layers: `data`, `1 works it out`, `2 shows why`, `3 puts it in words`, `screen`, `tests it`. Types: `paper`, `code`, `data`, `standard`, `existing tool`. `Used` needs the file and function in `where_in_our_code`.

---

Next to this: [Safety and eligibility](check.md) · [Beds and waiting lists](allocate.md)

*Research only. No clinician has reviewed it. Never use it for patient care.*

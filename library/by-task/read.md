# Diagnosis

**What does this scan, trace or note show?**

[All eleven tasks](README.md) · [Every decision of this kind](https://abrahamnash.github.io/clinical-decision-atlas/map/#read) · [Add something](#add-something)

## In the clinic

- **Radiology reading room, 4 pm.** The list holds 60 films. The radiologist has the worklist, the request text and one flagged film open. [Read this adult chest X-ray ahead of the queue for a possible collapsed lung or free air?](https://abrahamnash.github.io/clinical-decision-atlas/map/#radiol-044) `radiol-044`
- **Clinic, 10 am.** A tracing has just been done. The doctor has the computer's reading, the tracing and last year's tracing side by side. [Confirm or override the computer reading when an ECG suggests an arrhythmia?](https://abrahamnash.github.io/clinical-decision-atlas/map/#cardio-005) `cardio-005`
- **Intensive care, 1 am.** A breathing tube was placed ten minutes ago. The resident has the new chest film and the oxygen trend open. [Is the breathing tube correctly placed on chest X-ray, or should it be moved?](https://abrahamnash.github.io/clinical-decision-atlas/map/#critic-011) `critic-011`

## The tool

**In:** One picture or trace.

**Out:** Finding there, not there, or "can't tell", with the spot that mattered most.

```text
  The record                                 Our card
┌───────────────────────────────────────┐  ┌────────────────────────────────┐
│ READING LIST   4 pm   60 waiting      │  │ Suspicious spot: over 99%      │
│                                       │  │ Where: top center              │
│ > Chest film   58 y   short of breath │  │                                │
│   Chest film   71 y   follow-up       │  │ It learned to miss no more     │
│   Hand film    34 y   fall            │  │ than 10 in 100.                │
│                                       │  │                                │
│      +----------------+               │  │ Look at the marked place       │
│      |      [X]       |               │  │ yourself, then confirm.        │
│      |                |               │  │                                │
│      |                |               │  │ This tool looks for one thing. │
│      +----------------+               │  │                                │
└───────────────────────────────────────┘  └────────────────────────────────┘
```

Made-up patient, made-up limits. The numbers come from our example.

[**Try the example**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/read/example/) · [Read the code](../../scaffolds/read/scaffold.py) · [What it scored](../../scaffolds/read/README.md)

## What it is built from

Many sources feed the record. The tool runs over it in three layers, and a screen sits on top.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 24, "rankSpacing": 28}}}%%
flowchart TB
  S["<b>Sources</b><br/>X-ray, scan, heart tracing"] --> R["<b>The record</b><br/>One picture, and why it was asked for"] --> T
  subgraph T["The tool"]
    direction LR
    A["<b>1 Works it out</b><br/>Edge and spot finding<br/>Logistic regression<br/>SciPy<br/>scikit-learn"] --> B["<b>2 Shows why</b><br/>Cover and compare"] --> C["<b>3 Puts it in words</b><br/>Our own fixed sentences"]
  end
  T --> V["<b>Screen</b><br/>A mark on the picture"] --> D(["<b>Read now, or keep the order?</b><br/>The clinician decides"])
  X["<b>Tests it</b><br/>Pointing game<br/>Calibration error<br/>Ranking score (AUC)<br/>Bootstrap ranges"] -.-> T
  classDef default fill:transparent,stroke:#8b8b8b
  style T fill:transparent,stroke:#8b8b8b
```

### Used: this runs in our code today

| Layer | Source | What it gives | Where it runs |
| :--- | :--- | :--- | :--- |
| **1 Works it out** | [Edge and spot finding, Marr and Hildreth 1980](https://doi.org/10.1098/rspb.1980.0020) | Subtracts two blurred copies of a picture, so a soft round spot stands out | [`small_eye`](../../scaffolds/read/scaffold.py) |
|  | [Logistic regression, Cox 1958](https://doi.org/10.1111/j.2517-6161.1958.tb00292.x) | Turns what the eye measured into a chance | [`Tool.fit`](../../scaffolds/read/scaffold.py) |
|  | [SciPy](https://github.com/scipy/scipy) | Blurs and measures the picture | [`small_eye`](../../scaffolds/read/scaffold.py) |
|  | [scikit-learn](https://github.com/scikit-learn/scikit-learn) | Runs the model on top of the eye | [`Tool.fit`](../../scaffolds/read/scaffold.py) |
| **2 Shows why** | [Cover and compare, Zeiler and Fergus 2014](https://doi.org/10.1007/978-3-319-10590-1_53) | Covers one patch at a time. Where the chance drops most is where the tool is looking | [`Tool.where`](../../scaffolds/read/scaffold.py) |
| **Tests it** | [Pointing game, Zhang 2017](https://doi.org/10.1007/s11263-017-1059-x) | Checks that the spot the tool cares about sits on the real finding | [`Tool.test`](../../scaffolds/read/scaffold.py) |
|  | [Calibration error, Naeini 2015](https://doi.org/10.1609/aaai.v29i1.9602) | The gap between the chance it gave and what happened. We cut people into ten groups of equal size | [`calibration`](../../scaffolds/core.py) |
|  | [Ranking score (AUC), Hanley and McNeil 1982](https://doi.org/10.1148/radiology.143.1.7063747) | How often someone with the problem is ranked above someone without it | [`auc`](../../scaffolds/core.py) |
|  | [Bootstrap ranges, Efron 1979](https://doi.org/10.1214/aos/1176344552) | Redraws the people many times to put an honest range on each score | [`bootstrap`](../../scaffolds/core.py) |

## What shaped it

**Read:** these shaped our choices. None of their code is in ours.

| Layer | Source | What we took from it |
| :--- | :--- | :--- |
| **1 Works it out** | [nnU-Net still hard to beat, Isensee 2024](https://doi.org/10.1007/978-3-031-72114-4_47) | New image models often win only because the race was unfair. Its own makers ran this test |
| **2 Shows why** | [Heat maps often miss, Arun 2021](https://doi.org/10.1148/ryai.2021200267) | Common heat maps were poor at finding the lesion. So ours is checked against a box drawn by a person |
|  | [Pictures of reasons didn't protect doctors, Jabbour 2023](https://doi.org/10.1001/jama.2023.22295) | With a biased AI, doctors got worse, and heat maps didn't help. So "look at the marked place yourself" is a step |
|  | [Sanity checks for heat maps, Adebayo 2018](https://arxiv.org/abs/1810.03292) | Some heat maps look the same after the model is scrambled. Our version of this check is in cdss/trust.py |
| **3 Puts it in words** | [Simpler scan reports, Prucker 2025](https://doi.org/10.1148/radiol.251844) | People with cancer understood a rewritten report better, and about 6% of reports held an error. So rewriting needs a check |
| **Screen** | [LungIMPACT trial, Woznitza 2026](https://doi.org/10.1038/s41591-026-04253-5) | Moving flagged chest X-rays up the queue changed nothing for lung cancer. Order alone isn't enough |
| **Tests it** | [Pitfalls of "not sure" on images, Mehrtens 2025](https://arxiv.org/abs/2506.18162) | Promises about doubt break when the scanner or the patients change. So our limits must be set again on site |

## Worth adding

Found, and not run by us yet.

### A stronger engine, or an idea for one

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [MONAI](https://github.com/Project-MONAI/MONAI) | The standard toolkit for medical images: loading, training and testing | Any use, with credit (Apache-2.0) |
| [nnU-Net, DKFZ](https://github.com/MIC-DKFZ/nnUNet) | Outlines almost anything in a scan, and tunes itself | Any use, with credit (Apache-2.0) |
| [TorchXRayVision](https://github.com/mlmed/torchxrayvision) | Ready-trained chest X-ray models. The first one to try as our `eye` | Read the terms first (Apache-2.0, with some parts different) |
| [DINOv2](https://github.com/facebookresearch/dinov2) | A general eye that already knows shapes, so few examples are needed | Any use, with credit (Apache-2.0) |
| [CXR Foundation, Google](https://github.com/google-health/cxr-foundation) | Turns a chest X-ray into numbers a small model can learn from | Read the terms first (Apache-2.0 code, own terms for the model) |
| [UNI, Mahmood lab](https://github.com/mahmoodlab/UNI) | Reads tissue slides | Research only (CC BY-NC-ND 4.0) |

### A way to show reasons, and to say them

| Source | What it would add | Can I build on it? |
| :--- | :--- | :--- |
| [Concept embedding models, Cambridge](https://github.com/mateoespinosa/cem) | Answers through signs a doctor can name. Correct one, and the answer follows | Any use, with credit (MIT) |
| [PyTorch Concepts, Liò group and others](https://github.com/pyc-team/pytorch_concepts) | A toolbox for building models that think in named signs | Any use, with credit (Apache-2.0) |
| [Concept bottlenecks, Koh 2020](https://arxiv.org/abs/2007.04612) | The paper that began it. Name the signs first, then the answer | Read it and cite it |
| [VeriFact, Stanford](https://github.com/philipchung/verifact) | Checks each sentence of a written report against the record | Any use, with credit (MIT) |

## Data to train it

**The table must hold:** One row per picture: the file, whether the finding is there, and a box around it drawn by a person. Patient number, date and scanner, so the test is fair.

| Dataset | What is in it | Can I build on it? |
| :--- | :--- | :--- |
| [RSNA pneumonia challenge](https://www.kaggle.com/competitions/rsna-pneumonia-detection-challenge) | About 30,000 chest X-rays with boxes drawn by radiologists. It fits our `box` column | Read the terms first (Competition terms) |
| [NIH ChestX-ray14](https://nihcc.app.box.com/v/ChestXray-NIHCC) | 112,120 chest X-rays with labels read from the reports by software, collapsed lung among them | Read the terms first (Free, credit asked) |
| [PTB-XL](https://physionet.org/content/ptb-xl/) | 21,799 heart tracings, each read by a cardiologist. Works as a trace in our table | Any use, with credit (CC BY 4.0) |
| [MedMNIST](https://medmnist.com) | 18 small picture sets for a first try on a laptop | Read the terms first (CC BY 4.0, one part research only) |

**What nobody has:** An open set of chest films with collapsed lungs boxed, the time each waited, and what happened next.

[Search all 22,834 datasets](https://abrahamnash.github.io/ai-cdss-toolkit/open-data/catalog/)

## What's missing

Pick one. The sizes are our guesses.

1. **Give it a real eye.** About a day.
   - **Look in:** `Tool.eye` in scaffolds/read/scaffold.py. Any function that turns a picture into numbers fits.
   - **Search for:** `torchxrayvision features example`
   - **Good looks like:** The tool runs on real chest films and keeps all its gates. Report the gates that fail.
   - **How to add it:** Set `eye`, add the package as an optional extra, and change the row to `Used`.
2. **Run it on films with boxes.** About a day.
   - **Look in:** The RSNA pneumonia set, which has boxes drawn by radiologists.
   - **Search for:** `RSNA pneumonia detection bounding boxes`
   - **Good looks like:** "Does it look in the right place?" answered on real people.
   - **How to add it:** A new function in scaffolds/real/run.py. Totals only, never the pictures.
3. **Open hospital image files.** About an hour.
   - **Look in:** `Tool.open` reads PNG, JPG and NumPy. Hospitals use DICOM.
   - **Search for:** `pydicom read pixel array`
   - **Good looks like:** A DICOM file opens, and nothing that names the patient is kept.
   - **How to add it:** A few lines in `Tool.open`, with a made-up file as the test.
4. **Find boxed films of collapsed lungs.** About an hour.
   - **Look in:** Zenodo, PhysioNet, The Cancer Imaging Archive.
   - **Search for:** `pneumothorax chest x-ray segmentation dataset license`
   - **Good looks like:** Outlines by people, a clear licence, more than one hospital.
   - **How to add it:** Add a row to sources.csv with type `data`, and use `Worth adding`.

## Add something

1. Open [`sources.csv`](https://github.com/abrahamnash/ai-cdss-toolkit/edit/main/library/by-task/sources.csv) and copy this row under the other `read` rows:

```csv
read,data,data,Name of the dataset,https://doi.org/10.1234/example,Worth adding,"What is in it, in one plain line",,CC BY 4.0,"Any use, with credit",link opened 2027-01-31
```

2. Run `python library/by-task/build.py`. This page changes.
3. Open a pull request. [How we check it](../../CONTRIBUTING.md).

The columns, in order: `task`, `type`, `layer`, `name`, `link`, `use`, `what_it_gives`, `where_in_our_code`, `licence`, `can_i_build_on_it`, `checked`.

Layers: `data`, `1 works it out`, `2 shows why`, `3 puts it in words`, `screen`, `tests it`. Types: `paper`, `code`, `data`, `standard`, `existing tool`. `Used` needs the file and function in `where_in_our_code`.

---

Next to this: [Investigation](test.md) · [Treatment](choose.md)

*Research only. No clinician has reviewed it. Never use it for patient care.*

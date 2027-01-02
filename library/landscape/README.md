# Who is working on it

[← The library](../README.md)

**Studies, open code and datasets for each specialty.** Collected by computer on 31 December 2026 and sorted by keyword. Being listed doesn't mean a tool works.

<!-- auto:numbers -->
**1,311 studies running now. 1,294 open projects, each from a published paper. 484 open datasets. 80 countries.**
<!-- /auto:numbers -->

**[See the studies on a map](https://abrahamnash.github.io/clinical-decision-atlas/map/hospitals.html).** It shows the 1,294 studies with a known place, which happens to match the number of open projects.

## What stands out

- **The work and the need don't match.** Most decisions ask what to choose: a test or a treatment. Only 22 of the open projects come from a paper about choosing. Most are about seeing, such as finding a tumor on a scan.
- **Few projects do the whole job.** <!-- auto:layers -->
Of the 1,294 projects, 17% mention a prediction and the reasons for it. Only **27** (2%) also put the answer into words. And **754** (58%) have no licence we could find, so nobody may build on them without asking.
<!-- /auto:layers -->
- **Most open datasets are small.** Of the 239 that give a number of people, half have about 150 or fewer.

To find code for one clinical task, start with [the library by task](../by-task/README.md).

## By specialty

<!-- auto:gaps -->
| Specialty | Studies running | Open projects | Open datasets |
| :--- | ---: | ---: | ---: |
| [Oncology](specialties/oncology.md) | 234 | 148 | 44 |
| [Cardiology](specialties/cardiology.md) | 198 | 75 | 44 |
| [Gastroenterology and liver](specialties/gastroenterology-and-liver.md) | 141 | 65 | 32 |
| [Neurology and stroke](specialties/neurology-and-stroke.md) | 71 | 93 | 73 |
| [Endocrinology and diabetes](specialties/endocrinology-and-diabetes.md) | 65 | 11 | 13 |
| [Radiology](specialties/radiology.md) | 65 | 359 | 119 |
| [Obstetrics and gynecology](specialties/obstetrics-and-gynecology.md) | 63 | 25 | 13 |
| [Pulmonology and sleep](specialties/pulmonology-and-sleep.md) | 58 | 36 | 19 |
| [Psychiatry and addiction](specialties/psychiatry-and-addiction.md) | 57 | 27 | 17 |
| [Ophthalmology](specialties/ophthalmology.md) | 53 | 51 | 36 |
| [Anesthesia and pain](specialties/anesthesia-and-pain.md) | 52 | 6 | 5 |
| [Urology](specialties/urology.md) | 48 | 23 | 12 |
| [Neurosurgery and spine](specialties/neurosurgery-and-spine.md) | 44 | 35 | 22 |
| [Dental and oral health](specialties/dental-and-oral-health.md) | 37 | 3 | 16 |
| [Nephrology](specialties/nephrology.md) | 35 | 9 | 2 |
| [Geriatrics and palliative care](specialties/geriatrics-and-palliative-care.md) | 34 | 6 | 9 |
| [General surgery and trauma](specialties/general-surgery-and-trauma.md) | 33 | 15 | 13 |
| [Emergency medicine](specialties/emergency-medicine.md) | 31 | 7 | 3 |
| [Rehabilitation medicine](specialties/rehabilitation-medicine.md) | 31 | 6 | 23 |
| [Pediatrics and newborn care](specialties/pediatrics-and-newborn-care.md) | 29 | 8 | 10 |
| [Infectious disease](specialties/infectious-disease.md) | 28 | 79 | 11 |
| [Orthopedics and sports medicine](specialties/orthopedics-and-sports-medicine.md) | 28 | 16 | 17 |
| [Hematology and transfusion](specialties/hematology-and-transfusion.md) | 20 | 10 | 3 |
| [Critical care](specialties/critical-care.md) | 19 | 19 | 16 |
| [Dermatology](specialties/dermatology.md) | 19 | 13 | 5 |
| [Medication safety and care transitions](specialties/medication-safety-and-care-transitions.md) | 19 | 29 | 5 |
| [Nutrition and obesity medicine](specialties/nutrition-and-obesity-medicine.md) | 17 | 2 | 0 |
| [Primary care and prevention](specialties/primary-care-and-prevention.md) | 16 | 0 | 0 |
| [Plastic surgery and burns](specialties/plastic-surgery-and-burns.md) | 14 | 5 | 1 |
| [Genetics and rare disease](specialties/genetics-and-rare-disease.md) | 13 | 125 | 9 |
| [Ear, nose and throat](specialties/ear-nose-and-throat.md) | 12 | 6 | 4 |
| [Heart, chest and vascular surgery](specialties/heart-chest-and-vascular-surgery.md) | 8 | 1 | 1 |
| [Pathology and laboratory](specialties/pathology-and-laboratory.md) | 8 | 46 | 21 |
| [Rheumatology](specialties/rheumatology.md) | 8 | 4 | 1 |
| [Toxicology and poisoning](specialties/toxicology-and-poisoning.md) | 3 | 2 | 1 |
| [Public health, travel and occupational medicine](specialties/public-health-travel-and-occupational-medicine.md) | 2 | 0 | 3 |
| [Allergy and immunology](specialties/allergy-and-immunology.md) | 0 | 1 | 0 |
<!-- /auto:gaps -->

A study can count in two specialties. A zero means our search found none.

## The lists

| File | Holds |
| :--- | :--- |
| [`trials.csv`](data/trials.csv), [`sites.csv`](data/sites.csv) | Every study, and where it runs |
| [`code.csv`](data/code.csv) | Open projects from papers, and the best-known tools for each layer |
| [`datasets_core.csv`](data/datasets_core.csv) | The main datasets: size, access, what each is good for, and its limit |
| [`datasets.csv`](data/datasets.csv) | Datasets from papers |
| [`three_layers.csv`](data/three_layers.csv) | The closest works to a full tool: a prediction, its reasons, and plain words |

## How far to trust it

In a sample of 50 studies, about 9 in 10 were sorted sensibly, and about 1 in 15 weren't really AI. It misses code that no paper links to, hospitals that use AI without registering a study, and most company products.

To rebuild this page, run `python library/landscape/scripts/build.py`.

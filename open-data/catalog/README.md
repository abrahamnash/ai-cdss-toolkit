# The full catalog

**7,325 medical datasets in one table, with the repeats removed.** They come from 127 public lists and two searches of our own. It holds links, not patient data.

**[Search it on the web](https://abrahamnash.github.io/ai-cdss-toolkit/open-data/catalog/)** by specialty, kind and licence, or open [`catalog.csv`](catalog.csv).

## What is in it

| Kind | Datasets | Any use with credit |
| --- | ---: | ---: |
| Scans and pictures | 2,145 | 356 |
| Brain research studies, often of healthy volunteers | 1,837 | 1,763 |
| Treatment trials | 827 | 78 |
| Patient data from single studies, often small | 637 | 103 |
| UK records, by request | 603 | 0 |
| Body signals, such as heart tracings | 534 | 161 |
| Notes, reports and questions | 157 | 1 |
| Other health research | 155 | 0 |
| Surveys, claims and registries | 141 | 6 |
| Long follow-up of the same people, and registries | 89 | 0 |
| Hospital records | 88 | 10 |
| Genes, cells and lab | 70 | 9 |
| Everything else | 42 | 3 |

**If you want to build a product:** data you may freely build on is mostly scans and body signals. Of the 88 sets of hospital records, 10 are marked for any use. The most useful are:

- **Antibiotic resistance records** from [Stanford](https://datadryad.org/dataset/doi:10.5061/dryad.jq2bvq8kp), [UT Southwestern](https://datadryad.org/dataset/doi:10.5061/dryad.0rxwdbsd5) and [East Carolina](https://datadryad.org/dataset/doi:10.5061/dryad.7sqv9s55x). Good for choosing the first antibiotic. Stanford's column list has no drip or tablet, no dose and no stop date, so it can't show when to switch.
- **[eICU demo](https://physionet.org/content/eicu-crd-demo/)**, over 2,500 intensive care stays in 20 hospitals. Drug orders say drip or tablet, with start and stop times. An order doesn't prove the drug was given.

## Treatment trials

A trial picks each patient's treatment by chance, so it can show which treatment works better. Ordinary records can't do that well, because sicker patients get stronger treatment. We found two good sources:

- **576 randomized trials with files on a public site.** We searched Europe PMC, a free index of medical papers, for trials whose data statement links to Dryad, Zenodo, OSF, Figshare, Dataverse, Mendeley Data or the London School of Hygiene. 77 of them are on [Dryad](https://datadryad.org/), which releases all its data under CC0, meaning free for any use. Where a file was built from another database, such as MIMIC, we marked it "check the terms", because the first owner's rules may still apply. After setting our filter we read a fresh random sample of 14 data statements, from trials and other patient studies. All 14 said the data was shared and gave a link. We didn't open the data files. Many of these trials are small, and some are about behavior, not medicine.
- **233 trials in [BioLINCC](https://biolincc.nhlbi.nih.gov/studies/)**, the US library of heart, lung and blood studies, plus 63 long follow-up studies and registries. Its studies page counted 289 of 316 studies with no limit on commercial use of the data. Each study's own page says which. You need an institution's email address, ethics board approval and a signed agreement. The agreement lasts 12 months, then you renew it or destroy the data. We wrote the short descriptions ourselves, so check the study page.

## What to get next

We haven't opened these yet, because each needs a download, a login or an approval. Easiest first. The same list is in [`next.csv`](next.csv).

| What | What it would improve | What it takes | Product use |
| --- | --- | --- | --- |
| [eICU demo: 2,500+ intensive care stays, 20 US hospitals](https://physionet.org/content/eicu-crd-demo/) | Drip to tablet. Its real-patient test used 50 people from one hospital. This has many more people, and its drug orders say drip or tablet with start and stop times | Free download, no account. 130 MB | Yes |
| [Antibiotic resistance records, Stanford](https://datadryad.org/dataset/doi:10.5061/dryad.jq2bvq8kp) | Choosing the first antibiotic, and checking whether a tablet would work on this germ. It can't show when to switch | Free Dryad account. About 4 GB if you skip the 20 GB illness file | Yes |
| [Antibiotic resistance records, UT Southwestern](https://datadryad.org/dataset/doi:10.5061/dryad.0rxwdbsd5) | Testing the Stanford model at a second hospital | Free Dryad account. 4.5 GB | Yes |
| [Antibiotic resistance records, East Carolina](https://datadryad.org/dataset/doi:10.5061/dryad.7sqv9s55x) | Testing it again in a rural health system | Free Dryad account. About 4 GB | Yes |
| [The 576 trials with shared files](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/open-data/catalog#treatment-trials) | Choosing a treatment, the biggest gap. We need to see which files name each patient's treatment | Open each file. Most need no account | Depends on the file |
| [MIMIC-IV, full version](https://physionet.org/content/mimiciv/) | Retraining the drip to tablet forecast, which hasn't earned its place yet | Free training course and a signed agreement, in your own name | Research only |
| [BioLINCC trials, such as SPRINT](https://biolincc.nhlbi.nih.gov/studies/sprint) | Heart, lung and blood treatment choices, such as how low to push blood pressure | Work or university email, ethics board approval and a signed agreement | Most studies. Each page says |
| [Vivli and YODA company trials](https://vivli.org/resources/requestdata/) | Drug choices that open trials don't cover | A research proposal, a statistician on the team and a signed agreement | Not checked |

## Can I build on it?

| `commercial_use` | Means |
| --- | --- |
| any use with credit | The recorded licence allows any use, products included. Some also ask you to share changes the same way |
| research only | The licence or agreement limits it to research, or bars commercial use |
| check the terms | No licence was recorded, it is mixed, or access needs an agreement |

This is a reading of the licence name, not legal advice. Open the source before you rely on it.

## How far to trust it

- **77 rows were looked up at the source**, and [`datasets.csv`](../datasets.csv) has their details. The other 7,248 say what a list or a paper said.
- **A test of what it misses.** We wrote down 106 well-known datasets and searched for each. 90 were there. The 16 missing were mostly US registries, and we added them by hand.
- Kind and specialty were set by matching words in the name and description, so some are wrong or blank. No clinician has checked them.
- Links were not all opened. Some will be dead. The UK rows come from a public copy of the gateway's list, which may be out of date, and link to the gateway's front page.

## Still to search

[`doors.csv`](doors.csv) lists 58 sites that each hold many datasets. Five were read in full: PhysioNet, OpenNeuro, the UK gateway, AWS Open Data and BioLINCC. From PhysioNet and AWS we kept what relates to health. Sixteen are partly covered. **Thirty-seven have not been searched**, including Vivli and YODA, which share company trials by application.

## Files

| File | Holds |
| --- | --- |
| [`catalog.csv`](catalog.csv) | Every dataset |
| [`next.csv`](next.csv) | What to get next, and what it would improve |
| [`doors.csv`](doors.csv) | The big sites, and how far we looked |
| [`lists.csv`](lists.csv) | Every list we used, how many datasets it gave, and its licence |
| [`scripts/`](scripts) | The scripts. Find the lists, read them, merge them, tag them |

## Credit

This exists because 127 groups shared their lists. All are in [`lists.csv`](lists.csv). The largest shares came from:

- [Project Imaging-X](https://github.com/uni-medical/Project-Imaging-X), MIT licence
- [Radiology Dataset Hub](https://github.com/JungOhLee/radiology-dataset-hub) by Jung Oh Lee, catalog under CC BY 4.0. Its modality, organ, condition and licence fields are reworded into ours
- [HDR UK datasets](https://github.com/HDRUK/datasets)
- [Registry of Open Data on AWS](https://github.com/awslabs/open-data-registry), Apache 2.0
- [Medical Imaging Datasets](https://github.com/m-aryayi/Medical-Imaging-Datasets), MIT licence
- [Open Medical Ultrasound Datasets](https://github.com/TIanCat/open-medical-ultrasound-datasets) and [Awesome Healthcare Data](https://github.com/adnanmasood/awesome-healthcare-data), MIT licence

From lists that state no licence we took only names and links. To add or fix a dataset, open an issue.

# The full list

[← Datasets](../README.md)

**7,325 medical datasets in one table, with the repeats removed.** They come from 127 public lists and two searches of our own. [Search it on the web](https://abrahamnash.github.io/ai-cdss-toolkit/open-data/catalog/), or open [`catalog.csv`](catalog.csv).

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
| Long follow-up of the same people | 89 | 0 |
| Hospital records | 88 | 10 |
| Genes, cells and lab | 70 | 9 |
| Everything else | 42 | 3 |

*Any use with credit* is our reading of the licence name. It isn't legal advice. The other two values are *research only* and *check the terms*.

## Treatment trials

A trial picks each patient's treatment by chance, so it can show which one works better.

- **576 trials say their files are on a public site,** such as Dryad, Zenodo or OSF. We read the statements and not the files, so we can't yet say how many name each patient's treatment.
- **233 trials in [BioLINCC](https://biolincc.nhlbi.nih.gov/studies/),** the US library of heart, lung and blood studies, plus 63 long follow-up studies and registries. They need an institution's email, ethics approval and a signed agreement.

## What to get next

[`next.csv`](next.csv) says what each one would improve, and what it takes. Easiest first: the [eICU demo](https://physionet.org/content/eicu-crd-demo/), then the antibiotic resistance records from [Stanford](https://datadryad.org/dataset/doi:10.5061/dryad.jq2bvq8kp), [UT Southwestern](https://datadryad.org/dataset/doi:10.5061/dryad.0rxwdbsd5) and [East Carolina](https://datadryad.org/dataset/doi:10.5061/dryad.7sqv9s55x).

## How far to trust it

- 77 rows were looked up at the source. The other 7,248 repeat what a list or a paper said.
- We searched it for 106 well-known datasets and found 90. We added the 16 missing by hand, mostly US registries.
- A computer set the kind and specialty from words in the name, so some are wrong or blank. Some links will be dead.

**Still to search:** [`doors.csv`](doors.csv) lists 58 sites that each hold many datasets. 37 have not been searched. That is an easy place to help.

## Credit

This exists because 127 groups shared their lists. All are in [`lists.csv`](lists.csv), with their licences. The largest shares came from [Project Imaging-X](https://github.com/uni-medical/Project-Imaging-X) (MIT), [Radiology Dataset Hub](https://github.com/JungOhLee/radiology-dataset-hub) by Jung Oh Lee (CC BY 4.0, its fields reworded into ours), [HDR UK](https://github.com/HDRUK/datasets), the [Registry of Open Data on AWS](https://github.com/awslabs/open-data-registry) (Apache 2.0), [Medical Imaging Datasets](https://github.com/m-aryayi/Medical-Imaging-Datasets) (MIT), [Open Medical Ultrasound Datasets](https://github.com/TIanCat/open-medical-ultrasound-datasets) and [Awesome Healthcare Data](https://github.com/adnanmasood/awesome-healthcare-data) (both MIT). From lists that state no licence we took only names and links. The [scripts](scripts/) find, read, merge and tag them.

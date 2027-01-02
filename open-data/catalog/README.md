# The full list

[← Datasets](../README.md)

**22,834 medical datasets in one table, with the repeats removed.** They come from 208 public lists and our own searches of data papers, trial registers and archives. [Search it on the web](https://abrahamnash.github.io/ai-cdss-toolkit/open-data/catalog/), or open [`catalog.csv`](catalog.csv).

| Kind | Datasets | Any use with credit |
| --- | ---: | ---: |
| Patient data from studies | 4,567 | 191 |
| Genes, cells and lab | 3,554 | 26 |
| Treatment trials | 3,086 | 80 |
| Scans and pictures | 2,951 | 500 |
| Body signals | 2,608 | 870 |
| Brain research studies | 1,981 | 1,775 |
| Long follow-up of the same people | 1,228 | 1 |
| Other health research | 692 | 63 |
| Surveys, claims and registries | 691 | 22 |
| UK records by request | 617 | 0 |
| Notes, reports and questions | 439 | 65 |
| Hospital records | 265 | 15 |
| Surgery and endoscopy video | 91 | 2 |
| Drugs, doses and harms | 52 | 2 |
| Made-up patients | 12 | 3 |

*Any use with credit* is our reading of the licence name. It isn't legal advice. The other two values are *research only* and *check the terms*.

## Treatment trials

A trial picks each patient's treatment by chance, so it can show which one works better.

- **576 trials say their files are on a public site,** such as Dryad, Zenodo or OSF. We read the statements and not the files, so we can't yet say how many name each patient's treatment.
- **233 trials in [BioLINCC](https://biolincc.nhlbi.nih.gov/studies/),** the US library of heart, lung and blood studies, plus 63 long follow-up studies and registries. They need an institution's email, ethics approval and a signed agreement.

## What to get next

[`next.csv`](next.csv) says what each one would improve, and what it takes. Easiest first: the [eICU demo](https://physionet.org/content/eicu-crd-demo/), then the antibiotic resistance records from [Stanford](https://datadryad.org/dataset/doi:10.5061/dryad.jq2bvq8kp), [UT Southwestern](https://datadryad.org/dataset/doi:10.5061/dryad.0rxwdbsd5) and [East Carolina](https://datadryad.org/dataset/doi:10.5061/dryad.7sqv9s55x).

## Small files

[`small_files.csv`](small_files.csv) holds 12,451 more, mostly from Kaggle and similar sites. Many are teaching copies with no clear owner, so they stay out of the main table.

## Correct it

Open [`catalog.csv`](catalog.csv) or [tell us](https://github.com/abrahamnash/ai-cdss-toolkit/issues/new?title=Dataset%3A%20), and say what is wrong or missing. A link is enough.

## How far to trust it

- 119 rows were looked up at the source. The rest repeat what a list, a paper or a register said.
- Most of the newest 15,578 say only *check the terms*, because their source didn’t state a licence.
- We named 100 well-known medical datasets before looking. 97 are here. Before this search it was 92.
- A computer set the kind and specialty from words in the name, so some are wrong or blank. Some links will be dead.

**Still to search:** [`doors.csv`](doors.csv) lists 58 sites that each hold many datasets. 7 have not been searched, and 24 are only partly read. That is an easy place to help.

## Credit

This exists because 208 groups shared their lists. All are in [`lists.csv`](lists.csv), with their licences. The largest shares came from [Project Imaging-X](https://github.com/uni-medical/Project-Imaging-X) (MIT), [Radiology Dataset Hub](https://github.com/JungOhLee/radiology-dataset-hub) by Jung Oh Lee (CC BY 4.0, its fields reworded into ours), [HDR UK](https://github.com/HDRUK/datasets), the [Registry of Open Data on AWS](https://github.com/awslabs/open-data-registry) (Apache 2.0), [Medical Imaging Datasets](https://github.com/m-aryayi/Medical-Imaging-Datasets) (MIT), [Open Medical Ultrasound Datasets](https://github.com/TIanCat/open-medical-ultrasound-datasets) and [Awesome Healthcare Data](https://github.com/adnanmasood/awesome-healthcare-data) (both MIT). From lists that state no licence we took only names and links. The [scripts](scripts/) find, read, merge and tag them.

# The full catalog

**5,886 medical datasets in one table, merged from 127 public lists, with the repeats removed.** It holds links, not patient data.

Open [`catalog.csv`](catalog.csv), or run `python -m http.server` in this folder and open `index.html` to search it by specialty, kind and licence.

## What is in it

| Kind | Datasets | Any use with credit |
| --- | ---: | ---: |
| Scans and pictures | 2,157 | 361 |
| Brain research studies, often of healthy volunteers | 1,891 | 1,816 |
| UK records, by request | 603 | 0 |
| Body signals, such as heart tracings | 539 | 164 |
| Notes, reports and questions | 157 | 1 |
| Other health research | 156 | 0 |
| Surveys, claims and registries | 141 | 6 |
| Hospital records | 84 | 6 |
| Genes, cells and lab | 72 | 9 |
| Everything else, including 18 sets of treatment trials | 86 | 4 |

**If you want to build a product:** data you may freely build on is mostly scans and body signals. Of the 102 sets of hospital records and treatment trials, 7 are marked for any use, and 3 of those are small samples of one hospital's records.

## Can I build on it?

| `commercial_use` | Means |
| --- | --- |
| any use with credit | The recorded licence allows any use, products included. Some also ask you to share changes the same way |
| research only | The licence or agreement limits it to research, or bars commercial use |
| check the terms | No licence was recorded, it is mixed, or access needs an agreement |

This is a reading of the licence name, not legal advice. Open the source before you rely on it.

## How far to trust it

- **77 rows were looked up at the source**, and [`datasets.csv`](../datasets.csv) has their details. The other 5,809 say what a list said.
- **A test of what it misses.** We wrote down 106 well-known datasets and searched for each. 90 were there. The 16 missing were mostly US registries, and we added them by hand.
- Kind and specialty were set by matching words in the name and description, so some are wrong or blank. No clinician has checked them.
- Links were not all opened. Some will be dead. The UK rows come from a public copy of the gateway's list, which may be out of date, and link to the gateway's front page.

## Still to search

[`doors.csv`](doors.csv) lists 52 sites that each hold many datasets. Four were read in full: PhysioNet, OpenNeuro, the UK gateway and AWS Open Data. From PhysioNet and AWS we kept what relates to health. Fourteen are partly covered. **Thirty-four have not been searched**, including the sites that share patient-level data from treatment trials.

## Files

| File | Holds |
| --- | --- |
| [`catalog.csv`](catalog.csv) | Every dataset |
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

# Datasets

[← Toolkit](../README.md)

**For this decision, what data could we use, how do we get it, and what is wrong with it?** Links only. No patient data is kept here.

| | |
| --- | --- |
| [**Search all 22,834**](https://abrahamnash.github.io/ai-cdss-toolkit/open-data/catalog/) | By specialty, kind and licence. [About the full list](catalog/README.md) |
| [**The short list**](datasets.csv) | 244 datasets, 77 of them looked up at the source |
| [**The best five for ten decisions**](ten.md) | From antibiotics to organ offers: what each can show, what it can't, and how to get it |
| **By clinical task** | Each [task's page](../library/by-task/README.md) names the data that fits it |

## Start with these

| Dataset | Who is in it | Use it for | How to get it | Main fault |
| --- | --- | --- | --- | --- |
| **Treatment** | | | | |
| [International Stroke Trial](https://datashare.ed.ac.uk/handle/10283/124) | 19,435 people, 36 countries | Two drugs, both or neither, picked by chance | **Open now.** Any use with credit | 1991 to 1996, before today's treatments |
| [CHAT sleep trial](https://sleepdata.org/datasets/chat) | 464 children | Tonsil surgery now, or watch and wait? | Account and request | Terms not seen |
| [CRASH-2](https://datacompass.lshtm.ac.uk/id/eprint/34/) | 20,207 injured adults, 40 countries | A drug that slows bleeding | Download, then ask for the treatment column | The open file leaves out who got the drug |
| **Dose** | | | | |
| [VitalDB](https://vitaldb.net/dataset/) | 6,388 operations, South Korea | Anesthetic and the body's response | **Open now** | One hospital |
| [Shanghai diabetes](https://pmc.ncbi.nlm.nih.gov/articles/PMC9849330) | 112 people, China | Insulin, meals and sugar levels | **Open now.** Licence not seen | Very small |
| [Warfarin](https://pmc.ncbi.nlm.nih.gov/articles/PMC2722908) | 5,700 people, 9 countries | Where each person's blood thinner settled | Free account | No bleeding or clot results |
| **Getting worse, or getting better** | | | | |
| [ACRIN-6698](https://www.cancerimagingarchive.net/collection/acrin-6698/) | 385 women with breast cancer, US | Four MRIs during treatment | **Open now.** Any use with credit | Each woman's treatment is not on the page |
| [OASIS](https://sites.wustl.edu/oasisbrains/) | Two sets, 150 and 1,378 people, US | Brain scans years apart | Request | No commercial use |
| **Hospital records** | | | | |
| [eICU demo](https://physionet.org/content/eicu-crd-demo/) | 2,500 intensive care stays, 20 US hospitals | Drug orders with route, start and stop | **Open now** | An order doesn't prove the drug was given |
| [MIMIC-IV](https://physionet.org/content/mimiciv/) | 364,627 people, US | Testing a whole tool | Training and a signed agreement | One hospital |
| [MC-MED](https://physionet.org/content/mc-med/) | 70,545 people, US | Home, ward or intensive care? | Training and a signed agreement | Milder cases are missing |
| [INSPIRE](https://physionet.org/content/inspire/) | About 130,000 operations, South Korea | Drugs, blood tests and ward readings | PhysioNet account | The page mentions no dose |

## What's missing

- **Treatments picked by chance, with open files.** In ordinary records, sicker people get stronger treatment, so a good drug can look harmful. Of 31 datasets we looked up for choosing a treatment, only the International Stroke Trial had all we need. A wider search found [576 more trials](catalog/README.md#treatment-trials) that say their files are public. Nobody has opened them yet.
- **Where should this patient go, and how fast?** We found 5 datasets, and none is open.

**To add a dataset,** put one row in [`sources.csv`](../library/by-task/sources.csv), or open an issue.

## How far to trust it

We checked 20 rows of the short list again at the source. **11 were fully right, 7 had a small slip, and 2 had a real error.** All are corrected or marked in [`checks.csv`](checks.csv). Expect the same in the rest, so open the source before you rely on a row. In the table, *not known* means the source didn't say, and *not checked yet* means nobody has looked. [What we left out](left_out.csv), and why.

## Credit

216 of the 244 come from [Open Health Databases](https://github.com/abdullahdmc/open-health-databases) by Md Abdullah Saeed Khan, under the [MIT licence](sources/open-health-databases/LICENSE), with its text also under CC BY 4.0. We left out some entries, added 28 datasets and added columns. Papers behind the facts here: [International Stroke Trial](https://doi.org/10.1186/1745-6215-12-101), [VitalDB](https://doi.org/10.1038/s41597-022-01411-5) and [warfarin](https://doi.org/10.1056/NEJMoa0809329).

# Clinical open data

[![Every dataset as a dot, by how hard it is to get](../assets/data.webp)](https://claude.ai/artifact/EDqWq5q4WCeR7zmpxL9S3Y)

**For this decision, what data could I use, how do I get it, and what is wrong with it?**

This page is the short list: 244 datasets, 77 of them looked up at the source. **For everything we could find, open [the full catalog](catalog/README.md): 7,325 datasets from 127 public lists and two searches of our own, tagged by specialty and by whether you can build on them.**

Both hold links, not patient data. An AI filled them in, and no clinician has checked them.

![Bars showing that pictures are the most common kind of data and treatment choice is the biggest gap](where-data-is.svg)

## Start with these 15

"Second look" means the row was read from its source twice.

| Dataset | Who is in it | Use it for | How to get it | Main fault | Second look |
| --- | --- | --- | --- | --- | --- |
| **Which treatment?** | | | | | |
| [International Stroke Trial](https://datashare.ed.ac.uk/handle/10283/124) | 19,435 people, 36 countries | Aspirin, two heparin doses, both or neither, picked by chance | **Open now.** Any use with credit | 1991-1996, before clot-dissolving drugs were common | Yes |
| [CHAT sleep trial](https://sleepdata.org/datasets/chat) | 464 children | Tonsil surgery now, or watch and wait? | Account and request | Terms not seen | No |
| [PRO-ACT](https://ncri1.partners.org/ProACT/Account/Register) | 13,717 people with ALS, a nerve disease (count seen once, not confirmed) | Real or dummy treatment, with repeat scores | Request with 18 terms | One term makes the user cover legal claims. Ask Oxford first | Yes |
| [Vivli](https://vivli.org/resources/requestdata/) | 21 people in the Gaucher bone trial | One rare bone disease | Proposal, with a statistician on the team | One dose for all, so it can't compare treatments | Yes |
| [CRASH-2](https://datacompass.lshtm.ac.uk/id/eprint/34/) | 20,207 injured adults, 40 countries | A drug that slows bleeding, against a dummy | Download, then ask for the treatment column | The open file leaves out who got the drug | Yes |
| **How much?** | | | | | |
| [VitalDB](https://vitaldb.net/dataset/) | 6,388 operations, South Korea | Anaesthetic dose and the body's response | **Open now** | One hospital, one ethnic group | No |
| [Shanghai diabetes](https://pmc.ncbi.nlm.nih.gov/articles/PMC9849330) | 112 people, China | Insulin dose, meals and sugar levels | **Open now.** Data licence not seen | Very small | Yes |
| [Warfarin dose data](https://pmc.ncbi.nlm.nih.gov/articles/PMC2722908) | 5,700 people, 9 countries | The dose of a blood thinner each person ended on | Free account | No bleeding or clot results | Yes |
| [Health Gym HIV](https://figshare.com/articles/dataset/The_Health_Gym_v2_0_Synthetic_Antiretroviral_Therapy_ART_for_HIV_Dataset/22827878) | 8,916 **made-up** patients, Australia | Practising treatment changes month by month | **Open now.** Any use with credit | Not real, so it proves nothing about treatment | Yes |
| **Has it changed?** | | | | | |
| [ACRIN-6698](https://www.cancerimagingarchive.net/collection/acrin-6698/) | 385 women with breast cancer, US | Four MRIs during treatment, plus repeat scans that show measuring error | **Open now.** Any use with credit | Which treatment each woman had is not on the page | Yes |
| [OASIS](https://sites.wustl.edu/oasisbrains/) | 150 and 1,378 people in the two repeat-scan sets, US | Brain scans years apart | Request | One centre. No commercial use | Yes |
| **Hospital records** | | | | | |
| [INSPIRE](https://physionet.org/content/inspire/) | About 130,000 operations, South Korea | Drugs, blood tests and ward readings over time | PhysioNet account | Gives the drug and time, but **the page mentions no dose** | Yes |
| [MIMIC-IV](https://physionet.org/content/mimiciv/) | 364,627 people, US | Testing the whole toolkit | PhysioNet account | One hospital. Doctors chose who got what | No |
| [MC-MED](https://physionet.org/content/mc-med/) | 70,545 people, US | Home, ward or intensive care? | PhysioNet account | Milder cases are missing | Yes |
| [Ribeirão Preto](https://zenodo.org/records/17409581) | 263,532 people, Brazil | Which test, and has it changed? | Write to the owners | Files are locked and no request steps are shown | Yes |

## The biggest gap

Choosing a treatment is about 47% of the decisions in the Atlas. We looked up 31 datasets that could help with it. **Only one, the International Stroke Trial, has all three things needed:** treatment picked by chance, the treatment written in the file, and open today.

**Update, 2 January 2027:** a wider search found 576 more randomized trials whose papers say the files are public, and 233 trials you can apply for. They are in [the full catalog](catalog/README.md#treatment-trials). Nobody has opened the files yet, so we can't say how many name each patient's treatment.

Why "picked by chance" matters: in ordinary records, sicker people get stronger treatment, so the treatment can look harmful when it isn't.

"Where should this patient go, and how fast?" is also thin. We found 5 datasets, and none is open.

## How far this has got

| | Datasets |
| --- | ---: |
| Kept | 244 |
| Looked up at the source | 77 |
| of those, with three or more facts the source didn't give | 14 |
| Not started | 167 |
| Left out, with reasons | 184 |

**How right is it?** We picked 20 rows at random and checked each against its source again. **11 were fully right, 7 had a small slip, and 2 had a real error.** All are now corrected or marked, and [`checks.csv`](checks.csv) shows each one. The other rows were filled in the same way, so expect faults like these in rows marked "no" under `checked_twice`. Open the source before relying on one.

## The files

| File | Holds |
| --- | --- |
| [`datasets.csv`](datasets.csv) | The full table |
| [`left_out.csv`](left_out.csv) | What we left out, and why: genetics, language model tests, vocabularies, country totals and search sites |
| [`checks.csv`](checks.csv) | The 20 random checks |
| [`make_picture.py`](make_picture.py) | Draws the picture from the table |
| [`sources/`](sources/open-health-databases/SOURCE.md) | The catalog we started from, unchanged |

**Reading the table**

- **not known:** we looked, and the source didn't say. **not checked yet:** nobody has looked.
- **ai_training_allowed:** "yes" means the source says so or its licence allows any use. It is our reading, not legal advice.
- **actions** are what a clinician must decide. **ingredients** are what a tool must work out first, such as "has it truly changed". Matching them to datasets was an AI's judgement and has not been tested.
- **treatment_information:** "routine care" means doctors chose the treatment. "randomised" means chance did.

## Credit

216 of the 244 datasets here, and all the text in rows marked "not started", come from **[Open Health Databases](https://github.com/abdullahdmc/open-health-databases)** by Md Abdullah Saeed Khan. It is under the MIT licence, and its text is also under CC BY 4.0. Both allow reuse with credit. The full notice is in [its LICENSE](sources/open-health-databases/LICENSE). We changed it by leaving out entries, adding 28 datasets and adding columns.

According to PubMed, where these papers were read in full or as summaries: [International Stroke Trial](https://doi.org/10.1186/1745-6215-12-101), [VitalDB](https://doi.org/10.1038/s41597-022-01411-5), [Health Gym](https://doi.org/10.1038/s41597-022-01784-7), [warfarin](https://doi.org/10.1056/NEJMoa0809329), [PIC](https://doi.org/10.1038/s41597-020-0355-4), [HANCOCK](https://doi.org/10.1038/s41467-025-62386-6), [MOVER](https://doi.org/10.1093/jamiaopen/ooad084), [UPENN-GBM](https://doi.org/10.1038/s41597-022-01560-7), [MAMA-MIA](https://doi.org/10.1038/s41597-025-04707-4), [DeepLesion](https://doi.org/10.1117/1.JMI.5.3.036501) and the [lung screening trial](https://doi.org/10.1056/NEJMoa1102873).

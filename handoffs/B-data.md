# Job B: the open data repo

## Paste this into a new chat

> Read `handoffs/README.md` and `handoffs/B-data.md` in the private repo `abrahamnash/ai-cdss-toolkit`, then `landscape/library/datasets.csv`. Do stage 2 only: start from Open Health Databases, add the missing columns for its clinical entries and our 28 extra datasets, and show me 20 random rows to check. Wait for my go-ahead before stage 3.

## The aim

A third repo, suggested name `clinical-open-data`. It answers one question: **for this decision, what data could I use, how do I get it, and what is wrong with it?**

It holds descriptions and links, never the data itself.

## What we already have

`landscape/data/datasets.csv` lists 484 open datasets from published papers, and `datasets_core.csv` lists the main ones. Of the 239 that state a number of people, half have about 150 or fewer.

## Stage 1 is done: build on one that exists

**[Open Health Databases](https://github.com/abdullahdmc/open-health-databases)** is the best base we found. It lists 400 datasets in files a program can read, says how to get each one, and has an MIT licence, so we may reuse it with credit. It was updated in December 2026.

We checked it on 31 December 2026:

- All 20 randomly chosen papers matched their registered titles and first authors.
- We did not test its links or its access labels ourselves.

**What it lacks is what we would add:**

| Missing | Why it matters |
| --- | --- |
| Which decision each dataset can serve | This is the point of the project. We found no list that does it |
| Licence, and whether AI training is allowed | "Open" doesn't always mean either |
| Known faults, and how people were chosen | A model learns the faults too |
| Treatment and dose data | It has only 8 entries on trials. It lacks 28 of the 40 datasets in our own list, including the International Stroke Trial |

**Others worth using**

| List | Use it for | Licence |
| --- | --- | --- |
| [Project Imaging-X](https://github.com/uni-medical/Project-Imaging-X) | Over 1,000 image datasets | MIT |
| [Awesome Healthcare Data](https://github.com/adnanmasood/awesome-healthcare-data) | 108 datasets, strong on US public and insurance data | MIT |
| [NLM Dataset Catalog](https://datasetcatalog.nlm.nih.gov/about) | Searching across many US repositories | Not checked |
| [EHDEN Portal](https://pmc.ncbi.nlm.nih.gov/articles/PMC12331365) | European hospital data in one shared format: 210 sources in 30 countries | Not checked |
| [Awesome-Medical-Dataset](https://github.com/openmedlab/Awesome-Medical-Dataset), [adalca/medical-datasets](https://github.com/adalca/medical-datasets) | Cross-checking images | None found: link, don't copy |

**Expect many to fail on contact.** A review of medical text datasets found 192 that claimed to be public. The authors were given access to 91.

## Get first

| Dataset | For | Needs Abraham? |
| --- | --- | --- |
| International Stroke Trial: 19,435 people, random aspirin and heparin dose | Which treatment, how much | No |
| ACRIN-6698: breast MRI at four points in treatment, plus repeat scans | Has it changed? | No |
| Health Gym: made-up HIV patients | Practice on treatment and dose | No, for the HIV set |
| INSPIRE, Korea: about 130,000 operations | Dose, early warning | **Yes: PhysioNet** |
| Project Data Sphere: over 260,000 cancer trial patients | Which treatment | **Yes: free account** |
| Ribeirão Preto, Brazil: 263,532 people | Which test, has it changed | **Yes: request** |

**For the Gaucher tool,** one trial of velaglucerase (NCT02574286) scored thigh and spine MRI three times in 21 people. Ask through Vivli. It needs a qualified statistician on the request.

### PhysioNet, step by step

One account opens INSPIRE, MIMIC-IV, eICU and several others. Only Abraham can do this.

1. Make an account at [physionet.org](https://physionet.org/settings/profile/).
2. Take the CITI course "Data or Specimens Only Research", about using people's data safely. When it asks for a place, choose "MIT Affiliates": PhysioNet [says to](https://www.physionet.org/about/faqs/), even if you are elsewhere.
3. Apply to become a "credentialed" (approved) user. Students must [name their supervisor](https://mimic.mit.edu/docs/gettingstarted/) as the reference.
4. Upload the course report, then sign the data agreement for each dataset.
5. **Don't send the data to Claude or any other online AI.** The agreement [bans sharing it with third parties](https://physionet.org/news/post/llm-responsible-use/), including through an API. PhysioNet strongly recommends AI that runs on your own computer. So Claude can write the code, and Abraham runs it on his machine.

## Stages

1. **Judge the lists.** Done. See above.
2. **Fix the record.** One row per dataset: what it holds, how many people, which country, how they were chosen, how to get access, how long that takes, licence, whether AI training is allowed, known faults, and which decision IDs, actions and ingredients it could serve.
3. **Fill 100 good rows,** not 1,000 thin ones. Start with [our 40](../landscape/library/datasets.csv), which cover the scarcest problems: which treatment, how much, and has it changed. Trial data by request matters most here.
4. **Test the links to decisions.** A second reviewer, working blind, judges 50 of them. *Stop and fix if* fewer than 45 are right.
5. **Show the gaps.** Which decisions have no usable data anywhere? That may be the most valuable page in the whole project.

## Lessons from the first real use

The Gaucher tool needed hip MRI scans. A good one existed: 1,296 scans, openly licensed. Three things would have saved hours, so record them for every dataset:

- **What is truly inside.** Of 442 scans that showed both thigh bones, only 156 were the right kind.
- **Repeats.** The same scan appeared twice under two numbers.
- **What is missing.** None was labelled as Gaucher disease or osteonecrosis.

## Traps

- "Open" can mean free to read but not to reuse, or not for AI training. Quote the terms.
- Many famous datasets come from one hospital, or leave out children, women or non-white patients. Say so in the row.
- Never sign an access agreement for Abraham. List what needs his name.

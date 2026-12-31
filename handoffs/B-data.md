# Job B: the open data repo

## Paste this into a new chat

> Read `handoffs/README.md` and `handoffs/B-data.md` in the private repo `abrahamnash/ai-cdss-toolkit`. Do stage 1 only: judge the existing lists and tell me whether to build on one or start fresh. Wait for my go-ahead before stage 2.

## The aim

A third repo, suggested name `clinical-open-data`. It answers one question: **for this decision, what data could I use, how do I get it, and what is wrong with it?**

It holds descriptions and links, never the data itself.

## What we already have

`landscape/data/datasets.csv` lists 484 open datasets from published papers, and `datasets_core.csv` lists the main ones. Of the 239 that state a number of people, half have about 150 or fewer.

## Lists that already exist on GitHub

Found in a quick search on 31 December 2026. None has been read or checked.

| List | Stars | Licence | Covers |
| --- | ---: | --- | --- |
| [linhandev/dataset](https://github.com/linhandev/dataset) | 3,655 | None found | Medical images, in Chinese |
| [Awesome-AI4Med](https://github.com/FreedomIntelligence/Awesome-AI4Med) | 2,939 | None found | Medical language models, data and tests |
| [sfikas/medical-imaging-datasets](https://github.com/sfikas/medical-imaging-datasets) | 2,586 | None found | Medical images |
| [adalca/medical-datasets](https://github.com/adalca/medical-datasets) | 934 | None found | Mostly images; updated this month |
| [Project-Imaging-X](https://github.com/uni-medical/Project-Imaging-X) | 504 | MIT | Over 1,000 image datasets |
| [Awesome-Medical-Healthcare-Dataset-For-LLM](https://github.com/onejune2018/Awesome-Medical-Healthcare-Dataset-For-LLM) | 334 | MIT | Text |

Two things stand out. They are mostly images, while most decisions are about choosing. And none of the descriptions mentions a link to decisions. **That link is what we would add.** Only the two with an MIT licence can be copied from without asking.

## Stages

1. **Judge the lists.** Check 20 random entries in each: do the links work, are the facts right, is the licence stated? *Build on one if* at least 16 of 20 are right and its licence allows it. Otherwise start fresh, and credit and link to them.
2. **Fix the record.** One row per dataset: what it holds, how many people, which country, how they were chosen, how to get access, how long that takes, licence, whether AI training is allowed, known faults, and which decision IDs and shapes it could serve.
3. **Fill 100 good rows,** not 1,000 thin ones. Start with the shapes that have least: which treatment, how much, and has it changed. Trial data by request matters most here.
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

# Job C: the hospital and stakeholder map

## Paste this into a new chat

> Read `docs/plans/README.md` and `docs/plans/C-hospitals.md` in the repo `abrahamnash/ai-cdss-toolkit`. Do stage 1 only: build the worldwide base list, fill 40 hospitals across every region, and show me 20 random rows to check. Wait for my go-ahead before stage 2.

**Before you start,** the chat needs to reach a few public sites. In claude.ai, open Settings, then Capabilities, and allow: `healthit.gov`, `chpl.healthit.gov`, `data.cms.gov`, `clinicaltrials.gov`, `api.reporter.nih.gov`, `api.ror.org` and `api.openalex.org`. Or download the files named below and attach them.

## The aim

Someone should be able to open the map, pick a decision, and see **who could use it, who could pay, who holds the data, what computer system they run, and which door to knock on.** So that a tool can be used in real practice, not only built.

**It is global.** More depth in Western countries is fine, but every region should be there. Patients come from everywhere, populations differ genetically, and a tool built on one group can fail in another. A good spread of hospitals matters more than finishing one country.

## What we already have

`library/landscape/data/sites.csv` has 7,494 study sites in 103 countries, from 4,317 studies. It shows who is *running a study*. Most hospitals run none, so most are missing. That is the gap.

## One row per hospital

| Group | Fields |
| --- | --- |
| **Who** | Name, official ID, health system, city, state or province, country, coordinates |
| **What kind** | Beds, teaching or not, children's, veterans', rural, ownership |
| **Patients** | Who the hospital serves, and what published sources say about the population, including common gene changes where they matter |
| **Record system** | Maker, product, whether outside apps can connect (SMART on FHIR, CDS Hooks), app store, year reported |
| **Strengths** | Specialty centers, rare disease centers, cancer center status, transplant, stroke or trauma level |
| **Data** | Known research datasets, research data warehouse, networks joined, who approves access |
| **AI work** | Studies running, tools in use, AI committee or policy, published results |
| **Money** | Research grants by topic, payment programs, innovation fund |
| **Doors** | Offices and roles, with the office's public page |
| **Fit** | Atlas specialties and decision IDs it suits, with the reason |
| **Proof** | Source and date for every field, and "not known" where we don't know |

## The people who decide, by role

| Role | What they care about | They can say |
| --- | --- | --- |
| Clinical lead in the specialty | Does it fit my day and help my patients? | Yes to a trial run |
| Chief medical information officer | Does it work inside the record system without more alerts? | No |
| Chief AI or data officer, AI committee | Is it safe, fair and watched over time? | No |
| Privacy and security | Where does the data go? | No |
| Research office and ethics board | Is this research? Is there consent? | No |
| Technology transfer or innovation office | Who owns it, and can we invest? | Yes to a partnership |
| Finance and quality | Does it save money or improve a score we are paid on? | Yes to buying |
| Nurses and patients' council | Does it make work or fear? | They decide whether it is really used |

**Record offices and roles, not personal details.** Named people only when their job page is public and the role matters. No personal emails or phone numbers, and never a bulk mailing. One thoughtful message to the right office works better, and Abraham sends it himself.

## Sources, best first

| Source | Gives | Note |
| --- | --- | --- |
| [ROR](https://ror.org), the Research Organization Registry, as a file on Zenodo | **The worldwide start:** organizations by type, country and place | It favors places that do research. Find other lists for the rest |
| [US government: certified health technology reported by hospitals](https://healthit.gov/data/datasets/certified-health-information-technology-reported-by-hospitals-for-promoting-interoperability-performance/) | **Record system for each US hospital,** with its official ID | The key file. Hospitals can report several products, so choose the main one with care |
| Certified Health IT Product List (CHPL) | Maker and product details | Joins to the file above |
| US government: hospital participation in health information networks | Which networks each hospital has joined, 2022 to 2024 | On the same site |
| Medicare hospital list (Care Compare) | Every Medicare hospital, address, type, quality scores | The base list |
| ClinicalTrials.gov | Studies and sites | Already used |
| NIH RePORTER | Grants by hospital and topic | Shows money and interest |
| Orphanet, national cancer and rare disease center lists | Strengths | Rare disease first, to match Gaucher |
| Statistics Canada's open hospital list | Canada | The record system will need searching by province |
| ROR and OpenAlex | Clean names, and who publishes what | For matching |

The US market is concentrated. We know of no list like this for the rest of the world, so record systems elsewhere start at country level and are marked as such. One 2026 industry report put Epic at about 44% of US acute care hospitals, Oracle Health at 22% and MEDITECH at 15%. **So a tool that works with three makers reaches about four in five US hospitals.** Check this against the government file.

## Stages

1. **Base list, worldwide.** Every hospital we can find in open lists, with US record systems, country-level systems elsewhere, and 40 hospitals filled in full across every region. *Done when* 20 random rows are right on the hospital's own website. *Fix and repeat if* fewer than 18 are.
2. **Add strengths, studies, data and grants** by joining files, not by searching one hospital at a time.
3. **Score the fit.** For each specialty, the 20 best places to approach, with the reason in one sentence. Start with Gaucher and other rare diseases.
4. **Go deep on 50 more,** spread across regions. Read each hospital's own pages: AI committee, data access route, innovation office, what they already run.
5. **Fill the thin regions** next. Say plainly where the map is still weak.
6. **Put it on the map.** Extend `map.html` with filters: specialty, record system, has data, runs AI studies, open to partners.
7. **How to approach.** One page for each kind of place: what to offer, what to ask, how long approvals take, what it might cost.

*Stop and rethink if,* after stage 3, no hospital stands out for any decision. That would mean the fit score is not measuring anything useful.

## Ways it could become a business

Compare these honestly in stage 7. Don't assume one.

- An app inside the hospital's record system, sold each year
- A service for companies running drug trials
- A partnership where the hospital owns a share
- Free and open source, paid for by grants and support contracts
- Licensed to a company that already sells to hospitals

US rules on when decision support counts as a medical device change. Check the current FDA guidance first.

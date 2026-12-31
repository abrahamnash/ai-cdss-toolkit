# The hospital map: stage 1

[![Map of hospitals running AI studies](../assets/hospitals.webp)](https://claude.ai/artifact/EDqWq5q4WCeR7zmpxL9S3Y)

**5,319 entries in 125 countries, and 40 hospitals described in full, across every world region.** Built by AI on 31 December 2026. No clinician or hospital has checked it.

![World map of where the hospital list is strong and thin](coverage.svg)

## Is it good enough yet? No

Stage 1 was meant to pass only if at least 18 of 20 random profiles matched the hospital's own website.

| Result | Profiles |
| --- | ---: |
| Right | **10** |
| Wrong or out of date | **4** |
| Could not be checked | **6** |

The four wrong ones were two bed counts, one count of people served, and a hospital in Haiti whose services were suspended in April 2025. All four are now corrected or labeled. **The lesson:** facts from published papers go stale, so the website should come first. The [rule](CHECK-RULE.md) was written before the check. Each result is in [`checks20.csv`](data/checks20.csv).

## What is here

| File | What it holds |
| --- | --- |
| [**PROFILES.md**](PROFILES.md) | The 40 hospitals in readable form. Start here |
| [`base_hospitals.csv`](data/base_hospitals.csv) | The worldwide list, with city, country and how many studies we saw |
| [`hospitals40.csv`](data/hospitals40.csv) | The 40 as a table, one row each |
| [`hospital_facts.csv`](data/hospital_facts.csv) | Every fact behind the 40, with a quote, link, year and how closely it was read |
| [`doors.csv`](data/doors.csv) | Offices to approach. No personal names, emails or phone numbers |
| [`record_systems.csv`](data/record_systems.csv) | Record systems by country. Not checked for any one hospital |
| [`populations.csv`](data/populations.csv) | Gaucher disease and common gene changes, by population |
| [`gaucher_sites.csv`](data/gaucher_sites.csv) | 379 sites in 52 countries from three large Gaucher studies. 229 don't publish the hospital's name |

## Where it is strong and thin

- **Strong:** China, the United States, Japan, India, Russia, Poland, Brazil and Australia.
- **Thin:** 35 countries have fewer than five entries. Much of central and west Africa, the Caribbean, the Pacific islands and central Asia is nearly empty.
- **It leans toward hospitals that run studies,** because every entry but a few came from a public study register. A dark country isn't fully covered.
- **About one entry in six is a repeat or a department.** That was 10 of 60 picked at random and judged by eye. So the true number of separate hospitals is nearer 4,400. The official registry file would fix most of this.

## Record systems

- **For the 40:** 12 have a named system for the whole hospital, 4 more for one unit or an old date, and 24 are not known.
- **By country:** we found a named patient record system in 54 of the 70 countries searched. Most sources describe one hospital or region, not the country.
- **United States:** a 2026 paper puts Epic at 42.3% of acute care hospitals ([source](https://doi.org/10.1371/journal.pdig.0001143)). The handoff said about 44%. We found no current share for Oracle Health or MEDITECH.
- **OpenMRS,** a free open record system, is well placed in East Africa. One 2026 paper counts it in 35 of 42 district hospitals in Rwanda ([source](https://doi.org/10.1186/s12911-026-03534-w)). Nepal runs a relative of it, Bahmni, in 19 government hospitals ([source](https://doi.org/10.3389/fdgth.2026.1954611)).
- **DHIS2** adds up health statistics in more than 70 countries. It isn't a patient record, so a decision tool can't plug into it for one patient ([source](https://doi.org/10.1186/s12913-022-08598-8)).

## Why the patients matter: one disease, different genes

Gaucher disease is inherited, and the usual gene change differs by population. A test or tool built on one group can fail in another.

| Population | What was found | Source |
| --- | --- | --- |
| Ashkenazi Jews | About 1 birth in 800. N370S is the main change | [Review, 2017](https://doi.org/10.3390/ijms18020441), [2023](https://doi.org/10.1073/pnas.2217673120) |
| Asia | L444P is the most common. N370S is rare or absent in East Asia | [Review of 58 studies, 2026](https://doi.org/10.1186/s40246-026-00975-2) |
| Egypt | Type 3, which affects the brain, is the most common type | [One center, 2022](https://doi.org/10.1097/MPH.0000000000002249) |
| Thailand | 85% had a type that affects the brain | [2021](https://doi.org/10.1186/s13023-021-02151-2) |
| Brazil | N370S made up 41% of changed gene copies | [72 patients, 2023](https://doi.org/10.1016/j.ymgmr.2023.101006) |
| Black South Africans | N370S was absent and most changes were unknown | [8 patients, 1996](https://doi.org/10.1111/j.1399-0004.1996.tb02352.x) |
| Pacific islands | Not known. We found no published study | |

*N370S and L444P are names for small spelling changes in the gene. Two copies of N370S usually spare the brain. Two copies of L444P often don't.* These are facts about groups. They say nothing about any one patient or hospital.

## What we could not get

| Site | What it would give |
| --- | --- |
| `zenodo.org` | The ROR file: official IDs, clean names and better locations worldwide. **The most useful one** |
| `healthit.gov` and `chpl.healthit.gov` | The record system each US hospital reported, and its maker |
| `data.cms.gov` | The Medicare list of US hospitals (dataset `xubh-q36u`) |
| The data file behind [this African list](https://doi.org/10.1038/s41597-019-0142-2) | 98,745 public health facilities in 50 African countries. It includes small clinics, so it needs filtering |
| `healthsites.io` | Possible help for South Asia, Latin America and the Middle East. Suggested from memory, not checked |

Licences for the last two still need checking before any copying.

## Choices we made

- With the registry blocked, the base list came from the repo's 7,494 study sites plus a search of the public study register in 96 countries.
- Mexico counts as Latin America. Six of the 40 are in the US and Canada.
- Locations are the city, not the building.
- The 40 were chosen for spread and for Gaucher or rare disease work. They aren't a ranking.
- For places in Gaucher work, we suggested matching decisions from the Atlas. The rest wait for stage 3.
- Quotes from papers and study records were matched to the source by machine. Quotes from hospital websites were not: an AI reader reported them, and a few are shortened.
- 99 of the 100 web searches and page reads were used. That counts 37 requests that were refused before being sent. Searches of PubMed and the study register were separate.

## Never found for any hospital

Whether outside apps can connect to the record system, who approves access to data, and whether there is an AI committee. These need stage 4, one hospital at a time.

## Sources and credit

Study sites: ClinicalTrials.gov. Papers: PubMed. City locations: [GeoNames](https://www.geonames.org), CC BY 4.0. Country outlines: Natural Earth, public domain. The raw register downloads held researchers' names, so they were not saved here.

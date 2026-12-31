# Cambridge and CCAIM: notes

**Most important finding.** What Cambridge clinics really use is simple, slow-built and mostly not from the famous machine learning lab: CanRisk, PREDICT, OSAIRIS and the capsule sponge. For the van der Schaar libraries I found almost no outside test on real patients, and in the clearest one, plain logistic regression won.

## Used, tried, or only a benchmark?
| Tool | State | Evidence |
| --- | --- | --- |
| CanRisk (BOADICEA) | Used worldwide | About 4 million assessments since 2020 (own count, Cambridge University Health Partners prospectus). Outside tests: honest percentages, weak sorting |
| PREDICT Breast | Used | Outside tests in the Netherlands, Sweden, Slovenia, Egypt |
| OSAIRIS | Used at Addenbrooke's; a second trust per the university | Own test: time saved, planted errors partly missed |
| Capsule sponge with AI sorting | NHS pilots | 910 patients, no randomized comparison |
| Cystic fibrosis home AI (Floto) | Trial announced 2022, up to 500 adults | No results found |
| Adjutorium for breast cancer | Web tool from the makers | Makers' test on two registries. No outside test found |
| Adjutorium for COVID-19 (CPAS) | Trialled by NHS Digital, 2020 | Paper says deployed, gives no hospital count. One London example: 35 predicted, 42 admitted. No patient outcomes (doi 10.1007/s10994-020-05921-4) |
| AutoPrognosis, SynthCity, HyperImpute, TemporAI, CliMB, AgentScore | Research code | See below |

## Did outsiders repeat it?
- **AutoPrognosis, against:** Dutch intensive care, logistic regression best (0.675). US cohort of 23,413 people: its heart score sat in a group scoring 0.649 to 0.685, below a new model (0.782) that its own authors built (doi 10.1016/j.pcad.2026.03.002).
- **AutoPrognosis, for:** US knee surgery group, 0.703 against 0.592 to 0.680 (doi 10.1177/23259671241291920). Only 55 failures among 960 people, so weak proof.
- **GAIN (filling gaps), three answers:** best in Hong Kong (PMC8059005; one author, Jin-sun Yoon, is at UCLA like GAIN's team, so not fully independent). Beaten by simple trees in Statistics Canada's journal, which could not reproduce the original results. Outside the leading group in Mons.
- **Treatment effects:** Curth's own critique is already in our files. A 2026 Luxembourg preprint agrees: simulated tests pick different winners from real data, and simple methods do well (arXiv 2605.10430).
- **Synthetic data:** Imperial showed the usual privacy check misses real leaks (arXiv 2505.01524; did not test SynthCity by name). Cambridge's own review: 34 of 37 studies had no outside test, none was used in care (doi 10.1093/jamia/ocag102). SynthCraft: added fake patients did not improve prediction.

## Libraries: alive or not (what I saw)
| Library | Licence | Last release seen |
| --- | --- | --- |
| AutoPrognosis | Apache-2.0 on GitHub; package page also says BSD | March 2025, 8 open issues |
| SynthCity | Apache-2.0 | Not visible; 51 open issues |
| HyperImpute | MIT | February 2023 |
| TemporAI | Apache-2.0 | December 2023 |
| CliMB | Apache-2.0 core, AGPL-3.0 extras | Not visible |
| CATENets, Interpretability, Data-IQ | Not checked | Pages did not load |

## Contradictions
- **AgentScore:** the summary says it beats other score makers. Its own table: AutoScore 0.72, logistic regression 0.72, AgentScore 0.71. The authors set AutoScore aside as "not checklist-deployable".
- **CanRisk:** Danish team reports AUC 0.80 for all ages, but 0.61 at ages 50 to 69 (doi 10.1038/s41416-025-03247-3). Dutch screening gave 0.60 (doi 10.1038/s41523-026-01017-9). Mixing ages flatters a model. The Dutch test had no gene score.
- **Kourtzi:** the paper says AI sorting "improves outcomes". It is an after-the-fact search in a stopped trial, and one of two thinking tests showed no effect.
- **Biology inside networks:** Lio has written on both sides. His 2026 paper with Turin says random wiring does as well.
- **Digital twins:** Amsterdam with Ercole matched known average effects of lying face down (4,935 patients, 6 hours, one hospital; doi 10.1186/s40635-026-01004-1). It did not show the right answer for each person.

## Who did what (care needed)
- OSAIRIS is Addenbrooke's and Microsoft, not CCAIM. CanRisk is Cancer Genetic Epidemiology, not CCAIM.
- The national heart-scan AI (FFR-CT, 27 hospitals, doi 10.1038/s41591-025-03620-y) is HeartFlow, a company. Its senior author has a Papworth link but is now in London. Company staff are authors.
- "M. van der Schaar" on Dutch cancer blood-test papers (mSTOP) is a different person.
- "CANRISK" in Canadian diabetes papers is a different tool.

## Found nothing, or not checked
- Beresford and Gkrania-Klotsas antibiotics: only infection papers and outbreak reports. No tested model.
- Rueckert at Cambridge: no current Cambridge tool found.
- Not opened: arXiv author listing for van der Schaar, lab repository list, AgentScore repository, CATENets, SynthCity and Interpretability package pages, the ISRCTN trial page, camradiotherapy.org.uk. MRC Biostatistics Unit and THIS Institute not searched.
- Many papers were read through a page-reading tool, which can miss tables. No code was run. Alumni page may be out of date.

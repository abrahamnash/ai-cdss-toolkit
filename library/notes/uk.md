# UK universities outside Cambridge: notes

Searched by AI on 31 December 2026. Mostly summaries, plus key passages of five full papers. No code was run. No clinician has checked this.

## Single most important finding
**A risk score helps only when it comes with a next step, and its percentages must be reset in each place.**
- Swansea: a general risk list with no clear plan raised emergency admissions (230,099 people). Dundee: a list of named, fixable drug risks, with paid review time, cut bleeding admissions by a third.
- Bowel cancer model from Nottingham: too low in Oxford (observed/expected 1.52), too high in Sheffield (0.78). Frailty model tested in Bradford: ranking 0.86, but only a quarter as many care home moves as predicted.

## Answers to the three questions
**Tested outside home or in trials:** see works_uk.jsonl. Other trials worth knowing:
| Trial | Result |
| --- | --- |
| INFANT, 47,062 births, computer reading of baby heart traces ([2017](https://doi.org/10.1016/S0140-6736(17)30568-8)) | No benefit: 0.7% poor outcomes in both groups |
| REDUCE, King's, 79 practices ([2019](https://doi.org/10.1136/bmj.l236)) | Antibiotics down 12%; no clear effect in under 15s or over 84s |
| CHICO, Bristol, children's coughs ([2023](https://doi.org/10.1136/bmj-2022-072488)) | No fall in antibiotics |
| QUiPP app, King's, early labour ([2021](https://doi.org/10.1371/journal.pmed.1003689)) | Accurate (0.90), yet no fall in needless admissions |
| STarT MSK, Keele ([2022](https://doi.org/10.1016/S2665-9913(22)00159-X)) | Matched care gave no gain beyond back pain |
| IMPPP, Bristol and Exeter, many medicines ([2026](https://doi.org/10.3310/GJRP0919)) | No fall in poor prescribing |
| Kidney alerts plus training, five hospitals ([2019](https://doi.org/10.1681/ASN.2018090886)) | Deaths unchanged, shorter stays |
| Breathing-test AI, Leicester and London ([2025](https://doi.org/10.1056/AIoa2400804)) | 9 points better diagnosis on written cases; only 57% finished |
| Public using language models, Oxford ([2026](https://doi.org/10.1038/s41591-025-04074-y)) | Models alone named the condition in 94.9%; people using them under 34.5%, no better than controls |

**Open code and licence, as seen:**
- Exeter stroke project: MIT on one [repository](https://github.com/samuel-book/thrombolysis_clinical_trials_ml_paper), CC BY 4.0 on [Zenodo](https://zenodo.org/records/13310710). Best licence found.
- Oxford bowel test checker: CC BY-NC (no commercial use). Exeter diabetes: three repositories GPL-3.0, the rest show none.
- Code but licence not read: SPARRAv4 (Durham and Edinburgh), argumentative-llms and iv_to_oral (Imperial).

**Smaller places beating famous ones:** Exeter (treatment choice), Leeds (five-country test), Liverpool (trial of check gaps), Dundee (five years in use), Swansea (trial showing harm), Durham (why updating a live score adds bias), Nottingham and Sheffield (openly retested model).

## Contradictions
- **Do explanations matter?** Imperial's drip-to-tablet study: opened 9% of the time. Imperial's mock ward: eyes did not go to explanations when advice was unsafe. Queen Mary builds its whole model around explanation, with no large test yet.
- **Do doctors catch bad advice?** Mock ward: 92% rejected unsafe advice, 29% rejected safe advice. This clashes with trials elsewhere in the library where wrong AI misled doctors. Small, simulated, specialist doctors.
- **Kidney alerts:** shorter stays in the UK trial, no change in outcomes in the national study already in the testing file. The UK trial added training and a checklist.
- **Subtypes of diabetes** remain popular, yet direct prediction beat them inside a trial.
- **Travel losses:** London psychosis score 0.85 fell to 0.71 in Sussex ([2025](https://doi.org/10.3389/fpsyt.2025.1584719)). Death score needed resetting in Rotherham ([2024](https://doi.org/10.1016/j.ijmedinf.2024.105497)).

## Near misses, all worth a look later
- CoDE-ACS heart attack score, Edinburgh: 0.953 across seven outside groups ([2023](https://doi.org/10.1038/s41591-023-02325-4)). Care guided by it has not been shown to help in what I read.
- CURIAL (Oxford, four hospital groups) and HAVEN (Oxford, four hospitals, 0.901): strong tests, but one is COVID only and I found no trial of the other.
- ROAD2H (King's and Imperial): reasons for and against through FHIR and CDS Hooks; 20 mock cases, five lung doctors ([2024](https://doi.org/10.1002/lrh2.10391)). Fits our plumbing.
- Prediction under intervention, Manchester ([2026](https://doi.org/10.1002/sim.70849)): risk if you do act, over repeated visits.
- Outside my area but useful: a Norwegian trial of pain decision support in which function improved less often with the tool ([2025](https://doi.org/10.1097/j.pain.0000000000003456)).

## Searched, nothing found
Results of ERICA (Exeter, cancer prompts) and BRIT2 (Manchester, antibiotics): both registered as finished, no results posted on the pages read. No tested tool found from Hull, Lincoln or Plymouth, on light searching.

## Not checked or refused
- GitHub fetch limits: SPARRAv4, argumentative-llms licence, Exeter SGLT2 scripts. Exeter expert page and one trial page needed a permission that did not come.
- 11 places not searched (see coverage_uk.csv). Warwick's screening reviews were seen by title only.

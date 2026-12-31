# Companies: notes (31 December 2026)

**Most important finding:** who runs the test changes the answer. The same product, OpenEvidence, lost when outsiders tested it and won when it supplied the questions and paid the raters.

## Three open tools to reuse now
1. **InterpretML** (MIT): the readable risk model. Race it against plain regression, which beat it in Tanzania ([study](https://doi.org/10.3389/fpubh.2026.1983266)).
2. **Epic seismometer** (BSD-3-Clause): checks any model at your own hospital. No published test of the tool itself was found.
3. **Open Health Stack / Android FHIR SDK** (Apache-2.0): offline phone screens and decision rules. No trial found.

Next in line: EconML (MIT, 0.17.1, 18 November 2026) for treatment effects. The library's own reviews show such models often fail, so use it for study, not advice. Medplum (Apache-2.0) is an option for storing records.

## What "open" really allows (as seen on the pages)
| Tool | Really allows |
| --- | --- |
| CoDoC | Apache-2.0 label, but the notice bars clinical use of any kind. Archived September 2024 |
| MedGemma family | Google's own terms. Clinical use needs regulator approval where it applies. Google can restrict use |
| TabPFN | Code Apache-2.0. Version 2 weights: open with credit. Versions 2.5, 2.6, 3 and 3.5: non-commercial. For 2.6 even the outputs can't be used commercially. SAP announced it was buying the maker in 2026 |
| Bioptimus slides models | First version Apache-2.0. The next is non-commercial, and altered copies can't be shared |
| NVIDIA NV-Segment-CT | "For research purposes and not for clinical usage" |
| Microsoft health imaging models | Not meant for clinical settings as they are |
| Owkin Phikon-v2 | Named a non-commercial licence. Its text was not read |
| Kintsugi voice model | Apache-2.0. The page gives no accuracy figures |

**Pattern:** two makers opened version 1 and closed later ones. Save the exact version and its licence.

## Contradictions
- **OpenEvidence.** [NYU](https://doi.org/10.1038/s41591-026-04431-5): 100 questions, it lost to general chatbots. [Feng and Jena](https://arxiv.org/abs/2606.28960): 620 questions, it won by 25 to 39 points. In the second, staff helped plan the study, ran the survey and paid raters; 1.8% of doctors replied. The first used questions asked of a chatbot, which may favour chatbots. Neither measured patients.
- **ColonFlag.** Tied with the stool test on [11 cancers](https://doi.org/10.1136/bmjgast-2021-000639). On [143 cancers](https://doi.org/10.1136/bmjgast-2024-001372) it would have missed 27 against 10.
- **TREWS sepsis.** [The study](https://doi.org/10.1038/s41591-022-01894-0) linked quick alert confirmation to fewer deaths. [Critics](https://doi.org/10.1101/2022.08.08.22278526) say it compared busy with attentive care, not tool with no tool. The [authors' re-check](https://doi.org/10.1101/2022.09.13.22279688) gave a smaller gain. Both sides own companies.
- **HeartFlow, paid for both times.** [FORECAST](https://doi.org/10.1093/eurheartj/ehab444): no saving, same outcomes, fewer invasive tests (19% against 25%). [PRECISE](https://doi.org/10.1001/jamacardio.2023.2595): fewer needless invasive tests, but heart attacks were 13 against 5, too few to be sure.

## Also checked, not in the main list
- [ACCESS eye trial](https://doi.org/10.1038/s41467-023-44676-z): 100% of young people got an eye check against 22%. Public money, but an author invests in the maker. It measured checks done, not sight.
- [AI heart tracing, Mayo](https://doi.org/10.1038/s41591-021-01335-4): weak hearts newly found in 2.1% against 1.6% of 22,641 adults. Mayo paid, and licenses the tool.
- [Ada symptom checker](https://doi.org/10.2196/64028): 363 Berlin patients, no gain in satisfaction, no harm seen.
- [Prenosis sepsis score](https://doi.org/10.1056/AIoa2400867): 0.81 outside, by its own staff. No trial result found.
- InsightRX was the dosing software in the DOLPHIN trial (in the library): no shorter intensive care stay.
- [Recalls](https://pmc.ncbi.nlm.nih.gov/articles/PMC12374217): 60 of 950 AI devices recalled, 43% of recalls within a year. More common without clinical testing.
- [173 radiology products](https://doi.org/10.1007/s00330-025-11830-8): 66% have any published study, and 45% of studies were independent of the seller.

## Not found or not checked
- Philips, Siemens, Bayer, Elsevier, Merative, Quantiles, Evidation, Flatiron, Unlearn, InterSystems, Dedalus: one or two joint searches gave no repository worth opening. This isn't proof that none exists.
- IBM's two toolkits: last AIX360 release seen is v0.3.0, year not shown. UQ360 has no releases. Not recommended.
- Penda Health: no public code found. DoseMeRx: no trial found. Annalise, Caption, Tempus, Watson for Oncology and Babylon: no patient trial opened.
- Pages that failed or were limited: Prenosis trial record, two PubMed Central pages, one GitHub page, a PDF of TREWS interests. Interests of the ColonFlag, Epic review and eye-screening authors are not checked.
- No code was run. Most papers were read as summaries. "Use" on a study means use its lesson.
- This search was run by a Claude model, and Claude was one of the chatbots in both OpenEvidence studies. Have a person check that section.
- Paper summaries came from PubMed.

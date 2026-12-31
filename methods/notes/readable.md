# Notes: readable models

According to PubMed, arXiv, medRxiv and the lab pages listed in the two data files. "Accuracy" below means AUC: 0.5 is guessing, 1 is perfect.

## The single most important finding
**When both models see the same few facts, complexity adds about nothing at a new hospital. When the complex one sees more (blood tests, history), it can gain about 0.03, which rarely changes care except in the sickest.** In 15 Danish hospitals the gain was 0.035, worth at most 1.9 per 10,000 patients overall but up to 78.1 per 10,000 among those scoring 7 or more ([Katsiferis](https://doi.org/10.1101/2025.10.12.25337794), preprint). This is our reading across studies, not a pooled figure.

## Correction to what the library says now
- **Clinicians removing curves (Muenster, already in the library).** "Accuracy held" is true at home only. I read the [full paper](https://doi.org/10.3389/fmed.2022.960296): "Both models were trained again on the MIMIC-IV data." So the edited model was never carried to a second hospital. At home, its best earlier version scored 0.681, then 0.680 after editing. On the measure they cared about most it went from 0.130 to 0.119, within the noise.
- **ESRP sepsis score (already in the library).** Its summary says it equals a plain regression at home. The full table shows the plain regression did better at both new hospitals: 0.809 against 0.784, and 0.835 against 0.822 ([paper](https://doi.org/10.1016/j.eclinm.2026.104346)). Rounding to points cost something when it traveled.

## Contradictions
- **Head injury.** Rotterdam found no gain from machine learning, 11,022 patients, few facts ([2020](https://doi.org/10.1016/j.jclinepi.2020.03.005)). Shanghai found a gain with 54 facts ([2023](https://doi.org/10.1089/neu.2022.0221)). Both tested in the same European project. Number of inputs is the likely reason.
- **2HELPS2B.** Duke's news page claims 63.6% less monitoring. Outside its makers: 36.3 to 23.8 hours in North Carolina, and 22.5% less in [Texas](https://doi.org/10.3389/fneur.2025.1643069), where monitoring still ran longer than the score advised. None was randomized.
- **2HELPS2B with short tracings.** [Japan](https://doi.org/10.1016/j.jns.2025.125665), 287 patients: 0.84, and 0.8% had seizures at score 0. But [Manitoba](https://doi.org/10.1017/cjn.2023.241) estimated short tracings miss 2 to 4 times more seizures than the score's own 5% limit.
- **Readable can still mislead.** Caruana's own group showed equally accurate readable curves can conflict ([2020](https://arxiv.org/abs/2006.06466)). In tests with 3,800 participants, people followed a clear model no more closely than a hidden one, and one test found its errors harder to spot (a repeat did not) ([Microsoft](https://arxiv.org/abs/1802.07810)).
- **Explanation can travel while accuracy does not.** Breast X-ray model: 0.84 at Duke, 0.74 at Emory, explanations still on target ([2025](https://doi.org/10.1371/journal.pone.0320091)).

## Famous comparisons that do not answer the question
- [Grinsztajn](https://arxiv.org/abs/2207.08815) (France) removed tables where a simple model came within 5% of the complex ones. It cannot show that complex beats simple.
- [McElfresh](https://arxiv.org/abs/2305.02997), 176 tables: for many, a simple baseline ties or light tuning matters more than the method. No new-site test in either.

## Where the simple score loses
- Boston emergency data, home test only: 7-item AutoScore 0.846, boosted trees with 64 inputs 0.880, nurse triage level alone 0.804 ([Singapore](https://doi.org/10.1038/s41597-022-01782-9)).
- Singapore survival race: AutoScore 0.867 against 0.893 for deep learning, but 0.788 against 0.794 in US data ([2026](https://doi.org/10.34133/hds.0449)).
- Korean blood infection score, 8 items: 0.825. One blood test alone: 0.808 ([2026](https://doi.org/10.1038/s41598-026-48275-y)). Always compare with the best single test.
- England, breast cancer: plain regression 0.858, boosted trees 0.821, tested region by region ([BMJ 2023](https://doi.org/10.1136/bmj-2022-073800)).
- COVID-19: none of 22 models beat oxygen level or age alone ([London](https://doi.org/10.1183/13993003.03498-2020)). The 4C points score did best across 18 countries (0.80) but over-predicted deaths ([review](https://doi.org/10.1136/bmj-2021-069881)).

## Can a doctor choose among equally good models?
**Untested.** The Duke papers propose it and give no study with doctors. In 50 imaging datasets, near-equal models disagreed on 20 to 30% of patients ([Spain](https://doi.org/10.1007/s00330-026-12932-7)). A health-care case study found the promises may not hold when places are scarce ([MIT](https://arxiv.org/abs/2503.16621)).

## Searched and found nothing
- A clinician-edited model carried unchanged to a second hospital. HACHI is the nearest, and its second site was used in tuning.
- A randomized trial of any AutoScore, FasterRisk or explainable boosting tool.
- A medical formula-finding (symbolic regression) tool compared with a simple score outside. One Danish kidney model did hold up outside, 0.86 then 0.88 ([2026](https://doi.org/10.1136/bmjdhai-2025-000172)), after adjusting its baseline.

## Not checked
csinva.io (needed a permission that did not come), the HACHI code page (fetch limit, twice), one Research Square preprint on warning scores, the Duke groin infection paper (page failed), the three original failed COVID-19 repeats (read through the makers' reply), Letham, and Nori's and Singh's current titles. No code was run.

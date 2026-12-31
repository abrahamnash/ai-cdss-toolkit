# Regions: notes

**Most important finding.** AI that looks best on paper fell back when tested in local, everyday use, and local teams proved it.
In Rwanda, models beat doctors in a desk study. In real visits, health workers made the right referral 97.9% of the time and the best original model 94.9%.

## African explanations: the honest answer
- **Explanations of a prediction, judged by African clinicians or patients: none found that we could open.**
- **Plain-language AI output, judged by African clinicians: yes.** Rwanda (6 raters, English and Kinyarwanda), Kenya (physician panel, 1,469 visits), Nigeria (2 raters).
- **Judged by African patients: none found.**
- **One lead could not be opened.** A University of Technology Sydney thesis, "Culturally Adaptive Explainable AI for Mobile Health System: Bridging Trust, Understanding, and Language Barriers in West African Healthcare" (handle 10453/197874). The site refused. It may fill this gap, so read it before claiming nobody has done this.
- Near misses: Attai (Nigeria, doi 10.4258/hir.2025.31.2.125) built LIME charts plus ChatGPT wording and reported no clinician rating. Nyatuka (Kenya, doi 10.2196/94828) asked 10 newborn staff about a paper tool and says plainly it did not test transparency or trust. Lumumba (Kenya) used SHAP with nurses in design but gave no ratings, and its AUC of 1.0 suggests a fault.
- A 2026 review of clinicians' views on explained AI (doi 10.1371/journal.pdig.0001417) found 16 studies and none from Africa.
- Searched: PubMed (4 queries on explanations, trust and user studies, by country name), web in English (7) and French (1), arXiv, ACL AfricaNLP. Not searched: Arabic, Portuguese-speaking Africa, Swahili, Amharic. Egypt was only skimmed.

## Contradictions
1. **Rwanda, same partners.** Desk study: all models beat clinicians (doi 10.1038/s44360-025-00038-1). Silent trial: none beat health workers at referral. The comparisons differ: written answers by doctors, against live decisions by health workers.
2. **Chagas, same team, same idea.** A field campaign reported 100% of cases caught, from 13 cases (doi 10.36660/abc.20260032). The larger study, which tested and weighted people the AI had cleared, caught 34.3%.
3. **Chagas, others failed too.** The first model scored AUC 0.80 at home, 0.68 and 0.59 outside (doi 10.1371/journal.pntd.0011118). In an open contest of 111 teams, scores also fell by about 64% on the same general population data (arXiv 2510.02202).
4. **George Institute.** The same style of phone tool worked for depression in villages, missed its recovery goal in city teenagers, and did nothing for blood pressure (India) or heart risk (Australia).
5. **Explanations in India.** Static charts raised false trust. Explanations people could edit made some challenge the AI. Neither study was controlled. Doubt may also have come from confusion.
6. **Robot Laura.** Published AUC 0.961 against an audit showing about double the true deaths. An earlier before and after study cited in the audit found no change in time to antibiotics (p = 0.85).

## Overlaps
- UFMG and Uppsala are one team. ExPreS (Brazil) was tested outside in Manipal, India: AUC 0.735, no better than another simple score (doi 10.5005/jp-journals-10071-24663).
- PATH and Digital Umuganda sit behind most Rwandan and Kenyan language-model papers, so these are not independent of each other.
- The George Institute links the Australian and Indian trials.

## Good works left out to keep the list short
- **PETRUSHKA is missing from the library and fits "choose a treatment".** Randomized trial in Brazil, Canada and the UK, 540 people: 17% stopped their antidepressant by 8 weeks against 27% (doi 10.1001/jama.2026.1327). Oxford-led, not blinded, much missing data. Summary read.
- RAIS-DR, Mexico: open eye-photo model. Catches 91% against 98% for EyeArt, with fewer false alarms (96% against 76% cleared).
- HelpMum, Nigeria (arXiv 2609.22110): extra training made vaccine answers worse. Serious problems rose from 13 to 38. Raters were staff.
- SAFE-WAIT, Sydney (medRxiv 2025.06.23.25330154): sepsis flag for waiting rooms. One hospital, low uptake, compares risk groups and not with and without the tool.
- AI embryo choice, 14 clinics in Australia and Europe (doi 10.1038/s41591-024-03166-5): 46.5% pregnant against 48.2%. Failed to show it was as good.
- Entelai, Argentina (doi 10.1016/j.ibmed.2020.100014): 54 doctors, AI raised cases caught from 47% to 61% but cleared fewer healthy people (79% to 75%).
- Lima, Peru (doi 10.1371/journal.pgph.0002031): an Indian tuberculosis X-ray AI caught 91% but cleared only 32% in hospital patients.

## Searched and found thin
- No randomized AI trial from Chile, Colombia, Peru or Mexico. One SciELO-type search in Spanish and one in Portuguese, so this is not proof of absence.
- India: no outside-tested sepsis or intensive care model worth listing. Wadhwani AI's tuberculosis tool reports use in 10 states but no controlled result. I-TREC and the Telangana pregnancy trial: protocols only.
- Australia: no trial result for the Queensland sepsis model. Torus and Therapeutic Guidelines dosing tools were **not searched**.

## Not checked or refused
- University of Technology Sydney thesis; ACM page (paper read from the author's own site); two Nature pages (read from PubMed or a university copy).
- Zenodo licence for the BRAIx code and GitHub samitrop/iaelectrocadiogram: fetch limit reached. Vashistha's CV: redirect loop, so no supervisor links are claimed.
- "Full" means the key sections of the full text, often through a page-reading tool, not every line. The Laura audit was read to about two thirds.
- No code was run. Nobody's supervisor is stated unless a page said so, which happened once (Audencio Victor).

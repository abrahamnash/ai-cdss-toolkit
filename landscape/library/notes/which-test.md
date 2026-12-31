# Notes: which test next, or stop?

## The single most important finding
**Rules that say "you can stop now" have cut tests without clear harm in real trials. Tools that only score how suitable a test is mostly have not.** We found no machine learning tool, built to choose among many tests one after another, that has been tried on patients.

## Best starting recipe (our judgement, built from the works below)
1. Name the action first. If no result could change what we do, do not test.
2. Estimate the chance of disease now, with a simple score checked at this hospital.
3. Set two lines with clinicians: below the first, stop. Above the second, treat. Test only in between (Pauker and Kassirer).
4. For each test: (chance the result crosses a line x good done) minus harm, cost and delay. Pick the highest. If none is above zero, stop. Formula: Böttcher and Felder.
5. Look two steps ahead only for tests that travel in pairs. One step is usually enough (AFABench).
6. Say on the card: "This test would change the plan in about X of 100 people like this."
- **Baseline to beat:** the same short fixed list for everyone with this complaint, in the same order (as in ELMO), plus the local rule where one exists (YEARS for lung clots). Also compare with random order and with "stop now".
- **Judge by:** missed serious disease first, then tests avoided, then delay. Never by accuracy alone.

## Read in full first
1. Böttcher and Felder 2025 (how to decide). Free full text: PMC12533563.
2. Mullainathan and Obermeyer 2022 (how old records mislead, and how to check honestly). Free full text: PMC12497445.
Then von Kleist, before judging anything on old records.

## Contradictions
- **Stop rules work, or do they?** Lung scans fell in France (PROPER 23% to 13%; MODIGLIANI 40.0% to 30.4%). But optional advice did nothing in Calgary (225 doctors, 10.1007/s43678-021-00170-3) or Germany (JAMA 2025). Doctors opened the Calgary tool in only 38% to 45% of cases. The Dutch HEART score trial was safe but saved little, as doctors did not act on "low risk" (10.7326/M16-1600). So a rule must be the agreed pathway, not a hint.
- **US scan advice** cut targeted scans by 6% but not total scans (10.1371/journal.pone.0213373).
- **Are doctors bad at this?** On Microsoft's puzzles: about 20% right in the 2025 preprint, 36.1% in Science 2026 once reference tools were allowed. In Munich's test: 87.5% to 92.5%. The rules of the test explain much of the gap.
- **Smart or simple?** DIME's makers beat fixed lists. A separate Swedish benchmark found one fixed list among the best on diabetes, bank and intensive care data. Columbia found little gain over random on some real data. In a 2026 paper on belly pain (2604.05116), a random test order (84.8%) beat a popular language model method (74.9%).
- **Fewer tests is not better health.** Of 153 comparisons in 140 trials of tests, only 18% improved patient outcomes (10.1016/j.jclinepi.2013.12.008). Accuracy did not predict benefit.
- **Notes or patients?** In Nigeria, far-off reviewers liked AI plans; doctors on site saw little or no gain.

## Overlaps
- Horvitz co-wrote Pathfinder (1992) and is last author of the Science 2026 paper.
- The Taiwan ultrasound trial is from the group behind the heart tracing alert trial already in the library.
- e-POCT (Tanzania 2017, 3,192 children, 10.1371/journal.pmed.1002411) orders two blood tests only for some children: failures 2.3% against 4.1%, antibiotics 11.5% against 29.7%. ePOCT+, from the same Swiss and Tanzanian group, is already in the library. **So the library did have a clinician trial of guided testing; it was filed under treatment.**

## Useful but not in the list
- Learned planning for blood panels (Princeton, ICLR 2023, arXiv 2302.10261): similar accuracy at far lower test cost, old records only, two result tables disagree, no licence seen.
- EDBench-CP (Singapore, arXiv 2611.34994): best AI missed a dangerous cause in 30.2% of cases, doctors 33.6% (different case sets). Code not out.
- ACTMED (Cambridge, arXiv 2510.18988): small public data sets, about 1,000 patients in all. Afa4cate (AISTATS 2025) picks tests for treatment choice, made-up data only.
- Test worth can be missed if results are cut into yes or no (10.1177/0272989X261471178).

## Searched and found nothing
A trial of a tool choosing among many tests in sequence. A trial of decision curves used at the bedside. A follow-up trial by Mullainathan and Obermeyer. A full paper for RAPIDx AI results.

## Not checked or refused
- mediatum.ub.tum.de (a document that may be von Kleist's thesis): blocked by a bot check. ACTMED code page: rate limit twice. Science full paper: summary, press release and a commentary only.
- Janisch, Shim and EDDI: seen only through the Swedish survey. PECARN and Scottish troponin trials: summaries read, not listed.
- Most works were read as summaries. We ran no code. PubMed supplied the trial summaries.

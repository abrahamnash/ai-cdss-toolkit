# Notes: newest (first public 1 July to 31 December 2026). Written 31 December 2026

**Most important finding.** Nothing overturns a pick. Two rules need sharper wording (4 and 5), and one rule gains a new part (6: check over time, not only at each hospital).

## The 3 newest things to know
1. **Doctors are a weaker safety net than we assume.** Rushed, they took [more wrong advice](https://doi.org/10.64898/2026.10.29.26366324) (29.6% to 50.8% leaned at least halfway to it). A chatbot told to mislead raised harmful choices [from 2% to 49%](https://doi.org/10.64898/2026.10.05.26364541). Both are preprints on written cases.
2. **A simple readable score with a booked next step now has a randomized win.** [AURA](https://doi.org/10.1056/AIoa2600112): 43 against 138 days to diagnosis. One centre, makers' own test, no health outcome.
3. **From 28 December 2026 US record systems need not show where a prediction tool came from** ([HTI-5](https://www.govinfo.gov/content/pkg/FR-2026-10-28/html/2026-21943.htm), p. 67941). Our answer card must do it.

## Each pick and rule in the library README
- **Risk: simple score. Stands, stronger.** Also [thyroid nodules, Spain](https://doi.org/10.1371/journal.pdig.0001828) (regression 0.838, forest 0.843, no clear difference) and [heart screening, Germany and UAE](https://arxiv.org/abs/2609.11838): ten methods within 0.005; two leaking inputs were worth about 0.05. The readable model kept up.
- **Which treatment: risk times average effect. Stands, now openly argued.** For change: [cefepime model](https://doi.org/10.1093/ajrccm/aamag544). Also a [published reply](https://doi.org/10.1093/aje/kwag294) to the Zurich failure paper in our library. The reply itself admits robustness is not yet shown.
- **How much: drug-level models. Stands.** No new trial with a health outcome found. A [Turkish newborn study](https://doi.org/10.3389/fphar.2026.1985125) (61 babies, not randomized) reached targets more often, yet 63% to 83% still missed.
- **Explanation: readable from the start. Stands.** No new trial tested whether explanations are true. Watch [TICL3](https://arxiv.org/abs/2610.39506) (Bar-Ilan): readable per patient and slightly ahead of explainable boosting, but no medical data and no code found.
- **Language: fixed sentences first. Stands.** Still no trial of a language model against a good template for clinicians.
- **Rule 1 stands. Rule 2: add a timed round.** Rule 3 stands.
- **Rule 4 is too strong on "only when urgent".** [eSTEPS](https://doi.org/10.1001/jamanetworkopen.2026.39240): non-urgent, one-click orders, 9% fewer people falling.
- **Rule 5 is incomplete.** [Kidney trial](https://doi.org/10.1001/jamanetworkopen.2026.22554): the next step did come sooner and nothing improved. Suggested: "A finding must lead to a step that is known to work, and that step must get done."
- **Rule 6: add "and keep checking".** [Amiens](https://doi.org/10.1186/s41512-026-00250-x), and [Korea](https://doi.org/10.1093/jamia/ocag210): error in the percentages grew 1.81 times while sorting held at 0.79 to 0.82. Shifting only the average fixed just 15% there, but all of the average error in Amiens. So diagnose first, then choose the fix.
- **"Which test next: no clinician trial" is out of date.** AURA, ScreenTrustMRI and [YEARS in cancer](https://doi.org/10.1001/jama.2026.10676) (698 patients, 22% skipped the scan safely, no AI) are all randomized.

## Contradictions
- **Does a model find who benefits?** Yes inside one trial (cefepime); no across two stroke trials (Zurich). Same drugs, same trial is the easier exam.
- **Does heart AI save lives?** The [npj review](https://doi.org/10.1038/s41746-026-02690-7) (seen second-hand) pooled 12 trials: deaths 16% lower. The [August review](https://pmc.ncbi.nlm.nih.gov/articles/PMC13475654/) would not pool deaths and found only 3 trials with hard endpoints.
- **Patients with a chatbot:** in a [Sichuan field trial](https://arxiv.org/abs/2607.08706) (179 doctors), offering it before the visit cut prescriptions 4.6 points and raised testing 2.7 points. Not shown to be good or bad.
- **"Show similar past patients"** (an idea in our README): giving similar cases to a language model [did not help](https://arxiv.org/abs/2611.38231) more than random ones. That says nothing yet about doctors.

## Rules and regulators (not legal advice)
- **US:** the FDA page still shows the January 2026 decision-support guidance. Its August 2026 paper on generative AI asks questions only; comments closed 19 October.
- **EU:** [Regulation 2026/1744](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ%3AL_202601744), in force 27 July 2026. High-risk AI inside regulated products: now 2 August 2028. Listed stand-alone uses: 2 December 2027.
- **EU, not law yet:** a [Council text](https://data.consilium.europa.eu/doc/document/ST-16416-2026-INIT/en/pdf) would move medical devices out of the AI Act's main track, and add an exemption for tools hospitals make for themselves. Worth watching.
- **Canada:** nothing on decision software dated July to December 2026 on two Health Canada news pages.

## Licences and code
- **TabPFN-3.5** (September 2026): [weights ban commercial or production use](https://arxiv.org/abs/2609.17895). Research and testing are fine. Do not build a product on it.
- Useful but left out because an earlier version predates July: a [Berlin pipeline](https://doi.org/10.1093/ehjdh/ztag124) where the language model reads and ordinary code calculates (agreement 0.78, against 0.32 for the language model alone).

## Retractions and corrections
- None of 97 library works checked in PubMed (of 110 with a DOI) shows a retraction. Several carry routine corrections. We did not read what each one changed.

## Searched and found nothing, refused, or not checked
- No randomized test of "not sure" ranges with clinicians in this window. One PubMed search for Gaucher tools found only a cell-modelling paper.
- Behind a login: ESC results for LIGHT-precision (China, choosing blood pressure drugs) and a Hamburg surgery tool. Ask the authors.
- GitHub was rate limited, so two code licences are unread. Nature pages and the FDA paper on regulations.gov refused.
- KDD, MLHC, ML4H, CHI, CSCW and AMIA were barely searched. Most works were read as summaries.
- NEJM AI and Lancet papers were read as summaries only, so side harms such as extra biopsies are unknown.
- Source of journal summaries: PubMed. DOI links are given beside each work.

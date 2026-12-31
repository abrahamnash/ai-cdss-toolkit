# Choosing a treatment: notes

**Most important finding.** Yes, a few randomized trials improved patient outcomes, but no trial found tested a causal forest or similar "personal benefit" model by letting it assign treatment. The one large trial of risk-score tailoring (ABC-AF, Sweden) stopped early with no benefit.

## Correct the library: "baseline risk times the average trial effect"
- "20 of 23" does not support this rule. I re-read the review. It scored studies that LOOKED at effects across risk groups.
- Of those 23, 13 found a fixed relative effect (12 credible). In 10 the relative effect also changed with risk (8 credible). There the rule would mislead.
- In those 10: high-risk patients gained most in 5, middle-risk in 3, lowest-risk in 2. The authors say plain "risk magnification" is "not always confirmed".
- The credibility score also favours risk models by design (one factor, set in advance). The authors say so. One of them (Kent) led the guidance being judged.

**It can claim:** a sensible first estimate of absolute benefit. Calibrated better than models with many interactions (doi 10.1016/j.jclinepi.2019.05.029). Good enough in the 30,510-patient GUSTO-I trial.
**It cannot claim:** that it finds who responds differently, that the effect is truly fixed, or that using it improves health.

**How fixed are relative effects?**
- Within trials: 1 of 18 showed a change (Kent 2016), but single trials have little power.
- Across trials: 12% to 18% changed with risk; 28% with a model that handles noise (doi 10.1016/j.jclinepi.2024.111327).
- 1998, 115 pooled analyses: linked to risk in 31% for risk difference, 13% for risk ratio, 14% for odds ratio (Schmid, summary).
- 551 reviews: ratios steadier than differences; no winner between the two ratios (Deeks 2002, summary).

**When it fails:** risk is driven by things that also change the drug's effect (heparin in COVID-19 helped the least sick); very high risk where treatment is futile; fixed harms; common events over long follow-up.
**Suggested wording:** "Start with baseline risk and the trial effect. Test one extra term: does the effect change with risk? Show harms separately. Beat 'treat everyone' before use."

## Trials of choosing for the individual (summary read unless in the works file)
| Result | Trials |
| --- | --- |
| Better outcome, with doubts | PETRUSHKA (UK, Brazil, Canada); GOLDEN BRIDGE II (China); PREPARE (7 European countries); ImmunoSep (Greece, no gain in deaths); StratCare (in library); STarT Back (UK, not repeated in Denmark or the US TARGET trial) |
| Guided by a bedside sign, not a model | ANDROMEDA-SHOCK-2 (19 countries, Latin American lead): win ratio 1.16, mostly less time on organ support, doi 10.1001/jama.2025.20402 |
| Small or fading | PRIME Care gene test for depression: +2.8 points over 24 weeks, gone at week 24, doi 10.1001/jama.2022.9805. TAILORED-AF (Germany): 88% v 70% free of AF, no gain for all rhythm problems, doi 10.1038/s41591-025-03517-w. AID-ME (tiny, in library) |
| Better decisions, health unchanged or unproven | INSPIRE skin infection (US): 28% less broad antibiotic, doi 10.1001/jamainternmed.2025.0887. RTID bowel surgery (China): stomas 18.6% v 40.5%, leaks 2.4% v 2.7%, one team, doi 10.1038/s41467-026-73565-4. ePOCT+ (in library). Cameroon contraception app |
| No benefit | ABC-AF (Sweden); PReDicT (in library); PROFILE biomarker in Crohn's, doi 10.1016/S2468-1253(24)00034-7; STRAP joint biopsy, doi 10.1016/S2665-9913(23)00241-2; KAT-AKI, doi 10.1001/jama.2024.22718; IMPROVE-multi, doi 10.1001/jama.2025.17235; PELICAN, doi 10.1001/jama.2026.18574; OPTIMIST IVF dose, doi 10.1093/humrep/dex318 |
| Harm when matching was wrong | LIVE (France): 21% put in the wrong lung group; 65% of misclassified patients died v 32%, doi 10.1016/S2213-2600(19)30138-9 |

This list is wide, not complete. Cancer gene-matching trials were not searched.

## Contradictions
- Inoue (Kyoto) and Athey say treat by predicted benefit, not risk (9.36 v 1.65 points). But their "risk" was only blood pressure, there was no separate test trial, and their C-for-benefit of 0.90 looks too good (GUSTO-I gave 0.525). The PATH review notes two causal forest papers on these same trials disagreed.
- Doi: only odds ratios travel. Chu and Greenland: neither ratio does. Huitfeldt: risk ratio for benefit, survival ratio for harm. The Mayo counts show no difference between the two.
- "Same for everyone" keeps winning: iCBT (Germany), Crohn's (PROFILE), and Shalit's diuretic model, which was not clearly better than "lower it for all" (45.8% v 37.6%, one hospital).
- AI Clinician: Jeter found giving no drugs scored better than doctors. Nauka (Pittsburgh) found key inputs missing in emergency care. No randomized trial found; one hidden-advice study planned 15 patients.
- Trials that randomize twice (Murphy, Laber, Kosorok, Moodie line): 103 papers reviewed, none explored deeply tailored rules (doi 10.1136/bmjopen-2025-105506).

## Not checked, or found nothing
- Fetch limits or errors: PETRUSHKA code licence, grf licence (CRAN), a 2025 npj paper on causal machine learning for care coordination.
- PETRUSHKA was read through a page-reading tool that stopped before the end. Kent 2016 and van Klaveren 2019 full texts were not available.
- No code was run. Susan Murphy, Bica, Qian, Seedat, Yoon and Alaa papers were not opened.
- No Indian or African trial of model-guided treatment choice was found, apart from Cameroon.

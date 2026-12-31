# North America: notes

**Most important finding.** Tools helped when a short score was tied to one clear action. COACH (Toronto) is the best case: low risk goes home with a fast clinic visit, and fewer people died or came back. Tools that only showed a risk, or gave advice staff refused, changed nothing for patients.

## Which tools changed patient outcomes, and can we reuse them?
- **Yes, random-order trial:** COACH heart failure score (free web calculator, terms not read). Alberta dye limit (company software, rebuild needed).
- **Clots fell, but deaths were higher:** IMPROVE-DD. Never quote one without the other.
- **Better drug choice, stay no longer:** INSPIRE. The toolkit and risk rule pages said "Coming soon" when read.
- **Claimed fewer deaths, weak proof:** ePNa (order chosen by the team), STORM (only after adjusting), RWJBarnabas rapid response (before and after, doi 10.1056/AIoa2500973, adjusted odds 0.82).
- **Open licence seen by us:** drotr (MIT) and the Wisconsin ten-treatment model (Apache 2.0). No tool had both a clear outcome win and an open licence.

## Contradictions
1. **Pneumonia.** ePNa in Utah adults: deaths 8.6% to 4.8%. Vanderbilt tested pneumonia tools in children with real randomization: drug choice no better (doi 10.1002/jhm.13101), bed choice no better (doi 10.1002/jhm.13391). Different ages, but the stronger design found less.
2. **Clots.** New York adults: fewer clots. Cleveland Clinic, 10 hospitals: score used for 24% of patients, clots not clearly fewer (doi 10.1161/CIRCOUTCOMES.123.010359). Vanderbilt children (CLOT): good model (0.80), but teams accepted 25.8% of advice, and clots were 0.9% against 0.7% (doi 10.1001/jamanetworkopen.2023.37789).
3. **Same team, opposite results.** Calgary's tool before a scan cut kidney injury. Its alert after injury did not (16.0% against 17.5%, doi 10.1016/j.ekir.2024.07.025).
4. **Same model family.** Wisconsin saw fewer readmissions among patients seen. Rush, Chicago, did not.
5. **STORM.** Its headline is 22% lower odds of death. Its own table shows 6.9% with review and 6.7% without.

## More failures worth knowing (all summary reads)
- Child sepsis prompt, Colorado: shock odds 1.12, no gain (doi 10.1542/peds.2024-069478).
- Kidney specialist visit set off by a model, Chicago: kidney injury 42% against 36% (doi 10.1001/jamanetworkopen.2026.22554).
- Delirium prompt before surgery, Mount Sinai: 35.1% against 32.7%, and few were checked (doi 10.1213/ANE.0000000000008318).
- Heart failure patch for veterans, LINK-HF2: readmission 16.3% against 18.7%, not a clear difference (doi 10.1016/j.jchf.2026.103422).
- Ventilator nudges, Penn (doi 10.1186/s13012-026-01500-8). Gut infection test orders, Minnesota (doi 10.1017/ice.2026.10626).
- MedSafer, McGill: stopping risky drugs rose from 29.8% to 55.4%, drug harms 5.0% against 4.9% (doi 10.1001/jamainternmed.2021.7429). Makers own the company.
- Opioid support, HealthPartners: more treatment orders, no change in overdose or death (doi 10.1001/jamainternmed.2025.2535).
- Dementia finder, Indiana: AI alone found no more cases (10.3% against 12.4%); AI plus a short questionnaire did (15.4%) (doi 10.1001/jamanetworkopen.2025.42222).

## Good works left out for space
- **Showing doubt**, Michigan: pharmacists resisted bad AI advice 83.3% of the time with doubt shown, 76.7% without. Only 30 people (doi 10.2196/64902).
- MyLungHealth, Utah: 31,303 people, lung scan orders 20.5% against 19.2%. The clinician tool is free on request through SMART on FHIR.
- Delirium model, Mount Sinai: 0.91 at a sister hospital with no retraining, but only about 1 in 4 alarms true (doi 10.1001/jamanetworkopen.2026.42142).
- Medicaid text messages: no tool was safe to sort urgent messages alone (doi 10.1186/s12911-026-03763-z).
- Rural child blood pressure, Essentia: training in person beat online training for the same tool (doi 10.1093/jamia/ocag031).

## Stanford, MIT and Harvard in 2026, briefly
- **Harvard:** a message at the first visit raised stopping of risky drugs to 36.8% from 26.8% (doi 10.1001/jama.2025.26967). A fall prevention tool cut coded falls a little, 19.3 against 21.2 per 100 patient-years (doi 10.1001/jamanetworkopen.2026.39240). MEDLOG is a standard diary for every AI use (doi 10.1038/s41586-026-11510-7); no licence seen.
- **Stanford:** ChatEHR report: about 0.73 invented and 1.60 wrong facts per summary (arXiv 2602.00074). Self-reported, no patient outcomes.
- **MIT:** we found nothing newly tested in patients. One narrow search, so not proof.

## Searched and thin
- Meharry, Howard, Morehouse, Drew: no tested support tool found by address search. Many papers, none a trial or outside test we could use.
- Manitoba: no trial of the kidney failure equation found. McMaster, Laval, Waterloo, Queen's, Saskatchewan: nothing met the bar.
- Results still awaited: Vanderbilt clot trial (2027), Oregon blood pressure app (finished 2026), SickKids vomiting trial, S-PATH, Minnesota head injury clots, Native-RISE (2028).

## Not checked or refused
- GitHub pages for S-PATH (site refused) and drotr (limit; MIT seen on its own package page). Wisconsin SMART-AI code page did not open. Two Nature pages refused; read through PubMed Central.
- "Full" means key sections, often through a page-reading tool. No code was run. No supervisor links are claimed, since no page stated one.
- Main sources: PubMed and ClinicalTrials.gov. Conference papers in computer science were barely searched, so method work is under-counted. The original place names not listed as "well" got one or two shared searches.

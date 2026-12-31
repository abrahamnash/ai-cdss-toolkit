# Europe: notes

**Most important finding.** In Europe's real trials, plain rules that end in an action helped patients or doctors. Accurate scores and similar-case suggestions mostly did not.
A daily checklist app cut deaths after pancreas surgery from 5% to 3% across a whole country. A better-than-doctors death score in Maastricht changed 1 plan in 644.

## What we were missing, by action
- **Choose a treatment:** Leiden (Nan van Geloven). Two risks side by side for one baby, plus free software (ipeval, September 2026) to check such predictions fairly.
- **How much, when:** LOGIC-Insulin (Leuven, Hasselt) hit the sugar target. A 9,230-patient trial of that target then showed no patient gain.
- **Which test next:** PORSCH (Netherlands) and automatic test orders before surgery (Madrid).
- **Where, how fast:** MADLAD (Uppsala), a live ambulance trial. The gain is borderline.

## Contradictions
1. **Maastricht against itself.** The score reached 0.94 there in a desk study (doi not shown on the page read), then 0.84 in the trial, and changed nothing.
2. **Dutch checklists.** PORSCH helped a lot. A similar national checklist for chronic pancreatitis (26 centres, doi 10.14309/ajg.0000000000003995) missed its target for pain and quality of life. Fast danger with a clear next step suits a checklist better.
3. **Similar cases, same city.** selfBACK helped a little in primary care (52% against 39% improved), gave nothing in specialist care, and SupportPrim did worse on function. This questions our library idea "how did I do on patients like this".
4. **Blood pressure AI.** Amsterdam's HYPE-2 trial (doi 10.1097/CCM.0000000000006518) found 63% less low pressure. Twente found a plain alarm just as good. Aarhus showed that trials with a gain often gave more treatment.
5. **Drug alerts.** Fewer, chosen alerts worked in nine Dutch units. General systems did little: EBMeDS in Belgium (doi 10.1186/s13012-019-0955-6), CODES in Italy (10.1001/jamanetworkopen.2019.17094), COMPASS in Switzerland (10.1016/S1473-3099(22)00308-5).
6. **Explanations.** Vienna (32 doctors): more stated trust, no change in how far they moved. Pavia (10 clinicians): SHAP was liked most, with 86% going along with the tool.
7. **Emergency calls.** Copenhagen's AI beat dispatchers alone but giving them the alert made no clear difference. Uppsala's tool did help a little.

## Overlaps
- Leiden, Utrecht and London (Keogh) share one line of work, so treat their papers as one voice. Leiden also tested Utrecht's SMART2 score and found it understates risk in poorer and non-Western patients (doi 10.1136/openhrt-2025-003882). Our library suggests a tool built on SMART2.
- "Similar models, different answers" (Dresden) repeats the Manchester finding already in the library, now with lab repeat tests.
- Paul Elbers (Amsterdam) both builds dosing tools and co-writes the blood pressure critique.

## Good works left out to keep the list short
- **Antibioclic, Nantes** (doi 10.2196/60535): 2,501 family doctors. A visit showing the tool cut antibiotics 4.4%. Nobody measured use of the tool, and it was not compared directly with a plain visit.
- **AutoKinetics, Amsterdam** (10.1186/s13054-022-04098-7): right dose for 69% against 3% for one antibiotic, no gain for three others. A cost study advised against rollout (10.1007/s10877-024-01257-9).
- **PRIMA-eDS** (10.1136/bmj.m1822): 3,904 older people, fewer drugs, no clear change in hospital stays or deaths. **OPTICA, Bern** (10.1136/bmj-2022-074054): inconclusive.
- **I3LUNG, Milan** (10.1038/s41591-026-04488-2): cancer drug choice model fell to 0.55 to 0.72 outside. A trial is running.
- **Milan and Palermo sepsis model** (10.2196/55492): five hospitals, may decline to answer. 0.75 to 0.95 outside.
- **ShockMatrix, Grenoble** (10.1016/j.lanepe.2025.101340): AI equal to trauma doctors, live.
- **Dresden hospital-only agent** (10.1038/s41591-026-04609-x): asks itself repeatedly and keeps only steady answers. Half of cases kept, 98.9% right. Old records only.
- **Graz:** confusion alerts and GlucoTab insulin advice are in live use, without a randomized trial that we found.
- **TAILORED-AF, Munich** (10.1038/s41591-025-03517-w): AI-guided heart ablation, 88% against 70% free of the rhythm at a year, but no gain on all rhythm faults.
- **Readable and argument-based:** Coimbra (personal rules, matched regression), Lille SOPHIA trees (10 countries), Ljubljana (doctors argue with the model), Cyprus ArgEML (open code), Bielefeld (7 and 8 doctors). None has a patient trial.
- **Inria** (10.1093/gigascience/giaf016): the usual error score picks the worst treatment-effect models. Use the "R-risk".

## Searched and found thin
- Central and eastern Europe, the Baltics, Greece, Portugal and Türkiye: about ten searches, mostly English. Many reviews and one-hospital models, almost no patient trials. PubMed misses local-language work, so this is not proof of absence.
- No published results found for ADFICE_IT (Dutch falls trial) or SMITH ASIC (German lung trial). Plans only.

## Not checked
- GitHub: the fetch service hit its limit, so licences for the Maastricht, Basel and Uppsala code were not seen. A Sorbonne archive page and one Swedish thesis page would not open.
- PORSCH, alerts, DDX-BRO and Aarhus were read as summaries. The exact PORSCH cut-offs are in a figure we could not read.
- "Full" means the key sections, sometimes through a page-reading tool. No code was run. Percentages for Madrid X-rays and heart tracings before the change were worked out from the paper's counts.
- Most job titles come from paper affiliations, so they may have changed. Those rows say "partly".

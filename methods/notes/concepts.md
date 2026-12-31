# Notes: models that reason through named signs, and trees turned into networks

**Most important finding.** The honest way to add or drop a factor comes from medical statistics, not from concept models or DJINN. The Utrecht heart scores add a factor by simple arithmetic, with a large outside test. Vanderbilt's submodels drop one by refitting the rest. Both can be rebuilt in plain code.

## Which could let a doctor change a factor and see an honest new answer?

| Method | Change possible | Honest? | Code and licence |
| --- | --- | --- | --- |
| Flexible SMART2 / SCORE2 | Add a factor | Mostly. Overlapping factors get counted twice | SMART2 R guide on GitHub, no licence found |
| Pattern submodel, submodel approximation | Drop a factor | Yes, if enough patients. Check the margin of error too | First: code, licence not checked. Second: no code found |
| Refit a small readable model | Both | Yes, if tested again each time | Our suggestion, already possible with common tools |
| HACHI (San Francisco) | A team steers the list, then it refits | Partly. One doctor per case, one centre | Code exists, licence not checked |
| ECBM (KAUST) | Drop a named sign | An estimate, close to a refit | Code exists, licence not checked |
| CEM and TabCBM (Cambridge), PyC (IBM) | Correct a sign's value | Not by itself | MIT, MIT, Apache-2.0 |
| PECLIDES | Favour or play down factors | No. It re-ranks old rules without refitting | Python 2.7, no licence found |
| DJINN | None built in | No | BSD |

**Correcting a value isn't dropping a factor.** Most concept papers only do the first: "this sign is present, not absent". Abraham's question is the second.

## Contradictions
- **Do corrections help?** Computer tests with perfect answers say yes (Koh 2020: knee error fell from above 0.4 to about 0.3). Tests with people mostly say no (Cardiff: 12 skin experts; Trento: 705 lay people).
- **Is hidden information leaking past the signs bad?** Harvard (arXiv 2106.13314) and Cambridge (2105.04289) said yes. Espinosa Zarlenga now argues some is needed when the list of signs is incomplete (2606.10669).
- **Can training fix harmful partial corrections?** King's College London says yes (2610.21750). A 2026 paper led by a Carnegie Mellon author says less harm came with less benefit in all 21 breast ultrasound comparisons (2611.22084).
- **Dropping a factor.** The 2020 pattern-submodel paper is positive. Leiden (2611.36653) finds failed fits and false certainty in small samples.
- **Tree starts.** The makers report gains. In a rerun by a Singapore team with a rival method (2611.00919), DJINN was best of the network starts on a diabetes table but behind the newer method on most others. A Michigan physics team found a plain random forest slightly ahead of DJINN (2011.05866).

## Checks on the seeds
- **The NeurIPS 2020 link isn't about models that read sequences.** It is "On Completeness-aware Concept-Based Explanations" by Yeh (Carnegie Mellon) with Been Kim and others at Google. It doesn't mention them.
- **The likely intended paper is MEME (arXiv 2012.06954),** by Kazhdan, Dimanov, Jamnik and Liò. His public code for it is named MEME-RNN-XAI, which supports the match. On intensive care deaths, the copied tree scored 79.7% against 85.5% for the original, using only cases where the original was most confident.
- **CME** was tested on shapes and birds, never on patients.
- **DJINN medical use:** one study used it on lab test liquids, not patients (PMC10901350). No patient study found.
- **DJINN and factor weights:** the paper offers none and calls the method a black box.
- **PECLIDES:** no user test with clinicians. No sequel or independent repeat found.

## Also worth knowing
- **Early warning score test (Harvard and Imperial, 2022):** on intensive care records, corrections made leaky models worse and helped yes-or-no ones.
- **Post-hoc concept models (TMLR 2024 repeat):** most claims held, but the model-editing claim couldn't be reproduced.
- **Bases still carry bias:** in Leiden, SMART2 ranked patients weakly (AUC 0.63) and underestimated risk in deprived and non-Western patients (https://doi.org/10.1136/openhrt-2025-003882, from PubMed). Adding a factor doesn't fix that.
- **HACHI's first model scored 0.92, but leaked answers inflated it.** Later rounds removed the fault and scored about 0.90 to 0.91.
- **Duke's sets of equally good models (2303.16047)** take seconds to minutes to build, then answer in under a second when a doctor asks for a rule such as "risk never falls with age". No clinician test, no licence found.

## Searched, found nothing
A patient study of DJINN. A trial where doctors add or drop a factor. A repeat of PECLIDES. A concept model for tables tested in a second hospital. TabCBM's exact numbers.

## Not checked or refused
- Müller's Munich thesis (access denied). TabCBM paper on OpenReview (failed). Breast MRI page on Springer (failed; read through PubMed Central instead).
- GitHub limited our visits: MEME, HACHI, ECBM and pattern-submodel licences. The Cardiff code page wasn't opened. No licence claim is made for any of these.
- Several student pages may be old, so current jobs are often unconfirmed.
- **Reading depth:** a reading tool pulled facts from the full papers, so all are marked "summary". Only the breast MRI passages were read directly. No code was run.

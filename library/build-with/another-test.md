# Is another test worth it?

**Build it as the agreed path, with a clear stopping line. Optional advice mostly changes nothing.**

| It worked | It didn't |
| --- | --- |
| [Canadian neck rule](https://doi.org/10.1136/bmj.b4146): scans fell from 61.7% to 53.3%, and rose where it wasn't used. No fractures missed | [Canadian head rule](https://doi.org/10.1503/cmaj.091974), much the same method: scans rose with it (62.8% to 76.2%) and without it (67.5% to 74.1%) |
| [The YEARS rule for lung clots, in people with cancer](https://doi.org/10.1001/jama.2026.10676): as safe as scanning everyone, and 22% avoided a scan. But it didn't cut needless scans as hoped | [75 lab tools](https://doi.org/10.3390/jpm16110555): none has shown a gain in a hard outcome, such as death. Most were never tested for it |
| [Swedish prostate screening](https://doi.org/10.1056/NEJMoa2406050): biopsy only if the scan shows something. Harmless cancers under half | |

## Steps for the kit

1. Ask the complaint first, then show tests.
2. Does a readable rule already say "no test needed"?
3. **Calculate the chance. Don't ask the doctor for it.** After a positive mammogram, [clinicians said 50%](https://doi.org/10.1001/jamainternmed.2021.0269). The evidence says 3 to 9%.
4. Name the plan for each result. Same plan either way? Stop.
5. Subtract the harm, including the tests that follow.
6. Of the tests that can change the plan, do the safest and cheapest first.
7. Sort into clear yes, clear no, or test again ([Alzheimer's in two steps](https://doi.org/10.1038/s43587-023-00471-5)).
8. Follow up everyone who skipped.

**Real decisions that fit:** `emerge-092` (possible lung clot: start here), `pediat-012` (head scan for a child), `critic-147` (daily blood tests in intensive care).

**Data:** the MIMIC-IV set of 2,400 people with belly pain, where tests are revealed step by step. These are real hospital records, so they need an agreement in your name.

**Has machine learning ever picked the next test for real patients?** Yes, for one fixed next test. An AI heart tracing that prompted a heart scan [found more weak hearts](https://doi.org/10.1038/s41591-021-01335-4): 2.1% against 1.6% of 22,641 people. A similar Mayo trial [found more liver disease](https://doi.org/10.1038/s41591-025-04058-y). We found none that **chose among several tests, step by step**. Fixed rules have, as in [e-POCT](https://doi.org/10.1371/journal.pmed.1002411).

**Our engine today** can suggest the test that removes most doubt even when no result would change the plan. It also says "do the test" when the chance is blank. Fix these first.

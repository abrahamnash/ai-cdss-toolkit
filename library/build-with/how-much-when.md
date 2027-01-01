# How much, when, how long?

**Build a tool that says keep going, repeat, check sooner or review now. Never a dose.** The best trials below did change doses, but by a plan that doctors had agreed. The tool says *when to act on the plan*. Better numbers on a lab report often don't mean better health.

| Patients did better | Only the numbers did |
| --- | --- |
| [STRONG-HF](https://doi.org/10.1016/S0140-6736(22)02076-1): heart failure drugs raised fast, in planned steps. Death or readmission 15.2%, against 23.3%. Stopped early, and a test maker paid | [TARGET](https://doi.org/10.1007/s00134-021-06609-6): antibiotic level on target in 37%, against 15%. Patients no better |
| [NOR-DRUM B](https://doi.org/10.1001/jama.2021.21316): planned infliximab checks. 73.6% kept control, against 55.9% | [Automatic oxygen](https://doi.org/10.1016/S2352-4642(25)00351-7) for 1,082 preterm babies: no better outcomes |
| [SAPS](https://doi.org/10.1016/S1473-3099(16)00053-0): a blood marker for stopping antibiotics. Shorter courses, and deaths 20% against 25%. A [larger later trial](https://doi.org/10.1001/jama.2024.26458) also shortened them, but saw no fewer deaths | [72 of 72 studies](https://doi.org/10.1038/s41746-026-03034-1) of machine-learned sepsis dosing only looked back at old records |

NOR-DRUM B corrects our earlier note that no drug-level trial showed better health.

## Steps for the kit

1. Name the dangerous moves first. Rules always win.
2. Are there enough readings?
3. Is the change real? Use each test's own swing, from the [open table](https://github.com/caraulani/biological-variation).
4. **Start a new trend line after every dose change.**
5. Compare acting with waiting.
6. Set the next check by how long the drug takes to settle.
7. Write the way back: what counts as worse, and what to do then.

**To keep doses out:** allow only fixed answers, have no dose field, and block any number with a drug unit, including in text from a language model.

**Real decisions that fit:** `primar-026` (hold a blood pressure drug when kidney tests rise), `psychi-017` (lithium and slowly falling kidney function), `critic-028` (stop or narrow antibiotics).

**Data:** invented people first. Then real intensive care records, such as HiRID or MIMIC-IV, which need an agreement in your name.

**Our engine today** draws one line straight through a dose change. In invented people whose reading was climbing again after a change, it often said "keep going" (39% to 77% of runs, depending on the set-up). It also assumes every test swings by 5% unless you change that. Fix these first.

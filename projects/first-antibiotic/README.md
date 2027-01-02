# First antibiotic

[← Our tools](../README.md)

**Which antibiotic should this patient start on, before the lab knows which one works?** And later, would a tablet work on this germ?

> **Plan only. Nothing is built yet.** Research only. No clinician has reviewed it. Never use it for patient care.

A germ test takes a day or more to say which drugs work, so the first choice is a guess from the patient's history and local patterns. Too narrow and the infection spreads. Too broad and resistance grows.

## The decisions

Each link opens its choices and the facts that settle it.

| Decision | How far AI should go |
| --- | --- |
| [Which first antibiotic for kidney infection or urinary infection with fever?](https://abrahamnash.github.io/clinical-decision-atlas/map/#infect-061) | ● AI recommends, the clinician decides |
| [Cover an old resistant urine organism in the first antibiotic dose?](https://abrahamnash.github.io/clinical-decision-atlas/map/#emerge-282) | ▲ AI informs, the clinician decides |
| [Which first antibiotics for hospital-acquired pneumonia in a patient not on a ventilator?](https://abrahamnash.github.io/clinical-decision-atlas/map/#infect-158) | ▲ AI informs, the clinician decides |
| [Which oral drug to finish treatment of a gram-negative bloodstream infection?](https://abrahamnash.github.io/clinical-decision-atlas/map/#infect-127) | ● AI recommends, the clinician decides |
| [Which tablet for a woman's bladder infection resistant to the usual drugs?](https://abrahamnash.github.io/clinical-decision-atlas/map/#infect-286) | ● AI recommends, the clinician decides |

They come from the [Clinical Decision Atlas](https://github.com/abrahamnash/clinical-decision-atlas), where AI wrote them from public guidance.

## Why this one is ready to build

The data is open, large and free for any use. Three US health systems share records in nearly the same layout, so a model made on one can be tested on the others.

| Data | Patients | Role |
| --- | ---: | --- |
| [Stanford](https://datadryad.org/dataset/doi:10.5061/dryad.jq2bvq8kp) | 283,715 | Build |
| [UT Southwestern](https://datadryad.org/dataset/doi:10.5061/dryad.0rxwdbsd5) | 237,258 | Test somewhere new |
| [East Carolina](https://datadryad.org/dataset/doi:10.5061/dryad.7sqv9s55x) | 261,217 | Test in a rural system |

Stanford lists past germs, past antibiotics, past resistance, blood tests, vital signs and other illnesses, all before the germ test. It lists which of 55 drugs would work. Its paper is [here](https://doi.org/10.1038/s41597-025-05649-7).

**What it can't show:** whether the patient got better, which drug was given after the test, its dose, or whether it was given by IV or as a tablet. So it can say which drugs would kill the germ in the lab. It can't prove the patient did better.

## Who has tried

| Tool | Where | Lesson to take |
| --- | --- | --- |
| [Pacmed urine infection adviser](https://doi.org/10.2196/27795) | Netherlands, family doctors | Shows the expected success of each antibiotic for one patient |
| [OneChoice](https://doi.org/10.1371/journal.pone.0331266) | Lima, Peru | Turns rapid germ tests into a named antibiotic |
| [Hospital antibiotic helper](https://doi.org/10.1016/j.ijantimicag.2024.107142) | Taichung, Taiwan | Predicts resistant staph and suggests treatment |
| [Antibiotic alerts](https://doi.org/10.1093/jac/dkw468) | Sherbrooke, Canada | Checks each order against local rules and sends odd ones to a pharmacist |

More are in [`library/systems.csv`](../../library/systems.csv).

## Next steps

1. **Download the three sets.** Each needs a free Dryad account. Skip Stanford's 20 GB illness file at first.
2. **Start with urine infection**, where there are most tests. Predict which common drugs would work.
3. **Beat the simple rule first:** the last germ test, plus local patterns.
4. **Test on the other two systems** before changing anything.
5. **Ask an infection doctor and a pharmacist** whether the suggestion would change what they do.

Patient records never go in this repo, only totals. To start the code: `python -m cdss new infect-061 --folder ../first-antibiotic`.

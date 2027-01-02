# First antibiotic

**Which antibiotic should this patient start on, before the lab knows which one works?** And later, would a tablet work on this germ?

> **Plan only. Nothing is built yet.** Research only, never for patient care. No clinician has checked this page.

A germ test takes a day or more to say which drugs work, so the first choice is a guess from the patient's history and local patterns. Too narrow and the infection spreads. Too broad and resistance grows.

## The decisions

| Decision | Choices | What it turns on | AI’s role |
| --- | --- | --- | --- |
| **Which first antibiotic for kidney infection or urinary infection with fever?** `infect-061` | narrow IV or oral agent; broader agent for resistance risk; carbapenem or newer agent for shock with resistance risk | sepsis or shock, resistance on prior urine cultures, recent antibiotic exposure, local resistance rates, allergy, kidney function | AI recommends, the physician decides |
| **Cover an old resistant urine organism in the first antibiotic dose?** `emerge-282` | Carbapenem now; Other drug matched to the old culture; Usual first choice with early culture review | sepsis signs, months since that culture, organism and sensitivities, recent antibiotics, allergy, local resistance | AI informs, the physician decides |
| **Which first antibiotics for hospital-acquired pneumonia in a patient not on a ventilator?** `infect-158` | one drug active against Pseudomonas; add resistant staph cover; two gram-negative drugs plus staph cover; narrower drug when early and low risk | IV antibiotics in past 90 days, shock or need for breathing support, prior resistant germs, unit resistance rates, days in hospital, allergy | AI informs, the physician decides |
| **Which oral drug to finish treatment of a gram-negative bloodstream infection?** `infect-127` | fluoroquinolone; trimethoprim-sulfamethoxazole; high-dose oral beta-lactam; stay intravenous | susceptibility report, absorption, infection source and control, long QT or tendon risk, kidney function and potassium, drug interactions | AI recommends, the physician decides |
| **Which tablet for a woman's bladder infection resistant to the usual drugs?** `infect-286` | nitrofurantoin or fosfomycin; pivmecillinam; gepotidacin; sulopenem with probenecid | susceptibility report, fever or flank pain, pregnancy, kidney function, long QT and interacting drugs, gout or uric acid stones | AI recommends, the physician decides |

They come from the [Clinical Decision Atlas](https://github.com/abrahamnash/clinical-decision-atlas), where AI wrote them from public guidance.

## Why this one is ready to build

The data is open, large and free for any use. Three US health systems share records in nearly the same layout, so a model made on one can be tested on the others.

| Data | Patients | Role |
| --- | ---: | --- |
| [Stanford](https://datadryad.org/dataset/doi:10.5061/dryad.jq2bvq8kp) | 283,715 | Build |
| [UT Southwestern](https://datadryad.org/dataset/doi:10.5061/dryad.0rxwdbsd5) | 237,258 | Test somewhere new |
| [East Carolina](https://datadryad.org/dataset/doi:10.5061/dryad.7sqv9s55x) | 261,217 | Test in a rural system |

Stanford lists past germs, past antibiotics, past resistance, blood tests, vital signs and other illnesses, all before the germ test. It lists which of 55 drugs would work. Its paper is [here](https://doi.org/10.1038/s41597-025-05649-7).

**What it can't show:** whether the patient got better, which drug was given after the test, its dose, or whether it was a drip or a tablet. So it can say which drugs would kill the germ in the lab. It can't prove the patient did better.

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

Patient records never go in this repo, only totals. To start the code: `python -m cdss new infect-061 --folder first-antibiotic-kit`.

# Screen and connection

**One still card: a small table, with the open options side by side, one row for each thing that can happen, and whole numbers out of 100.**

| Rule | Evidence | How sure |
| --- | --- | --- |
| Show only the options still open | 77% read the benefit correctly with two options as icons, against 51% with four bars ([1,619 women](https://doi.org/10.1002/cncr.23959)) | Fairly |
| For doctors, numbers in a table. Pictures of people are for patients | The picture trials were in patients and the public. The first doctor to see 100-dot pictures here didn't find them clear | **Unsure.** One doctor so far |
| If you use pictures, keep them still | With pictures people filled in themselves, [61.6% chose the clearly better treatment](https://doi.org/10.2196/jmir.1665), against 73.8% with still ones | Fairly |
| One row for each outcome | [2,242 adults](https://doi.org/10.1177/0272989X241258466): 0.58 more right answers out of 12 | Fairly |
| One number in front, its range one tap behind | Ranges cut full understanding [from 74% to 42%](https://doi.org/10.1016/j.pec.2016.01.009) | Unsure: 147 people judging a made-up drug |
| One hard stop for the worst errors, quiet for the rest | Where the system blocked the order, the worst drug clashes were stopped [100% of the time, against 34%](https://doi.org/10.1197/jamia.M2808) where it only warned | Fairly. Not randomized |
| The doctor answers first | Studies disagree | **Unsure** |

The [first kit's card](../../examples/teaching-kit/which-treatment/screen/card.py) follows these, except the hard stop.

## The connection

**CDS Hooks** lets a record system ask an outside tool for advice. **FHIR** is the shared format for records.

| Step | Use | Licence |
| --- | --- | --- |
| The rules to follow | [CDS Hooks specification](https://github.com/HL7/cds-hooks) | Apache-2.0 |
| First test | [CDS Hooks Sandbox](https://github.com/cds-hooks/sandbox), a pretend record system | Apache-2.0 |
| Code to borrow, with care: it answers at a non-standard address, so record systems won't find it unchanged | [HealthChain](https://github.com/healthchainai/HealthChain) | Apache-2.0 |
| First real record system to try | [Bahmni](https://github.com/Bahmni/openmrs-module-cdss), open, from India | MPL-2.0 |
| Invented patients | [Synthea](https://github.com/synthetichealth/synthea) | Apache-2.0 |

**What would make it fail**

1. **Cards can vanish.** Bahmni shows a card only if it names the drug or condition just entered.
2. **Record systems support only part of CDS Hooks.** A [Yale pilot](https://doi.org/10.1002/lrh2.70104) met this. It ran for 3 months with 19 clinicians.
3. **Being inside the record doesn't guarantee success.** In [162 trials](https://doi.org/10.1136/bmj.f657), advice there did worse. Asking for a reason to overrule went with success.

**Still missing:** studies of colour-blind users, and which hooks Epic and Oracle really support.

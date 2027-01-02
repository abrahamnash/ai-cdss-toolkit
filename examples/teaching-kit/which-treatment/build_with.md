# What to build it with

AI picked these from about 2,800 entries on 1 January 2027. Most were read as summaries. **No clinician has checked them.** The evidence for each is in [`library/papers.csv`](../../../library/papers.csv) and [`library/code.csv`](../../../library/code.csv).

## The short answer

**Start with the person's risk and the average effect from a trial. Add a personal effect only if the trial shows one.** Some tools beat usual care. We found no finished trial where a learned "personal benefit" model beat the single best treatment for everyone.

| For choosing person by person | Against |
| --- | --- |
| [PETRUSHKA](https://doi.org/10.1001/jama.2026.1327): 17% stopped their antidepressant, against 27% with usual care. Much data was missing, and people knew which group they were in | [Ulcerative colitis](https://doi.org/10.1186/s12874-026-02982-2): scope findings clearly predicted who gained from a drug, yet using them didn't clearly improve choices |
| [TAILORx](https://doi.org/10.1056/NEJMoa1804710), 6,711 women: women with a middle gene score did as well without chemotherapy. Some aged 50 or under did gain from it | [222 antidepressant trials](https://doi.org/10.1371/journal.pone.0237950): results were no more spread out on the drug than on placebo. That doesn't prove everyone responds the same |
| [CUPISCO](https://doi.org/10.1016/S0140-6736(24)00814-6): for cancer of unknown origin already controlled by chemotherapy, gene-matched drugs kept it from growing for 6.1 months, against 4.4. The drug maker paid | [Online therapy](https://doi.org/10.1001/jamanetworkopen.2026.31282): following the model did worse than treating everyone |

## Layer 1, the machine learning base

| Job | Use | Licence | Its limit |
| --- | --- | --- | --- |
| Test whether benefit differs | [grf](https://github.com/grf-labs/grf), R | GPL-3.0: if you share a product built on it, share its code | One trial is usually too small to find real differences |
| Combine many trials | [multinma](https://doi.org/10.1093/jrsssa/qnaf169), R | GPL-3 | Needs a statistician |
| Weigh harms and wishes | [smaa](https://github.com/gertvv/rsmaa), R | GPL-3 | If nobody asked the person, it describes imaginary people |
| Update the risk as readings arrive | [JMbayes2](https://github.com/drizopoulos/JMbayes2), R | GPL-3 or later | Assumes the shape of the trend |

## Layer 2, the reasons

| Job | Use | Licence | Its limit |
| --- | --- | --- | --- |
| Short rules for who gains | [CRE](https://github.com/NSAPH-Software/CRE), R | GPL-3.0 | If only one rule passes its tests, it discards it |
| Reasons for a benefit, tested | [LIFT-XAI](https://github.com/q8888620002/LIFT-XAI) | Apache-2.0 | From reading the code, one of its two tests looks broken |
| Does the rule beat chance? | [evalITR](https://github.com/MichaelLLi/evalITR), R | GPL-2 or later | Yes/no treatments only |
| How to explain a benefit | [A guide with a made-up trial](https://doi.org/10.1002/sim.70375) | None found | Real trials are messier |

**Don't** explain "risk with the drug" and "risk without it" separately and subtract the reasons. That mostly finds what drives risk, not benefit.

**Don't** judge it by "C-for-benefit" alone. It is a popular score for how well a tool ranks who gains, and it [can reward a worse model](https://doi.org/10.1186/s41512-023-00147-z).

## Layer 3 and the screen

| Job | Use | Licence | Its limit |
| --- | --- | --- | --- |
| Words | Fixed sentences, already in the kit | Ours | Plain |
| Numbers | A small table, already in the kit | Ours | Seen by one doctor |
| A second checker, after ours | [MedVAL](https://doi.org/10.1038/s41746-026-03084-5), runs on your own computer | MIT | Let a quarter of unsafe texts through |
| Layout to copy | [Depression Medication Choice](https://doi.org/10.1001/jamainternmed.2015.5214): pick a worry, compare every drug on it | Ideas only | Patients were more involved, not healthier |
| Open page to study | [Predict Prostate](https://github.com/WintonCentre/predict-prostate), tested in a trial | EPL in its readme, no licence file | Ask before copying |
| Page parts | [NHS.UK React components](https://github.com/NHSDigital/nhsuk-react-components) | MIT | No charts |

More in [the screen page](../../../library/build-with/screen.md).

## Data to test it

| Data | Access | Good for |
| --- | --- | --- |
| International Stroke Trial: 19,435 people given aspirin, heparin, both or neither | Open now. Listed in [`library/datasets.csv`](../../../library/datasets.csv) | **The first real test.** Randomized, large and free |
| SPRINT and ACCORD, blood pressure trials | On request. Your **university** has to sign, and may need ethics approval | Two trials, so one can check the other |
| The heart-hole trials | Published numbers only | Trying the kit from a paper alone |

## Tests an honest kit must pass

| Test | In this kit |
| --- | --- |
| Beats giving everyone the one best option | Yes, in `proof.py` |
| Works in a different trial, not a slice of the same one | Yes, on invented trials. There, 19% more people had the event than it expected, and the card says so |
| People promised a 5-point gain really gain about 5 | Partly. Most groups match. People promised the least from medicine B may do worse on it. [Better ways to test this exist](https://doi.org/10.1002/sim.70724) |
| Finds nothing when there is nothing to find | Nearly always. About 5 to 7 in 100 false alarms |
| Two methods agree about this person ([22 methods often didn't](https://doi.org/10.1002/sim.10059)) | For about 8 in 10 people. The card says when they don't |
| Fair across groups of people | Partly: counts missed cases by group. Frailty is not tested |
| The medicine shows no effect on something it can't affect, such as a broken wrist | Yes |

## Still missing

- Any trial of a **benefit** explanation with clinicians. We found none.
- A tested way to ask people what they mind, in under two minutes.
- Open lists of drug interactions with clear terms of use. Not settled.
- Computer science conferences were barely searched, because arXiv refused us.

# The library: what to build on, layer by layer

Found and judged by AI on 31 December 2026, then reviewed again by a second AI the same day. **This is stage 2 of [job A](../../handoffs/A-methods.md), now finished: most works were read as summaries only, and no code was run.** No clinician has checked it.

| File | Holds |
| --- | --- |
| [`works.csv`](works.csv) | 154 works across the three layers and the screens, each with its result, how it could be wrong, its licence and a verdict |
| [`REVIEW.md`](REVIEW.md) | The skeptical review: what changed in the picks and rules, and why |
| [`STAGE3.md`](STAGE3.md) | The plan for reading ten works in full and running code. **Waiting for Abraham's go-ahead** |
| [`other_fields.csv`](other_fields.csv) | 22 ideas from aviation, weather, law, nuclear safety and other fields, each with "could medicine use it?" |
| [`datasets.csv`](datasets.csv) | 40 datasets for the scarce problems, with access, licence and known faults |

**How far to trust `works.csv`.** All rows marked "use" or "avoid" were compared with the paper's own summary, except one that would not open. The new `checked` column says what was found. "Numbers match" covers the numbers in the result, not every remark in the row. The "try" and "watch" rows were not all rechecked.

**One term used throughout.** A "score" of 0.5 to 1 says how well a tool ranks people from low to high risk: 0.5 is guessing and 1 is perfect. It doesn't say whether the percentages are true.

## The picks

| Layer | Start with | Why | Its limit | Review |
| --- | --- | --- | --- | --- |
| **1. Base: risk** | A simple score, as the one to beat | In a [Saudi trial](https://doi.org/10.1001/jama.2024.25982) of 60,055 patients, a three-sign alert cut deaths by about 15% | A good AI can beat it: 0.90 against 0.83 in [one race](https://doi.org/10.1001/jamanetworkopen.2024.38986), though two of the authors earn from the winner | Keep, with a limit |
| **1. Base: which treatment** | Baseline risk times the average trial effect: how likely is this person to do badly, and how much does the drug change that on average? | A [2026 trial](https://doi.org/10.1001/jama.2026.1327) in Brazil, Canada and the UK used this for dropout and side effects. 17% stopped their antidepressant, against 27% | Nobody was blinded, and the gain could be chance if everyone who went missing had stopped. It can miss people who truly respond differently | Keep. Somewhat stronger |
| **1. Base: how much** | Drug-level models. Run [posologyr](https://github.com/levenc/posologyr) (France); the trial evidence is from [tdmore](https://doi.org/10.1002/cpt.70090) (Belgium) | Of 293 kidney transplant patients, 52% reached the target against 36% | A drug level isn't health, and the same method [failed](https://doi.org/10.1007/s00134-022-06921-9) for antibiotics in intensive care. AGPL licence: a product built on it must share its code | Keep, with a limit |
| **1. Base: which test** | Fixed lists of tests for each reason for testing | In a [Belgian trial](https://doi.org/10.1186/s13012-020-01059-y) of 280 family doctors, suitable tests rose by 21 points, with no rise in missed diagnoses | Judged against guidelines, not patient health | New |
| **1. Base: images** | [nnU-Net](https://github.com/MIC-DKFZ/nnUNet) (Germany) | Held up against newer methods | Its own makers ran the comparison. It says nothing about a new hospital's scans | Keep, with a limit |
| **2. Explanation** | A model readable from the start, which clinicians can correct | In [Germany](https://doi.org/10.3389/fmed.2022.960296), a team of three deleted 18 of 85 curves and lost little accuracy | The model was weak to begin with (0.68), and only two of the three were clinicians | Keep, with a limit |
| **2. Explanation: the editing tool** | ~~GAM Changer~~ | Its published test was on [seven data scientists](https://arxiv.org/abs/2206.15465), and the German team doesn't mention using it | Free to try in stage 3, but not evidence | Drop as a pick |
| **3. Language** | Fixed-rule sentences. A language model has to earn its place | We found no trial where a language model beat a good template. In [one small trial](https://doi.org/10.64898/2026.10.20.26365977), families understood no better | Few have looked, so this is caution and not proof | Keep, with a limit |
| **Screens** | [CDS Hooks](https://github.com/cds-hooks/docs), an open standard that lets an outside tool appear inside a record system | Open, and tested in a trial | It is plumbing, not proof of benefit: use rose only from 2.6% to 6.0% of visits | Keep, with a limit |
| **All together: design** | [AICare](https://doi.org/10.1145/3772318.3791458) (Peking) | All three layers on one screen | 16 clinicians, no clear gain in accuracy, and no licence, so copy ideas and not code | Keep, for ideas only |
| **All together: hospital engine** | [AMPEL](https://arxiv.org/abs/2611.30990) (Leipzig) | Open, MIT licence, live in one hospital | It has no prediction model. Its one live rule is a kidney alert, the kind that [failed in a US trial](https://doi.org/10.1136/bmj.m4786) | Keep, for study only |

[Smart Triage](https://doi.org/10.1371/journal.pdig.0000466) (Kenya, Uganda) moved from proof to lesson. Antibiotics came 98 minutes sooner in Kenya, but only one hospital in each country had the tool. It still teaches a lot about rolling one out.

**Nobody we found has all of it:** open, three layers, a checker, many screens and proven benefit. That is the gap.

## Six rules this gives us

Each now says how sure we are.

1. **Race every model against a simple score.** *Sure.* A free bedside score beat one company's AI, and another AI beat that score. So test both, every time.
2. **Test with wrong advice on purpose.** *Sure for written cases, unknown at the bedside.* In a [US trial](https://doi.org/10.1001/jama.2023.22295) of 457 clinicians, biased AI cut accuracy by 11 points. In [Pakistan](https://doi.org/10.1056/aioa2501001), doctors scored 73% with some wrong advice and 85% without. Experienced doctors resisted better in two other studies.
3. **Plain words can persuade without being right.** *Likely.* This rests on one study of 63 doctors in Seoul, which measured agreement and not correctness. So check wording against wrong advice too.
4. **Interrupt rarely, offer a next step, and measure harm.** *Unsure what separates good from bad.* Alerts came with fewer deaths in Saudi Arabia and Taiwan. A US kidney alert also offered a next step, yet helped nobody overall, and more people died at two hospitals.
5. **Ask who can act sooner because of this.** *Likely.* Sorting chest X-rays in the UK didn't shorten the 53-day wait for a CT scan. A stroke alert that messaged the team started treatment 11 minutes sooner, with no clear difference in recovery.
6. **Check at every new hospital, and adjust if the check says so.** *Sure about checking, less so about adjusting.* Intensive care models lost up to 0.20. Heart-risk scores overstated risk in Colombia by up to 72%. But one [sepsis points score](https://doi.org/10.1016/j.eclinm.2026.104346) ranked people about as well at two new hospitals unchanged, and only its percentages needed fixing.

## Ideas from other fields worth trying

Asked not only "does medicine use this?" but "could it?"

| Idea | Field | What it would look like | Smallest test | The catch |
| --- | --- | --- | --- | --- |
| **"How did I do on patients like this?"** | Weather forecasting | The card shows the closest past cases and what really happened | 20 doctors, 12 cases, the tool wrong in half | Rare diseases have few similar cases |
| **"Why not the other option?"** | Robot planning | Tap the option you prefer, and see the two plans side by side | Ten Gaucher cases, two specialists list their "why nots" | Needs treatment rules people agree on |
| **Confidence that updates after acting** | Aviation | After treatment starts, the tool says whether the response is on track | Replay old cases visit by visit | Pilots see results in seconds. Clinics wait months |

The Gaucher tool is a natural place to try the second one, because it already shows options side by side.

**One to skip:** the grid that spies use to weigh competing explanations. When tested, it didn't improve accuracy.

## What we don't know

- Most works were read as summaries. [Stage 3](STAGE3.md) reads ten in full and runs their code.
- **Which test next?** There are now two good trials of fixed advice, one that worked and one that didn't, and one pilot with machine learning. Nobody has shown in clinic a tool that picks the *next* test as results come in.
- **Africa, explanations:** we still found no study that tested whether health workers there can spot a wrong AI explanation. One page and one thesis would not open.
- **India and Australia:** the trials we added found no clear benefit. Prediction models exist, but few were tested at a second hospital.
- **Latin America:** two good works added, from Colombia and Brazil. Coverage is still thin.
- **Company products:** four added. None has a trial showing patients do better.
- The ideas from other fields, above, were not part of this review.

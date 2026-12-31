# The library: what to build on, layer by layer

Found and judged by AI on 31 December 2026. **This is stage 2 of [job A](../../handoffs/A-methods.md): most works were read as summaries only, and no code was run.** No clinician has checked it.

| File | Holds |
| --- | --- |
| [`works.csv`](works.csv) | 141 entries across the three layers and the screens, each with its result, how it could be wrong, its licence and a verdict |
| [`other_fields.csv`](other_fields.csv) | 22 ideas from aviation, weather, law, nuclear safety and other fields, each with "could medicine use it?" |
| [`datasets.csv`](datasets.csv) | 40 datasets for the scarce problems, with access, licence and known faults |

Every paper with a DOI was checked against its registered title. For 19 of the claims that matter most, the numbers were also compared with the paper's own summary, and all matched.

## The picks

| Layer | Start with | Why | Its limit |
| --- | --- | --- | --- |
| **1. Base: risk** | A simple score. Study [Smart Triage](https://doi.org/10.1371/journal.pdig.0000466) (Kenya, Uganda) for how to roll one out | Antibiotics came 98 minutes sooner in Kenya | No lasting gain in Uganda. Not randomized |
| **1. Base: which treatment** | Baseline risk times the average trial effect | Claims built this way were credible in 20 of 23 reports, against 10 of 31 for models that predict benefit directly ([review](https://doi.org/10.1001/jamanetworkopen.2025.22390)) | It can miss people who truly respond differently |
| **1. Base: how much** | Drug-level models, such as [tdmore](https://github.com/tdmore-dev/tdmore) (Belgium) or [posologyr](https://github.com/levenc/posologyr) (France) | In a trial of 293 kidney transplant patients, 52% reached the target against 36% | Hitting a drug level isn't the same as better health. AGPL licence: a product built on it must share its code |
| **1. Base: images** | [nnU-Net](https://github.com/MIC-DKFZ/nnUNet) (Germany) | Held up against newer methods | Its own makers ran the comparison |
| **2. Explanation** | A model readable from the start, edited by clinicians with [GAM Changer](https://arxiv.org/abs/2206.15465) | In Germany, clinicians deleted 18 of 85 curves and accuracy held ([study](https://doi.org/10.3389/fmed.2022.960296)) | Three people did the checking |
| **3. Language** | Fixed-rule sentences. A language model has to earn its place | We found no clinical trial where a language model beat a good template | Few have looked |
| **Screens** | [CDS Hooks](https://github.com/cds-hooks/docs) inside the record system | Open, and tested in a trial | Use rose only from 2.6% to 6.0% of visits |
| **All together** | [AICare](https://doi.org/10.1145/3772318.3791458) (Peking) for design, [AMPEL](https://arxiv.org/abs/2611.30990) (Leipzig) for the hospital engine | The closest anyone has come | AICare was tried on 16 clinicians. AMPEL has no language layer |

**Nobody we found has all of it:** open, three layers, a checker, many screens and proven benefit. That is the gap.

## Six rules this gives us

1. **Start simple, and make complexity prove itself.** A free bedside score beat one company's AI. But another AI beat that same score, and an AI that reads heart tracings cut deaths in Taiwan. So test both, every time.
2. **Test with wrong advice on purpose.** In a [US trial](https://doi.org/10.1001/jama.2023.22295) of 457 clinicians, biased AI cut accuracy by 11 points, and explanations won back too little to be sure of. In [Pakistan](https://doi.org/10.1056/aioa2501001), doctors scored 73% with some wrong advice and 85% without.
3. **Persuasive isn't the same as correct.** Plain words make doctors follow advice more. That is good only when the advice is right.
4. **Interrupt only when it is urgent and the next step is clear.** A pop-up got doctors to act in 42% of visits, a quiet icon in 4%. But kidney pop-ups helped nobody overall, and at two smaller hospitals more people died.
5. **A finding must speed up the next step.** AI sorted 93,326 chest X-rays by urgency in the UK. The wait for a CT scan stayed at 53 days.
6. **Check and adjust at every new hospital.** Intensive care models lost up to 0.20 on a scale where 0.5 is guessing and 1 is perfect.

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

- Most works were read as summaries. Job A, stage 3, reads the best in full and runs their code.
- "Which test next?" is thin: one benchmark and no clinician trial.
- Little was found from Latin America, Australia or India on prediction, and no African study of explanations.
- Company products were barely covered.
- An independent review of these picks was planned and did not finish. **Job A should start there.**

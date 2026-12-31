# The skeptical review of the picks

Done by AI on 31 December 2026, reading as part doctor and part statistician. No clinician has checked it. Papers came mostly from PubMed (the US library of medical papers), arXiv and medRxiv (sites for papers before formal review).

**Lookups used: 93 of 100.** 14 of those were refused before they were sent.

## The most important finding

**Our choice for "which treatment?" now has a trial behind it, though a shaky one.** PETRUSHKA ([trial](https://doi.org/10.1001/jama.2026.1327), [method](https://doi.org/10.1177/07067437251322399)) helps a patient and doctor choose an antidepressant. For dropout and side effects it does what we had picked: it works out the person's own risk, then applies the average effect seen in trials.

| | With the tool | Usual care |
| --- | ---: | ---: |
| Stopped the drug by 8 weeks | 17% | 27% |
| Stopped because of side effects | 9% | 16% |
| Depression score at 24 weeks (0 to 27, lower is better) | 7.1 | 9.2 |

**Why not to celebrate yet:**

- Everyone knew who had the tool, and stopping a drug is partly a matter of mood and trust.
- **More people went missing from the tool group.** The 8-week result leaves out 30 of 271 people with the tool and 17 of 269 without. If all of them had stopped, it would be about 26% against 32%, a gap that could be chance (p about 0.14). This is our own rough sum from the summary, and the harshest reasonable case. It includes 20 people later ruled out of the trial.
- Only 258 of 540 people had a 24-week depression score.
- So it is marked "try" until the full paper is read.
- The tool also asks which side effects the patient minds most. That talk may have done the work, not the maths.
- For the effect on depression itself it used a more personal model, so the trial doesn't test our simple method alone.

## The picks

| Pick | Verdict | Reason |
| --- | --- | --- |
| Simple score for risk | Keep, with a limit | It is the right one to beat, but a good AI did beat it, so it isn't always the answer. |
| Smart Triage as the example | Moved to "lessons" | One hospital with the tool and one without per country can't separate the tool from the hospital. |
| Baseline risk times average effect | Keep | It now has some trial support, and direct "who benefits" models still fail often. |
| Drug-level models | Keep, with a limit | They hit the target more often, but even then only 38% of blood levels were on target, and no trial here showed better health. |
| nnU-Net for images | Keep, with a limit | It is a fair starting point, judged by its own makers. |
| Readable model, corrected by clinicians | Keep, with a limit | The idea works, but on one weak model checked by three people. |
| GAM Changer | Drop as a pick | It was joined to a German study that doesn't mention it, so its own evidence is seven data scientists. |
| Fixed-rule sentences | Keep, with a limit | Nobody has shown a language model does better, but few have tried. |
| CDS Hooks | Keep, with a limit | It gets a tool onto the screen, and most prompts were still ignored. |
| AICare | Keep, for ideas only | Work felt easier, but accuracy didn't clearly improve, and there is no licence. |
| AMPEL | Keep, for study only | It is an engine with one kidney rule, not a working three-layer tool. |
| Fixed test lists | New | A trial of 280 doctors showed better test choices with no rise in missed diagnoses. |

## What was wrong in the files

| Row | What it said | What the paper says |
| --- | --- | --- |
| Hip bone death (osteonecrosis) review | Staging score fell from 0.975 to 0.895 at new hospitals | The gap could be chance |
| Kidney pop-up trial | It failed for lack of a clear next step | It came with a ready-made set of orders |
| Readable model, Germany | Accuracy held | One measure rose slightly and one fell slightly |
| Epic sepsis model | No better than a coin toss | That was version 1. [Version 2](https://doi.org/10.1001/jamanetworkopen.2026.0181) scored 0.80 to 0.90 on the same kind of test, though only 13 to 26 of 100 alerts were right |
| Blood pressure AI | No advantage over a plain alarm | Two trials agree. A third, in caesareans, favoured the AI over ordinary monitoring |
| Survival models | 19 compared | 21 compared |
| Chest X-ray trial | AI sorted 93,326 X-rays | AI sorted about half of them |
| Treatment-rule stress test | Conference paper | Workshop poster |
| Honest percentages | Adjust on 500 local patients | 500 worked where the event was common. Rare events need more people |
| README: which test? | No clinician trial | At least three exist |
| README: Taiwan heart-tracing trial | Shows complex AI can beat a simple score | It was compared with no alert |

**Repeats.** Four works were listed two or three times, and two of them had different verdicts. They are merged, so 141 rows became 136. With 18 new works the total is 154.

**A caution worth copying.** For the best points score (ESRP), we worked out that of every 100 people it flags, about 87 to 93 don't have sepsis. A good ranking score can hide that.

## The six rules

| Rule | Change |
| --- | --- |
| 1. Start simple | Kept. The Taiwan example was removed because it doesn't fit |
| 2. Test with wrong advice | Kept. Now says the proof is from written cases |
| 3. Persuasive isn't correct | Softened. It rests on one study |
| 4. Interrupt only when urgent and clear | Softened most. The evidence conflicts |
| 5. A finding must speed up the next step | Softened from "must". One trial for, one partly against |
| 6. Adjust at every hospital | Split. Always check, adjust only if needed |

## What we chose without asking

- Treated all rows as unchecked, because the files didn't say which 19 had been checked.
- Marked fair trials that found no benefit as "avoid". That means don't copy the design. The trials themselves are good.
- Kept to the rule on famous groups. 56 of the 60 "use" rows are from outside Cambridge, Oxford, Stanford, MIT and Harvard.

## Not checked

- The review of what explained-AI studies measure (Research Square, 49 studies). It would not open.
- The code pages, licences and last-update dates, which are as the first search left them.
- Remarks about authors' money ties, unless the summary gave them.
- Two leads on Africa: a [2026 paper on low-tech clinics](https://dl.acm.org/doi/full/10.1145/3786579.3804944) and a [Sydney thesis on West Africa](https://opus.lib.uts.edu.au/bitstream/10453/197874/1/thesis.pdf).
- The full text of PETRUSHKA. Our tool returned only the summary.

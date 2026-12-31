# The skeptical review of the picks

Done by AI on 31 December 2026, reading as part doctor and part statistician. No clinician has checked it. Paper summaries came mostly from PubMed (the US library of medical papers), arXiv and medRxiv (sites for papers before formal review).

**Two runs of this job happened by accident at the same time.** They worked apart, agreed on most points, and are joined here. Where they differed, the more careful reading won.

## The most important correction

**Our reason for the "which treatment?" pick was wrong, though the pick partly survives.**

We recommended "baseline risk times the average trial effect": how likely is this person to do badly, and how much does the drug change that on average? We backed it with a [review](https://doi.org/10.1001/jamanetworkopen.2025.22390) where 20 of 23 claims were credible. We went back to the full paper. It didn't test that sum.

- In 13 of the 23 reports the drug's relative effect stayed steady as risk rose. The sum works there.
- In the other 10 the effect changed with risk. **The sum would mislead there.**
- The authors say the simple assumption is "not always confirmed".

| Evidence for the sum | Evidence against, or limits |
| --- | --- |
| [648 simulated trials](https://doi.org/10.1186/s12874-023-01889-6) (Rotterdam): best when the effect is truly steady | The same study: worse when it isn't. One extra term, "does the effect change with risk?", is safer |
| [Exeter](https://doi.org/10.2337/dc25-2973): for one diabetes and heart drug, the effect was steady | [27,692 pooled analyses](https://doi.org/10.1186/s12874-024-02388-y): it changed with risk in 12% to 18% |
| [PETRUSHKA](https://doi.org/10.1001/jama.2026.1327) used it for dropout and side effects: 17% stopped their antidepressant, against 27% | [ABC-AF](https://doi.org/10.1161/CIRCULATIONAHA.125.076725) (Sweden): treatment tailored by risk score stopped early, with no benefit |

**Don't celebrate PETRUSHKA yet.** Everyone knew who had the tool. More people went missing from the tool group: if all of them had stopped, it would be about 26% against 32%, which could be chance (our rough sum). Asking what side effects people mind most may have done the work, not the maths.

## The picks

| Pick | Verdict | Reason |
| --- | --- | --- |
| Simple score for risk | Keep, with a limit | It is the one to beat, but good AI has beaten it, and a score helps patients only when an action follows. |
| Smart Triage as the lead example | Drop to a lesson | One hospital with the tool and one without per country can't separate the tool from the hospital. |
| Baseline risk times average effect | Keep, with a big limit | It is a fair first estimate, but it needs a check for effects that change with risk, and the old evidence didn't fit. |
| Drug-level models | Keep, with a limit | They hit the target more often, but no trial here showed better health. |
| nnU-Net for images | Keep, with a limit | It is a fair starting point, judged by its own makers. |
| Readable model, corrected by clinicians | Keep, with a limit | The idea works, but on one weak model checked by three people. |
| GAM Changer | Drop | It was joined to a German study that doesn't mention it, so its own evidence is seven data scientists. |
| Fixed-rule sentences | Keep, with a limit | Two small trials found no clear gain from a language model over fixed text, but neither was for clinicians. |
| CDS Hooks | Keep, with a limit | It gets a tool onto the screen, and most prompts were still ignored. |
| AICare | Keep, for ideas only | Work felt easier, but the accuracy figures come from 8 people and could easily be chance. |
| AMPEL | Keep, for study only | It is an engine with one kidney rule, not a working three-layer tool. |
| Fixed test lists and stop rules | New | They cut tests without clear harm in real trials. |
| Doctor first, then the tool | New, to try | It beat showing AI advice in ten old datasets, but did worse when the AI was wrong. |

## What was wrong in the files

| Row | What it said | What the paper says |
| --- | --- | --- |
| Readable model, Germany | Accuracy held, and was checked in Boston | It was retrained in Boston, so the edited model never travelled |
| ESRP sepsis score | Strongest hand-added score | Plain regression did better at both outside hospitals. Of 100 people it flags, about 87 to 93 don't have sepsis (our sum) |
| Hip bone death (osteonecrosis) review | Score fell from 0.975 to 0.895 at new hospitals | The gap could be chance |
| Kidney pop-up trial | It failed for lack of a clear next step | It came with a ready-made set of orders, and still failed |
| Chest X-ray trial | AI sorted 93,326 X-rays | AI sorted about half of them |
| Intensive care models | Lost up to 0.20 | That was the worst case. The average is about 0.04 |
| Epic sepsis model | No better than a coin toss | That was version 1. [Version 2](https://doi.org/10.1001/jamanetworkopen.2026.0181) scored 0.80 to 0.90, though only 13 to 26 of 100 alerts were right |
| Survival models | 19 compared | 21 compared |
| Honest percentages | Adjust on 500 local patients | That fits common events only. Count people who had the outcome: 100 or more |
| AICare | Tried on 16 clinicians | True, but the accuracy figures come from 8 of them |
| README: which test? | No clinician trial | Several exist. One (ePOCT+) was already in our table, filed elsewhere |
| README: Taiwan heart-tracing trial | Shows complex AI can beat a simple score | It was compared with no alert |

**Repeats.** Four papers were listed two or three times, some with different verdicts. They are merged: 141 rows became 136.

**How the numbers were checked.** Every row marked "use" or "avoid" in the first list was compared with the paper's own summary. In four of them, some numbers appear only inside the full paper and were read once. A script then compared the numbers in all 344 rows with the summaries it could find: 209 match, 80 have numbers that appear only inside the paper, 51 were not checked twice, and 4 were checked in the full paper. The `numbers_checked` column shows which is which.

**Retractions.** 97 of 110 papers in the first list were looked up. None has been withdrawn.

## The six rules

| Rule | Too strong? | Change |
| --- | --- | --- |
| 1. Start simple | No | Adds "tie it to an action". The Taiwan example was removed because it doesn't fit |
| 2. Test with wrong advice | Slightly | Rests on written cases. Now also tests right advice that doctors reject, and time pressure |
| 3. Persuasive isn't correct | Slightly | "Plain words make doctors follow advice" is one study of 63 |
| 4. Interrupt only when urgent | **Yes** | Non-urgent prompts have worked, and prompts with a clear next step have failed |
| 5. A finding must speed up the next step | Yes | Speed alone isn't enough. The step itself must work |
| 6. Adjust at every hospital | **Yes** | Always check, adjust only if needed, and keep checking. Our number was the worst case |

## Contradictions worth knowing

- **Alerts for sepsis.** Pooling [all studies](https://doi.org/10.1001/jamanetworkopen.2024.22823), deaths fall. Pooling [randomized trials only](https://doi.org/10.1007/s11606-025-09569-5), it is unproven. That second review came before the Saudi trial.
- **Explanations.** They raised accuracy when the AI was right, and lowered it when the AI was wrong, in [257 Chinese medical students](https://arxiv.org/abs/2512.08424).
- **On paper against in practice.** In Rwanda, language models beat doctors in a [written test](https://doi.org/10.1038/s44360-025-00038-1). In [real visits](https://doi.org/10.64898/2026.02.16.26346409), none beat the health workers.
- **Who runs the test matters.** OpenEvidence, a medical chatbot, [lost](https://doi.org/10.1038/s41591-026-04431-5) when outsiders tested it, and [won](https://arxiv.org/abs/2606.28960) when its maker helped. *One rival was made by Anthropic, whose AI wrote this. A person should check it.*

## What we chose without asking

- Abraham lifted the 100-lookup limit during this run and asked for a much wider search, so it went well past 100. The other run stayed at 93.
- Fair trials that found no benefit are marked "avoid". That means don't copy the design. The trials themselves are good.
- The big list is kept for looking things up, although the rule is "few and good". The picks and the ten works in [`STAGE3.md`](STAGE3.md) are the "few and good".

## Not checked

- Many code licences, because GitHub limited our visits. No licence is claimed where we didn't see one.
- Author money ties, unless the paper's summary or text gave them.
- Current jobs in [`people.csv`](people.csv): about half are marked "partly" checked, because pages may be old.
- The PETRUSHKA full paper. Only the summary and part of its method paper were read.
- Places marked "lightly" or "not searched" in [`coverage.csv`](coverage.csv). "Every university" was not reached.

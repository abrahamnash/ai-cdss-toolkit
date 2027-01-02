# What to build with, and why

One short page for each layer and each kind of decision. **AI wrote these on 1 January 2027, mostly from summaries. No clinician has checked them.** The full evidence, weaknesses and licences are in [`systems.csv`](../systems.csv), [`code.csv`](../code.csv) and [`papers.csv`](../papers.csv).

| Layer | | Kind of decision | |
| --- | --- | --- | --- |
| 1. Machine learning base | [Open](layer-1-base.md) | Which treatment? | [Open](../../examples/teaching-kit/which-treatment/build_with.md), and [the kit](../../examples/teaching-kit/which-treatment/README.md) |
| 2. Interpretability and XAI | [Open](layer-2-xai.md) | What is wrong? | [Open](what-is-wrong.md) |
| 3. Language | [Open](layer-3-language.md) | How much, when, how long? | [Open](how-much-when.md) |
| 4. Screen and connection | [Open](screen.md) | Is another test worth it? | [Open](another-test.md) |
| | | Where, and how fast? | [Open](where-how-fast.md) |

**Scores used here.** A ranking score of 0.5 is a coin toss and 1 is perfect. **Licences:** Apache, MIT, BSD and CC0 let you use the code freely. CC BY asks you to name the maker. GPL, MPL and EPL ask you to share some or all of your own code if you share what you built.

## What the new search changed

1. **"Tie it to an action" isn't enough.** The action must be known to work. [EPOCH](https://doi.org/10.1001/jama.2018.0948), a children's warning score with set responses, covered 144,539 discharges and did not cut deaths.
2. **There are exceptions the other way.** [HeRO](https://doi.org/10.1016/j.jpeds.2011.06.044), a newborn heart score that ordered nothing, saw fewer deaths: 8.1% against 10.2%. Its main measure missed.
3. **Who runs the trial matters.** In [100 older trials](https://doi.org/10.1001/jama.293.10.1223), 74% of tools changed what doctors did when their makers ran the trial, and 28% when others did. Only 7 of the 52 that looked at patients' health found a gain.
4. **Who gets the alert matters.** The same Epic score [calling the emergency team directly](https://doi.org/10.1056/AIoa2500973) came with fewer deaths (before and after, not randomized). [As a silent icon](https://doi.org/10.1055/a-2648-4817) in one small unit, nothing clearly changed.
5. **Keep checking, but confirm before acting.** At a Toronto children's hospital, [every warning that a model had got worse was judged false](https://doi.org/10.1093/jamiaopen/ooag226).
6. **The clearest change in care we found:** [INSPIRE 4](https://doi.org/10.1001/jamasurg.2025.1108), 92 hospitals, randomized. The prompt gave one number about this patient and a narrower antibiotic, alongside teaching and feedback. Strong antibiotics fell by 35%. Stays were no longer. It wasn't shown to improve health.

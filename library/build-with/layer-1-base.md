# Layer 1: the machine learning base

**Build with a readable model first. Make the black box beat it on people neither has seen.**

| Ingredient | Start with | Licence | Why | Its limit |
| --- | --- | --- | --- | --- |
| Risk now | [rms](https://github.com/harrelfe/rms), R, or our `RiskNow` | GPL-2 or later | The yardstick for readable models, and it tests itself honestly | No patient test named in its readme |
| How sure are we? | [venn-abers](https://github.com/ip200/venn-abers) | MIT | Gives a low and a high chance. A wide gap means few people like this | Hides the gap unless you ask |
| Risk later | Our `RiskLater`, checked with [SurvivalEVAL](https://github.com/shi-ang/SurvivalEVAL) | GPL-3.0 | Tests whether the percentages come true | It measures. It doesn't predict |
| Getting worse | [JMbayes2](https://github.com/drizopoulos/JMbayes2), R | GPL-3 or later | Updates the risk with each new reading | Assumes the shape of the trend |
| Has it changed? | [The Bergen method](https://doi.org/10.1093/clinchem/hvaf092) | No code found | Personal ranges cut false albumin flags from 4.7% to 0.3% in healthy people | We would have to write it |
| | [Open lab swing table](https://github.com/caraulani/biological-variation), 123 tests | CC BY | Replaces our guess that every test swings by 5% | New, by one maker |
| How much | [mapbayr](https://github.com/FelicienLL/mapbayr), R | GPL-3 | Works out how one person clears a drug | Small tests in people |
| See and measure | [nnU-Net](https://github.com/MIC-DKFZ/nnUNet). For brain scans, [SynthSeg](https://github.com/BBillot/SynthSeg) | Apache-2.0 | SynthSeg also scores its own outlines | Research use |
| Weigh it together | [smaa](https://github.com/gertvv/rsmaa), R | GPL-3 | Shows which wishes favour each option | Ask the person, or it is guesswork |
| Is it worth using? | [dcurves](https://github.com/MSKCC-Epi-Bio/dcurves) | Apache-2.0 | Compares acting on the model with treating everyone or no one | Says nothing about patients' health |

**GPL** means that if you share a product built on it, you must share that code too. **Apache, MIT and BSD** don't ask that.

## Be careful with

- **HyperImpute** (Cambridge), which fills in missing facts: the same patient can get different values depending on which other patients are processed with them. Fill gaps with a simple fixed rule instead.
- **AutoPrognosis** (Cambridge), above 10,000 people: its search can nearly lose rare outcomes. Programmers can switch that off with `sample_for_search=False`.
- Separately, a [knee injury model](https://github.com/simocasta/camkit-ai-analysis) built with AutoPrognosis did no better than a plain 12-question count on later patients (0.74 against 0.78). Only 18 of them had the injury.
- The first two come from reading the code, in [`01-code-read.md`](../inbox/01-code-read.md). Nothing was run.

## When complex wins

[SurvivEHR](https://github.com/cwlgadd/SurvivEHR), trained on 23 million UK records, sorted people by five-year blood pressure risk better than ordinary regression (0.82 against 0.77). The regression saw only each person's latest values, so the contest was uneven.

**Still missing:** none of these has been run on our invented patients. That is stage 2.

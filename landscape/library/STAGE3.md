# Stage 3 plan: read ten, run seven

**Not started. Waiting for Abraham's go-ahead.**

The aim is one tested building block for each of the four actions, plus the explanation, the wording and the screen. Only public or made-up data. No sign-ups and no hospital records that need an agreement.

## The order

The first four cover the hardest action and the biggest doubts. **Report to Abraham after number 4,** before doing the rest.

| # | Work | Do | Question | Stop rule |
| ---: | --- | --- | --- | --- |
| 1 | [PETRUSHKA](https://doi.org/10.1001/jama.2026.1327), which antidepressant (UK, Brazil, Canada) | Read the trial and [method](https://doi.org/10.1177/07067437251322399). Rebuild the sum on made-up patients, as the code isn't public | Did the maths help, or the talk about side effects? | It stays at "try", and isn't used as proof, if the gain could be chance once every eligible person who went missing is counted as having stopped. Our rough sum says it may fail. If the full paper isn't free to read, stop and tell Abraham |
| 2 | [predieval](https://github.com/esm-ispm-unibe-ch/predieval) (Bern), an exam for "who benefits" models | Read and run, first on made-up patients, then on the public International Stroke Trial data | Can it tell a real difference between people from no difference? | Drop if it passes a model when we planted no difference, more than 1 time in 10 |
| 3 | [Honest percentages study](https://arxiv.org/abs/2610.39065) (Egypt) | Read, and run its [code](https://doi.org/10.5281/zenodo.23737378) if the licence allows | How many local *events*, not patients, does a fair adjustment need? | Read only if there is no licence. Drop the rule if our rerun can't match its main table |
| 4 | [Kidney alert trial](https://doi.org/10.1136/bmj.m4786) (US), beside the [Saudi sepsis trial](https://doi.org/10.1001/jama.2024.25982) | Read both in full | Why did one alert save lives and the other not? | If neither paper explains it, no recipe gets a pop-up until we test one |
| 5 | [posologyr](https://github.com/levenc/posologyr) (France), how much | Read and run on made-up patients whose true answer we know | Does it find the right dose when the drug model doesn't quite fit? | Drop if fewer than 8 in 10 doses land within 20% of the best dose |
| 6 | [ELMO](https://doi.org/10.1186/s13012-020-01059-y) (Belgium), which test | Read in full | What made fixed lists work here, when advice on scans failed in Germany? | Stop at reading. Its lists may not be free to copy |
| 7 | [AFABench](https://github.com/Linusaronsson/AFA-Benchmark) (Sweden), which test next | Read and run on its made-up data | Does choosing step by step beat a fixed list of the same length? | If it doesn't win clearly, use fixed lists and drop the clever methods |
| 8 | [ESRP sepsis score](https://github.com/fengx13/ESRP-sepsis) (Minnesota, Singapore), where and how fast | Read and run on made-up patients | Can we rebuild the points table, and how many false alarms does it bring? | Drop if our points differ from the paper's, or if it needs hospital records to run |
| 9 | [Readable model, corrected by clinicians](https://doi.org/10.3389/fmed.2022.960296) (Münster) | Read the supplement. Fit the same kind of model to made-up data with three planted errors | Can a person find and remove a planted error without harm? | Drop the editing screen if it won't run. Drop the idea if removing the errors costs more than 0.02 in score |
| 10 | [Quality Without Usefulness](https://github.com/fabian-lu/quality-usefulness-gap) (Göttingen), wording | Read, and rerun its analysis from the released answers | Do smooth sentences hide a bad prediction? | Stop if the analysis needs a paid language model. Drop if its results don't come out the same |

**Run:** 2, 3, 5, 7, 8, 9 and 10. **Read, and rebuild by hand:** 1. **Read only:** 4 and 6. Nine of the ten are led from outside Cambridge, Oxford, Stanford, MIT and Harvard.

## Rules for all of them

- **Two tries.** If code won't run after two honest attempts, write "not run" and move on.
- **Pass marks are set now,** before anyone sees a result. The numbers above are our judgement, not taken from papers. Change them before starting, never after.
- **Main result can't be repeated?** The work is dropped, as job A says.
- **Public trial data stays out of this repo.** Download, use, delete, and link to the source.
- **Say what was done:** full paper read, code run, or not run.

## What it should produce

One page per work, and a table of which of the four actions has a method that held up outside its own hospital. *If fewer than two do, stop and rethink,* as job A says.

**On reserve,** if something above drops out: [multinma](https://github.com/dmphillippo/multinma) (comparing many treatments), [SmartAlert](https://doi.org/10.1056/aics2501086) (skipping needless blood tests), and [CDS Hooks](https://github.com/cds-hooks/docs) (the doorway into record systems).

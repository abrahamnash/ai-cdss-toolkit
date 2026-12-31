# Stage 3 plan: read ten, run six

**Not started. Waiting for Abraham's go-ahead.**

The aim is one tested building block for each of the four actions, plus the explanation and the wording. Only public or made-up data. No sign-ups, and no hospital records that need an agreement.

## The order

The first four cover the hardest action and the biggest doubts. **Report to Abraham after number 4,** before doing the rest.

| # | Work | Do | Question | Stop rule |
| ---: | --- | --- | --- | --- |
| 1 | [PETRUSHKA](https://doi.org/10.1001/jama.2026.1327), which antidepressant (UK, Brazil, Canada) | Read the trial and [method](https://doi.org/10.1177/07067437251322399). Rebuild the sum by hand on made-up patients, as the code isn't public | Did the maths help, or the talk about side effects? | Stays at "try" if the gain could be chance once everyone who went missing is counted as having stopped. If the full paper isn't free to read, stop and tell Abraham |
| 2 | [Risk times average effect](https://doi.org/10.1186/s12874-023-01889-6) (Rotterdam), which treatment | Read and run its [code](https://github.com/mi-erasmusmc/HteSimulationRCT) on its made-up trials | When does the simple sum mislead, and does one extra term fix it? | Drop the simple sum as our default if the extra term is as good when the effect is steady, within 10%, and better when it isn't |
| 3 | [COACH](https://doi.org/10.1056/NEJMoa2211680) (Toronto) beside the [kidney alert](https://doi.org/10.1136/bmj.m4786) (Yale), where and how fast | Read both in full. *Counts as two works* | Why did one help and the other not? | If neither paper explains it, no recipe gets a pop-up until we test one |
| 4 | [Best order of tests](https://doi.org/10.1002/sim.70254) (Germany, Switzerland), which test | Read. Build its sum as a small calculator on made-up patients | Can we say "this test would change the plan in X of 100 people like this"? | Drop if we can't match the paper's own heart example |
| | **Report to Abraham here** | | | |
| 5 | [AFABench](https://github.com/Linusaronsson/AFA-Benchmark) (Sweden), which test next | Read and run on its made-up data. MIT licence | Does choosing step by step beat one fixed list of the same length? | If it doesn't win clearly, use fixed lists and drop the clever methods |
| 6 | [posologyr](https://github.com/levenc/posologyr) (France), how much | Read and run on made-up patients whose true answer we know | Does it find the right dose when the drug model doesn't quite fit? | Drop if fewer than 8 in 10 doses land within 20% of the best dose |
| 7 | [ESRP sepsis score](https://github.com/fengx13/ESRP-sepsis) (Minnesota, Singapore), where and how fast | Read and run on made-up patients, beside plain regression | What does rounding to points cost, and how many false alarms come with it? | Drop points scores if they lose more than 0.02 to plain regression |
| 8 | [Dropping a factor honestly](https://doi.org/10.1093/biostatistics/kxy040) (Vanderbilt), explanation | Read. Run on made-up data with a readable model from [InterpretML](https://github.com/interpretml/interpret), MIT licence | When a doctor drops a fact, is the new answer true? Compare refitting with just hiding the fact | Drop the "remove a factor" button if refitting isn't clearly closer to the truth |
| 9 | [Quality Without Usefulness](https://arxiv.org/abs/2605.26770) (Göttingen), wording | Read, and rerun its [analysis](https://github.com/fabian-lu/quality-usefulness-gap) from the released answers, if they are there | Do smooth sentences hide a bad prediction? | Stop if it needs a paid language model. Drop if its results don't come out the same |

That is ten works, counting number 3 as two. **Run:** 2, 5, 6, 7, 8 and 9. **Rebuild by hand:** 1 and 4. **Read only:** 3. All but PETRUSHKA are led from outside Cambridge, Oxford, Stanford, MIT and Harvard.

## Rules for all of them

- **Licence first.** Look at the licence before running anything. No licence means read only, and draft an email to the author for Abraham to send.
- **Two tries.** If code won't run after two honest attempts, write "not run" and move on.
- **Pass marks are set now,** before anyone sees a result. The numbers above are our judgement, not taken from papers. Change them before starting, never after.
- **Main result can't be repeated?** The work is dropped, as job A says.
- **Public trial data stays out of this repo.** Download, use, delete, and link to the source.
- **Say what was done:** full paper read, code run, or not run.

## What it should produce

One page per work, and a table of which of the four actions has a method that held up outside its own hospital. *If fewer than two do, stop and rethink,* as job A says.

**On reserve,** if something above drops out: [ELMO](https://doi.org/10.1186/s13012-020-01059-y) (fixed test lists), [predieval](https://github.com/esm-ispm-unibe-ch/predieval) (an exam for "who benefits" models), [ipeval](https://github.com/survival-lumc/ipeval) (checks "what if we treat?" predictions), [doctor first, then the tool](https://arxiv.org/abs/2603.29866), and [honest percentages](https://arxiv.org/abs/2610.39065).

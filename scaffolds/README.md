# Scaffolds

Ready-made code for each kind of medical decision. Each one **learns from your table, tests itself against a simple rival, answers with reasons, and refuses when it should.**

[**See all 11 working**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/)

| Clinical task | It answers | Scaffold | Decisions in the Atlas | Tested on | |
| :--- | :--- | :--- | ---: | :--- | :--- |
| [**Risk and prognosis**](estimate/README.md) | How likely is it? | `estimate` | 166 | 2,982 women in Rotterdam, tested on 686 in Germany: 2 of 4 gates | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/estimate/example/) |
| [**Investigation**](test/README.md) | Would one more test change the plan? | `test` | 1,390 | 918 people from five older datasets: 4 of 4 gates | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/test/example/) |
| [**Diagnosis**](read/README.md) | What does this scan, trace or note show? | `read` | 675 | Made-up people only | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/read/example/) |
| [**Treatment, or place of care**](choose/README.md) | This or that? | `choose` | 5,805 | 915 people in a randomized trial: 1 of 3 gates | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/choose/example/) |
| [**Start, stop or wait**](time/README.md) | Start, wait, stop, or check again when? | `time` | 2,650 | Made-up people only | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/time/example/) |
| [**Dose**](dose/README.md) | How much, and when to adjust? | `dose` | 279 | 59 newborns: 0 of 3 gates | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/dose/example/) |
| [**Safety and eligibility**](check/README.md) | Is it safe, and do they qualify? | `check` | 631 | Made-up people only | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/check/example/) |
| [**Consent and goals of care**](agree/README.md) | What does this person want? | `agree` | 591 | Made-up people only | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/agree/example/) |
| [**Beds and waiting lists**](allocate/README.md) | Who goes next, and who gets the bed? | `allocate` | 324 | Made-up people only | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/allocate/example/) |
| [**Getting worse**](watch/README.md) | Is it time to call for help? | `watch` | 155 | 312 people over up to 14 years: 3 of 5 gates | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/watch/example/) |
| [**Follow-up**](chase/README.md) | Who follows this up, and has it been lost? | `chase` | 144 | Made-up people only | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/chase/example/) |

## From nothing to a tool

```bash
pip install -e .
python -m cdss find "blood thinner before surgery"   # search the Atlas
python -m cdss new cardio-176                        # make the tool, on the right scaffold
python -m cdss train cardio-176 --data yours.csv     # learn from your own records, and test
python -m cdss serve cardio-176                      # answer inside a hospital record (CDS Hooks)
```

You get a folder with the settings, a screen, an honest report, tests, a model card, a study plan with a paper outline, and a page for the hospital. To have an AI do the whole job, use [**the one prompt**](../prompts/BUILD.md).

## The settings

All of them are in `config.json`.

| Setting | What it does |
| :--- | :--- |
| `invented` | True while any number is made up. The tool stays "not ready" until you set it to false |
| `reviewed_by_clinician` | A named clinician. Without one, the tool stays "not ready" |
| `facts` | Each fact: `name`, `unit` (or `yes/no`), `possible` range, `other_units` to catch mix-ups, `fhir` code to read it from a hospital record, `usual` range for made-up people, `source` |
| `randomized` | True if a trial picked who got what |
| `split` | Shares to learn, tune and test on. The usual is `[0.6, 0.2, 0.2]` |
| The rest | Specific to the scaffold. Its README explains them |

## What happened on real people

We ran 5 of them on public patient data. **1 passed every gate, and the others were turned down by their own tests**, for good reasons:

| Clinical task | Who | What it found |
| :--- | :--- | :--- |
| Risk and prognosis | 2,982 women in Rotterdam, tested on 686 in Germany | Learned in Rotterdam, tested in Germany. It ranked women a little better than counting nodes alone, and its percentages were off by 5.7 points. **Not ready:** refit it locally first |
| Treatment, or place of care | 915 people in a randomized trial | **Found the winner the trial found:** fluorouracil with levamisole. With few people held back, the range still included no difference, so it **isn't proven here** |
| Investigation | 918 people from five older datasets | **Passed.** It asked for one test in three people, not two in everyone, and did slightly more good |
| Getting worse | 312 people over up to 14 years | Caught 82% of deaths and transplants early. Bilirubin alone caught 79%, so it **hasn't earned its place** |
| Dose | 59 newborns | Too few babies, and its range was too narrow. **Turned itself down** |

Run it yourself: `python -m scaffolds.real.run`. The other six have only met made-up people, because we found no open table that fits them from here.

## Why this many?

A kind of decision earns its own scaffold only if it needs different code. We let the decisions sort themselves to find out: [how](https://github.com/abrahamnash/clinical-decision-atlas/blob/main/docs/SCAFFOLDS.md). Need one that isn't here? Copy the nearest, keep the five moves in [`core.py`](core.py), and open a pull request.

## What they share

| | |
| :--- | :--- |
| **A blank is a question** | It asks for what is missing. It never reads a blank as a no |
| **Strangers get a warning** | Someone unlike the people it learned from gets no confident answer |
| **Simple first** | A black box is used only if it clearly beats a model you can read |
| **Gates, not hope** | Each has tests it must pass before it meets a patient. Made-up data never counts as a pass |
| **Yours stays yours** | It trains and runs on your computer. Nothing is sent anywhere, and no real person is ever put on a page |

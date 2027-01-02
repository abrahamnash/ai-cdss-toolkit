# Scaffolds

A scaffold is ready-made code for one clinical task. Each one **learns from your table, tests itself against a simple rival, answers with reasons, and refuses when it should.**

[**Try the eleven example tools**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/). Made-up people, never for patient care.

| Clinical task | It answers | Code | What it is built from | Decisions in the Atlas | |
| :--- | :--- | :--- | :--- | ---: | :--- |
| [**Risk and prognosis**](estimate/README.md) | How likely is it? | [`estimate`](estimate/scaffold.py) | [Research, code, data](../library/by-task/estimate.md) | 166 | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/estimate/example/) |
| [**Investigation**](test/README.md) | Would one more test change the plan? | [`test`](test/scaffold.py) | [Research, code, data](../library/by-task/test.md) | 1,390 | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/test/example/) |
| [**Diagnosis**](read/README.md) | What does this scan, trace or note show? | [`read`](read/scaffold.py) | [Research, code, data](../library/by-task/read.md) | 675 | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/read/example/) |
| [**Treatment**](choose/README.md) | This or that? | [`choose`](choose/scaffold.py) | [Research, code, data](../library/by-task/choose.md) | 5,805 | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/choose/example/) |
| [**Start, stop or wait**](time/README.md) | Start, wait, stop, or check again when? | [`time`](time/scaffold.py) | [Research, code, data](../library/by-task/time.md) | 2,650 | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/time/example/) |
| [**Dose**](dose/README.md) | How much, and when to adjust? | [`dose`](dose/scaffold.py) | [Research, code, data](../library/by-task/dose.md) | 279 | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/dose/example/) |
| [**Safety and eligibility**](check/README.md) | Is it safe, and do they qualify? | [`check`](check/scaffold.py) | [Research, code, data](../library/by-task/check.md) | 631 | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/check/example/) |
| [**Consent and goals of care**](agree/README.md) | What does this person want? | [`agree`](agree/scaffold.py) | [Research, code, data](../library/by-task/agree.md) | 591 | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/agree/example/) |
| [**Beds and waiting lists**](allocate/README.md) | Who goes next, and who gets the bed? | [`allocate`](allocate/scaffold.py) | [Research, code, data](../library/by-task/allocate.md) | 324 | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/allocate/example/) |
| [**Getting worse**](watch/README.md) | Is it time to call for help? | [`watch`](watch/scaffold.py) | [Research, code, data](../library/by-task/watch.md) | 155 | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/watch/example/) |
| [**Follow-up**](chase/README.md) | Who follows this up, and has it been lost? | [`chase`](chase/scaffold.py) | [Research, code, data](../library/by-task/chase.md) | 144 | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/chase/example/) |

## From nothing to a tool

Stand in the toolkit's folder, after `pip install -e .`

```bash
python -m cdss find "blood clot in the lung"       # search 12,810 decisions
python -m cdss new emerge-092                       # make the tool
python -m cdss train emerge-092 --data yours.csv    # learn from your own records, and test
python -m cdss serve emerge-092                     # answer inside a hospital record (CDS Hooks)
```

The tool is made outside this folder, in `my-tools/` beside it, so your work never mixes with ours. You get the settings, a screen, an honest report, tests, a model card, a study plan and a page for the hospital. To have an AI do the whole job, use [**the one prompt**](../prompts/BUILD.md).

Ten decisions come with finished settings: `pulmon-251`, `emerge-092`, `radiol-044`, `cardio-176`, `infect-027`, `endocr-283`, `cardio-413`, `nephro-054`, `medica-056`, `medica-053`. Every other decision starts on a made-up scale from 0 to 10, and says so.

## The settings

All of them are in `config.json`. The examples' settings are in [`showcase.json`](showcase.json).

| Setting | What it does |
| :--- | :--- |
| `moment`, `only_for` | Where, when and by whom it is used, and who it is for. The screen opens with this |
| `never_if` | **Safety rules that a person wrote. They outrank the model.** Each has `if`, `never`, `because` and `source`. [How to write one](rules.py) |
| `check_first` | What to check before acting, whatever the tool says |
| `facts` | Each fact: `name`, `unit` (or `yes/no`), `possible` range, `normal` range for the High and Low flags, `other_units` to catch mix-ups, `fhir` code to read it from a hospital record, `source`. For made-up people: `usual` range and `step` |
| `record` | Three made-up patients for the screen |
| `invented` | True while any number is made up. The tool stays "not ready" until you set it to false |
| `reviewed_by_clinician` | A named clinician. Without one, the tool stays "not ready" |
| `randomized` | True if a trial picked who got what |
| `split` | Shares to learn, tune and test on. The usual is `[0.6, 0.2, 0.2]` |
| The rest | Specific to the scaffold. Its README explains them |

## What happened on real people

We ran five of them on old public patient data. **One passed all its tests. Four were turned down by their own tests**, for good reasons:

| Clinical task | Who | Tests passed | What it found |
| :--- | :--- | :--- | :--- |
| Risk and prognosis | 2,982 women in Rotterdam, tested on 686 in Germany | 2 of 4 | Learned in Rotterdam, tested in Germany. It ranked women a little better than counting nodes alone, and its percentages were off by 5.7 points. **Not ready:** refit it locally first |
| Treatment | 915 people in a randomized trial | 1 of 3 | **Found the winner the trial found:** fluorouracil with levamisole. With few people held back, the range still included no difference, so it **isn't proven here** |
| Investigation | 918 people from five older datasets | 4 of 4 | **Passed.** It asked for about one test for every three people. Testing everyone takes two each. It did slightly more good |
| Getting worse | 312 people over up to 14 years | 3 of 5 | Caught 82% of deaths and transplants early. Bilirubin alone caught 79%, so it **hasn't earned its place** |
| Dose | 59 newborns | 0 of 3 | Too few babies, and its range was too narrow. **Turned itself down** |

Run it yourself: `python -m scaffolds.real.run`. The other six have only met made-up people, because we found no open table that fits them from here.

## Why eleven?

A kind of decision earns its own scaffold only if it needs different code. We let the decisions sort themselves to find out: [how](https://github.com/abrahamnash/clinical-decision-atlas/blob/main/docs/SCAFFOLDS.md). Need one that isn't here? Copy the nearest, keep the five moves in [`core.py`](core.py), and open a pull request.

## What they share

| | |
| :--- | :--- |
| **People's rules come first** | A safety rule that a person wrote outranks every model, and its reason is shown first |
| **A blank is a question** | It asks for what is missing. It never reads a blank as a no |
| **Strangers get a warning** | Someone unlike the people it learned from gets no confident answer |
| **Simple first** | A complex model is used only if it clearly beats one you can read |
| **It tests itself** | Each has tests it must pass before it meets a patient. Made-up data never counts as a pass |
| **Has the ward changed?** | `python -m cdss drift my-tool --data this-month.csv` compares new people with those it learned from |
| **Yours stays yours** | It trains and runs on your computer. Nothing is sent anywhere, and no real person is ever put on a page |

# The library: everything we found

Papers, open code and people, for each layer of an AI-CDSS. **Search it all on the [Library page](https://claude.ai/artifact/EDqWq5q4WCeR7zmpxL9S3Y#library)** (private for now).

**It isn't everything that exists.** AI collected and sorted it on 31 December 2026 and 1 January 2027, and no clinician has checked it.

### Start here: [what to build with, and why](build-with/README.md)

One short page for each layer and each kind of decision.

| Folder or file | Holds | How well read |
| --- | --- | --- |
| [`build-with/`](build-with/README.md) | The answer, in nine short pages | Checked by a second AI |
| [`systems.csv`](systems.csv) | 353 existing AI-CDSS: in hospitals, for sale, open, and the old ones that stopped. What each decides, its results, and how it could be wrong | Mostly summaries |
| [`papers.csv`](papers.csv) | 1,674 papers, each with the same facts | Mostly summaries |
| [`code.csv`](code.csv) | **One list of all code:** 749 new projects described in full, and 1,466 we already had, in less detail | Mostly readmes. Licences read from the files by a script |
| [`groups.csv`](groups.csv) | 45 research groups worth following | By name |
| [`inbox/`](inbox/) | The 20 searches as they came in, every re-check and every correction | |
| [`explanation.csv`](explanation.csv) | 203 works on interpretability and XAI, from medicine and 40 or so other fields: what each gives us, its code and its licence | About half as summaries. The rest by title, with a line from general knowledge |
| [`van-der-schaar/`](van-der-schaar/README.md) | The whole lab: 467 papers and 74 code projects | Code described one by one. Papers sorted by keyword |
| [`other_groups.csv`](other_groups.csv) | 638 papers from 12 other people who lead the field | Sorted by keyword, not read |
| [`works.csv`](works.csv) | 344 works, each with its result, how it could be wrong, and a verdict. **The most carefully checked list** | Mostly summaries |
| [`other_fields.csv`](other_fields.csv) | 22 ideas from aviation, weather, law and more, with how each would look here | Summaries |
| [`people.csv`](people.csv) | 383 people and groups | |
| [`datasets.csv`](datasets.csv) | 40 datasets for the scarce problems. The full 244 are in [`open-data/`](../open-data/) | |
| [`coverage.csv`](coverage.csv) · [`notes/`](notes/) | Where we searched, how well, and what we could not find | |
| [`REVIEW.md`](REVIEW.md) · [`STAGE3.md`](STAGE3.md) | What a second look changed, and the plan for reading ten in full | |

The 1,368 code projects from medical papers are in [`landscape/data/code.csv`](../landscape/data/code.csv).

### How far to trust the new lists

A fresh AI re-opened one row in ten, 291 rows. **181 were right, 68 had small slips, 41 were wrong, and 1 would not open.** Lists with more than one wrong row in ten were gone through again, row by row: 10 of the 20. A second look at three of those found 4 wrong in 30.

So expect roughly one row in ten to still have a mistake. Copied numbers are nearly always right. Mistakes sit in the added words: how strong the evidence is, and how it could be wrong. **Open the source before you quote anything.**

**Still missing:** computer science conferences (arXiv refused us), Chinese-language databases, and running the best code. See [job D](../handoffs/D-library-and-kits.md).

## What we would build on

Reviewed twice by AI. Most works were read as summaries only, and no code was run.

**The big list is for looking things up. The picks below are the answer.** About nine in ten works come from outside Cambridge, Oxford, Stanford, MIT and Harvard.

**One term used throughout.** A "score" of 0.5 to 1 says how well a tool ranks people from low to high risk: 0.5 is guessing and 1 is perfect. It doesn't say whether the percentages are true.

## The most important finding

**Tools helped patients when they were tied to a clear next action. Showing a better prediction alone mostly didn't.**

| Tied to an action | Result | Prediction alone | Result |
| --- | --- | --- | --- |
| [COACH](https://doi.org/10.1056/NEJMoa2211680), Canada: a heart failure score decides home or hospital, with a fast clinic visit | Death or heart admission 12.1%, against 14.5% | [MARS-ED](https://doi.org/10.1038/s41467-025-66947-7), Netherlands: ranked risk better than doctors | Changed 1 plan in 644 |
| [PORSCH](https://doi.org/10.1016/S0140-6736(22)00182-9), Netherlands: a daily checklist after pancreas surgery says when to scan, drain or treat | Serious harm 8%, against 14% | [CoMET](https://doi.org/10.1038/s41598-026-39051-z), US: a risk picture on the ward | No gain |
| [Dundee](https://doi.org/10.1056/NEJMsa1508955): a list of fixable drug risks, with paid review time | Stomach bleed and ulcer admissions fell by a third | [Swansea](https://doi.org/10.1136/bmjqs-2018-007976): a general risk list for family doctors | Admissions rose about 1% |

This is our reading across different trials, not proof. The clearest exception is a [heart-tracing alert in Taiwan](https://doi.org/10.1038/s41591-024-02961-4), which only messaged the doctor, and deaths fell from 4.3% to 3.6%.

## The picks

| Layer | Start with | Why | Its limit | Review |
| --- | --- | --- | --- | --- |
| **1. Risk** | A simple score tied to an action. It is also the one to beat | COACH above. In [Saudi Arabia](https://doi.org/10.1001/jama.2024.25982) (60,055 patients), a three-sign alert cut deaths by about 15% | Good AI can rank better, mostly when it sees more facts, such as blood tests | Keep, new example |
| **1. Which treatment** | Baseline risk and the average trial effect, **plus one test: does the effect change with risk?** | Best when the effect really is steady ([648 simulated trials](https://doi.org/10.1186/s12874-023-01889-6)). [PETRUSHKA](https://doi.org/10.1001/jama.2026.1327) partly uses this sum: 17% stopped their antidepressant, against 27% | The evidence we gave before didn't test this. PETRUSHKA's gain could be chance, depending on who went missing | Keep, with a big limit |
| **1. How much** | Drug-level models: [posologyr](https://github.com/levenc/posologyr) (France) to run, [tdmore](https://doi.org/10.1002/cpt.70090) (Belgium) for trial evidence | 52% of kidney transplant patients reached the target, against 36% | Few trials show better health ([one that did](https://doi.org/10.1001/jama.2021.21316)), and [one](https://doi.org/10.1007/s00134-022-06921-9) showed no gain at all. AGPL licence: a product built on it must share its code | Keep, with a limit |
| **1. Which test** | One fixed list per complaint, with an agreed "you can stop now" line | [MODIGLIANI](https://doi.org/10.1001/jama.2021.20750) (France, Spain): lung scans fell from 40% to 30% safely. [ELMO](https://doi.org/10.1186/s13012-020-01059-y) (Belgium): fewer, better blood tests | Works as the agreed pathway. As optional advice it [changed nothing](https://doi.org/10.1001/jama.2024.27853) in Germany | New |
| **1. Images** | [nnU-Net](https://github.com/MIC-DKFZ/nnUNet) (Germany) | Held up against newer methods | Its own makers ran the comparison | Keep, with a limit |
| **2. Explanation** | A model readable from the start, which clinicians can correct. Refit it when a fact is dropped | In [Germany](https://doi.org/10.3389/fmed.2022.960296), a team of three deleted 18 of 85 curves and lost little accuracy | A weak model (0.68), and never carried unchanged to a second hospital | Keep, with a limit |
| **3. Language** | Fixed-rule sentences. A language model has to earn its place | Two small trials found no clear gain from a language model over fixed text ([diet](https://aclanthology.org/2025.inlg-main.44/), [mood](https://doi.org/10.2196/67365)) | Neither tested an explanation written for clinicians. Two small studies since have, and [neither showed better decisions](build-with/layer-3-language.md) | Keep, with a limit |
| **Teamwork** | The doctor answers first, then sees the tool. A second doctor settles disagreements | Beat showing AI advice in [all 10 datasets](https://arxiv.org/abs/2603.29866) (Berlin) | Old data, not live care. Did worse when the AI was wrong | New, to try |
| **Screens** | [CDS Hooks](https://github.com/cds-hooks/docs), a standard doorway into hospital record systems | Open, and tested in a trial | It is plumbing: use rose only from 2.6% to 6.0% of visits | Keep, with a limit |
| **All together** | [AICare](https://arxiv.org/abs/2602.00726) (Peking) for design ideas. [AMPEL](https://arxiv.org/abs/2611.30990) (Leipzig) to study as a hospital engine | The closest anyone has come | AICare: 16 clinicians, no clear gain in accuracy, no licence. AMPEL: one live kidney rule, no prediction model | Keep, for ideas only |

**Dropped:** GAM Changer (seven data scientists tested it, no doctors) and Smart Triage as the lead example (one hospital with it and one without in each country).

**Nobody we found has all of it:** open, three layers, a checker, many screens and proven benefit. That is the gap.

## Six rules this gives us

1. **Start simple, tie it to an action, and make complexity prove itself.** *Fairly sure.* In [15 Danish hospitals](https://doi.org/10.1101/2025.10.12.25337794), a complex model found at most 1.9 more true cases per 10,000 patients than a simple score. Among the sickest it was 78 per 10,000. So test both, and look at who gains.
2. **Test with wrong advice, right advice, and a clock running.** *Sure for written cases, unknown at the bedside.* In a [US study](https://doi.org/10.1001/jama.2023.22295) of 457 clinicians, biased AI cut accuracy by 11 points. Good AI raised it by 3. [Rushed doctors](https://doi.org/10.64898/2026.10.29.26366324) took more wrong advice. Never plant wrong advice in live care.
3. **Persuasive isn't the same as correct.** *Fairly sure.* In [Seoul](https://doi.org/10.1038/s41746-025-01958-8), plain words made 63 doctors follow advice more. That is one study, and it measured agreement, not whether they were right.
4. **Prompt at the moment of decision, for few well-chosen patients, with an action known to help. Block the screen only if delay does harm.** *Unsure.* We used to say "only when urgent". That was too strong: a [non-urgent prompt](https://doi.org/10.1016/j.jacc.2023.02.005) got a missing heart drug started in 30% of visits, against 12%. But a [kidney alert](https://doi.org/10.1136/bmj.m4786) with ready-made orders helped nobody overall. An order button isn't enough.
5. **A finding must change what happens next, and that next step must be known to work.** *Likely.* Sorting chest X-rays by AI [didn't shorten](https://doi.org/10.1038/s41591-026-04253-5) the 53-day wait for a scan. A [kidney warning](https://doi.org/10.1001/jamanetworkopen.2026.22554) did bring a specialist sooner, and nothing improved.
6. **Check at every new hospital, and keep checking. Adjust only if the check says so, by the smallest change that works.** *Sure about checking.* Intensive care models lose [0.04 on average](https://doi.org/10.1186/s12911-024-02830-7). Our old figure of 0.20 was the worst case. Count events, not patients: aim for at least 100 people who had the outcome.

## The threads Abraham named

| Thread | What we found | Verdict |
| --- | --- | --- |
| **Swarm intelligence** (doctors nudge a shared answer together) | [84% right](https://doi.org/10.1038/s41746-019-0189-7), against 80% for a plain average of the same doctors: two more X-rays in 50. Four authors work for the seller. An [outside test](https://doi.org/10.1007/s10278-022-00662-3) was too small to settle it | Avoid the product. Use separate votes |
| **DJINN** (a neural network shaped by decision trees) | Open licence, but its authors call it a black box, and it has no weight per factor. No patient study found | Avoid for a personal, weighted system |
| **PECLIDES** (rules pulled from a forest of trees) | It re-ranks old rules and never refits. No repeat or follow-up found | Keep the idea, not the code |
| **CME and MEME** (pulling readable ideas out of a trained model) | CME was tested on shapes and birds. MEME copied an intensive care model, and dropped from 86% to 80% | Watch |
| **Adding or dropping a factor honestly** | Medical statistics does it better: [Utrecht](https://doi.org/10.1093/eurjpc/zwad187) adds a factor by simple arithmetic. [Vanderbilt](https://doi.org/10.1093/biostatistics/kxy040) drops one by refitting | **Start here** |
| **van der Schaar and the Cambridge centre** | Many open libraries, almost no outside test on patients. In a [Dutch test](https://doi.org/10.1016/j.jcrc.2025.155247), plain regression won. Cambridge tools in real use, such as CanRisk and PREDICT, came from other groups | Use as research code |

## Ideas from other fields worth trying

| Idea | Field | What it would look like | Smallest test | The catch |
| --- | --- | --- | --- | --- |
| **"Why not the other option?"** | Robot planning | Tap the option you prefer, and see the two plans side by side | Ten cases of one disease, two specialists list their "why nots" | Needs treatment rules people agree on |
| **Confidence that updates after acting** | Aviation | After treatment starts, the tool says whether the response is on track | Replay old cases visit by visit | Pilots see results in seconds. Clinics wait months |
| **"How did I do on patients like this?"** | Weather forecasting | The card shows the closest past cases and what really happened | 20 doctors, 12 cases, the tool wrong in half | **New doubt:** in [Norway](https://doi.org/10.1097/j.pain.0000000000003456), advice from similar past patients didn't help, and function was a little worse. It had only 105 past patients |

**One to skip:** the grid that spies use to weigh competing explanations. When tested, it didn't improve accuracy.

## What we don't know

- **Which treatment for one person?** We found no finished trial where a learned "personal benefit" model beat giving everyone the best single treatment. Cancer gene-matching trials have now been searched, and [results are mixed](../configurations/which-treatment/build_with.md).
- **Which test next, as results come in?** Machine learning has prompted one fixed next test in trials. We found none that chose among several, [step by step](build-with/another-test.md).
- **Explanations in Africa:** no study we could open asked clinicians or patients there to judge the explanation of a prediction. A Sydney thesis on West Africa would not open, so don't claim nobody has done it.
- **Thin places:** eastern Europe, Portugal, Greece, Türkiye, Latin America in Spanish and Portuguese, Chinese-language papers, and US universities that serve minorities. See [`coverage.csv`](coverage.csv).
- **Computer science conferences** were searched far less than medical journals.

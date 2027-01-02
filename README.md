<!--repos-->
[Atlas](https://github.com/abrahamnash/clinical-decision-atlas) &nbsp;·&nbsp; **Toolkit** &nbsp;·&nbsp; [IV to Oral](https://github.com/abrahamnash/iv-to-oral-cdss)
<!--/repos-->

# AI-CDSS Toolkit

<a href="https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/"><img src="assets/hero.svg" alt="One decision, one tool. Eleven clinical tasks on one line, and the line runs on to an example tool: restore the heart rhythm or slow the rate, who goes to the operating room next, is this patient getting worse, what does this picture show." width="100%"></a>

**Clinical AI for the decisions physicians make. Open code that turns one decision into one tested tool. The clinician decides.**

> **Research only. An open first draft, not yet reviewed by clinicians. Never use it for patient care.**

*AI-CDSS* means AI clinical decision support system: software that helps with a decision. This is the code behind the [Clinical Decision Atlas](https://github.com/abrahamnash/clinical-decision-atlas).

## How it works

Notes, results, scans, tracings, orders and devices all feed the health record. A tool runs over it in three layers, with a screen on top:

1. **Works it out.** Statistics and machine learning. Simple models first, and a complex one has to win its place.
2. **Shows why.** The facts that moved the answer, and what would change it.
3. **Puts it in words.** Fixed sentences today. A language model may reword them where it helps, and every number is checked.

<details>
<summary><b>Follow one tool, from the clinic to the gap</b></summary>

Here is one tool, `cardio-176`, from the clinic to the gap.

| The chain | One example |
| :--- | :--- |
| **The moment** | Heart clinic. A patient has a new irregular heartbeat, called atrial fibrillation, with few symptoms |
| **The decision** | [Restore the rhythm early, or only slow the rate?](https://abrahamnash.github.io/clinical-decision-atlas/map/#cardio-176) |
| **The tool** | [Try it](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/choose/example/), with made-up people |
| **The code inside** | [`scaffolds/choose/`](scaffolds/choose/README.md). It compares the two treatments in people like this one |
| **Research and open projects** | **Used:** [doubly robust estimation](https://doi.org/10.1080/01621459.1994.10476818), [scikit-learn](https://github.com/scikit-learn/scikit-learn). **Read:** [PETRUSHKA](https://doi.org/10.1001/jama.2026.1327). **Worth adding:** [EconML](https://github.com/py-why/EconML). [See them all](library/by-task/choose.md) |
| **The data** | [AFFIRM](https://biolincc.nhlbi.nih.gov/studies/affirm), a US trial of these two treatments. Free to request |
| **What's missing** | We haven't requested that trial's data yet, and no heart specialist has checked the tool |

</details>

## A few of the tools

Four of many, on made-up patients. Each opens on its own page.

| <a href="https://abrahamnash.github.io/iv-to-oral-cdss/app/"><img src="https://abrahamnash.github.io/clinical-decision-atlas/assets/tools/iv.svg" alt="Switch to tablets today?" width="200"></a> | <a href="https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/right-bed/"><img src="https://abrahamnash.github.io/clinical-decision-atlas/assets/tools/right-bed.svg" alt="Intensive care, ward or home?" width="200"></a> | <a href="https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/blood/"><img src="https://abrahamnash.github.io/clinical-decision-atlas/assets/tools/blood.svg" alt="Give blood, or wait?" width="200"></a> | <a href="https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/leaving/"><img src="https://abrahamnash.github.io/clinical-decision-atlas/assets/tools/leaving.svg" alt="Who needs extra help?" width="200"></a> |
| :--- | :--- | :--- | :--- |
| Hospital antibiotics<br>**[Switch to tablets today?](https://abrahamnash.github.io/iv-to-oral-cdss/app/)** | The right bed<br>**[Intensive care, ward or home?](https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/right-bed/)** | Blood and tests<br>**[Give blood, or wait?](https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/blood/)** | Leaving hospital<br>**[Who needs extra help?](https://abrahamnash.github.io/ai-cdss-toolkit/prototypes/leaving/)** |

**[See all the tools](https://abrahamnash.github.io/clinical-decision-atlas/tools/#all)**

## Try it

**[Try the tools](https://abrahamnash.github.io/clinical-decision-atlas/tools/#all)** in your browser. Or make one. You need Python 3.10 or later.

<!--start-->
```bash
git clone https://github.com/abrahamnash/ai-cdss-toolkit
cd ai-cdss-toolkit
python3 -m venv .venv && source .venv/bin/activate   # on Windows: .venv\Scripts\activate
pip install -e ".[test]"
python -m cdss find "atrial fibrillation"            # search 12,810 decisions
python -m cdss new cardio-176                        # make a tool for one
```
<!--/start-->

It lands in `../my-tools/cardio-176/`: a screen, a test report and a study plan. It starts with made-up people and learns from your data. Or paste [the one prompt](prompts/BUILD.md) into an AI coding assistant, and it does the whole job.

## What it's built from

Pick a moment you know. Each link opens the papers, open code and data behind that task, marked **Used** (it runs in ours), **Read** (it shaped a choice) or **Worth adding** (found, not run by us).

| Clinical task | A moment in the clinic | Tool |
| :--- | :--- | :--- |
| [**Diagnosis**](library/by-task/read.md) | A full reading list. Which chest X-ray should be looked at first? | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/read/example/) |
| [**Treatment**](library/by-task/choose.md) | Heart clinic. Restore the rhythm, or slow the rate? | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/choose/example/) |
| [**Start, stop or wait**](library/by-task/time.md) | Ward round, 8 am. Day three of IV antibiotics: switch to tablets today? | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/time/example/) |
| [**Getting worse**](library/by-task/watch.md) | Ward, 4 am. Breathing rate climbing: call the team now? | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/watch/example/) |

<details>
<summary><b>See the other seven</b></summary>

| Clinical task | A moment in the clinic | Tool |
| :--- | :--- | :--- |
| [**Risk and prognosis**](library/by-task/estimate.md) | Discharge after a lung flare-up. Who needs extra help at home? | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/estimate/example/) |
| [**Investigation**](library/by-task/test.md) | Emergency department. A possible lung clot: which test first, if any? | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/test/example/) |
| [**Dose**](library/by-task/dose.md) | A week of home sugar readings. Raise, hold or lower the insulin? | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/dose/example/) |
| [**Safety and eligibility**](library/by-task/check.md) | Two missed blood thinner doses before a planned heart shock. Go ahead? | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/check/example/) |
| [**Consent and goals of care**](library/by-task/agree.md) | Starting dialysis. At home, or at a center? | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/agree/example/) |
| [**Beds and waiting lists**](library/by-task/allocate.md) | A free operating slot at 7:40 am. Who can take it? | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/allocate/example/) |
| [**Follow-up**](library/by-task/chase.md) | Results still pending at discharge. Who will look at them? | [Try](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/chase/example/) |

</details>

## Does it work?

Five tools were run on old public patient data. **One passed all its tests. Four were turned down by their own tests.** The other six have only met made-up people.

| Tool | Run on | What happened |
| :--- | :--- | :--- |
| **Investigation** | 918 people, five older datasets | **Passed.** It asked for about one test for every three people. Testing everyone takes two each |
| Risk and prognosis | 2,982 women in Rotterdam, then 686 in Germany | **Turned down.** Its percentages were off by 5.7 points |
| Treatment | 915 people in a cancer trial | **Turned down.** It picked the trial's winner, but the gain could be chance |
| Getting worse | 312 people with liver disease | **Turned down.** It caught 82% of deaths and transplants. One blood test alone caught 79% |
| Dose | 59 newborns | **Turned down.** Too few babies |

## Add what's missing

1. **Add a paper, open project or dataset.** One row in [`sources.csv`](library/by-task/sources.csv). Each task page says what to look for.
2. **Correct a decision** in your own specialty, in the [Atlas](https://github.com/abrahamnash/clinical-decision-atlas/issues/new?template=correct-a-decision.yml). No code.
3. **Run a stronger engine** inside a tool, and see whether it wins. [How](CONTRIBUTING.md).

## Find your way

- [By clinical task](library/by-task/README.md): the research, code and data in one place
- [The library](library/README.md): about 3,200 papers and 353 existing tools
- [The labs](library/labs/README.md): 1,104 open projects from 66 labs
- [Datasets](open-data/README.md): 22,834, and which to start with
- [Our tools](projects/README.md): two prototypes and two plans
- [The code](scaffolds/README.md): settings, tests and how to extend it

## Help and licence

Stuck, or found a fault? [Open an issue](https://github.com/abrahamnash/ai-cdss-toolkit/issues). For a private word, [write to Abraham Nash](https://www.linkedin.com/in/abraham-nash-866502270/), a medical doctor and computer scientist. Never post patient information.

Everything here is under the [MIT licence](LICENSE). It holds no patient data. AI found, wrote and checked almost all of it.

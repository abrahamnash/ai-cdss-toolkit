# Prototypes

One clinical moment each, as it would look inside a hospital's record system. Change a fact, and the answer changes.

**Research only. No clinician has reviewed it. Never use it for patient care.** Every patient, number and hospital here is made up. None of these has been tested on real records.

| The moment | The question | What works it out | Leans on |
|---|---|---|---|
| [Blood or Wait](blood/index.html) | The morning count has dropped again. Give blood, or wait? | The line for this person, signs of bleeding, and whether the fall is more than chance | [AABB 2023](https://doi.org/10.1001/jama.2023.12914), [MINT 2023](https://doi.org/10.1056/NEJMoa2307983) |
| [The Right Bed](right-bed/index.html) | Pneumonia at 2 am. Intensive care, ward or home? | Two counts side by side, then what no score holds | [ATS and IDSA 2019](https://doi.org/10.1164/rccm.201908-1581ST), [CURB-65](https://doi.org/10.1136/thorax.58.5.377) |
| [Safe Home](leaving/index.html) | Six people leave tomorrow. Who needs a visit, a pharmacist or a call? | The HOSPITAL score, and what would bring each person back | [53 trials in heart failure](https://doi.org/10.1002/ejhf.765), [HOSPITAL score](https://doi.org/10.1001/jamainternmed.2015.8462) |
| [Ward Watch](ward-watch/index.html) | 4 am, one doctor. Who first? | An early warning score, its direction, the nurse's worry, and missing readings | [NEWS 2013](https://doi.org/10.1016/j.resuscitation.2012.12.016), [CONCERN 2025](https://doi.org/10.1038/s41591-025-03609-7) |
| [What Matters](what-matters/index.html) | Advanced illness, admitted again. Is it time to ask what matters? | Signs of change, the plan on file, and whether today is a good day | [Serious illness talks, a trial](https://doi.org/10.1001/jamainternmed.2019.0077) |
| [Keep, Space or Stop](asthma-injection/index.html) | Severe asthma, well for a year. Keep the injection? | Control, risk, inhalers taken, and what the person wants | [OPTIMAL 2024](https://doi.org/10.1183/13993003.00404-2024), [COMET 2022](https://doi.org/10.1183/13993003.00396-2021) |
| [Nothing Lost](lung-nodule/index.html) | The scan saw something six months ago. Did anyone act? | Reads the old report, works out when the next scan was due, and looks for it | [Fleischner Society 2017](https://doi.org/10.1148/radiol.2017161659) |
| [The Referral Pile](referrals/index.html) | Eight letters for one clinic. Who is seen first? | Warning signs, tests, and the test nobody did | [Canadian wait times 2006](https://doi.org/10.1155/2006/343686), [Stool test guideline 2022](https://doi.org/10.1136/gutjnl-2022-327985) |
| [Kidney at 2 am](kidney-offer/index.html) | A kidney is offered. Take it, or wait? | A small model, with made-up rates, of the next 10 years either way | [Higher-score kidneys 2014](https://doi.org/10.1111/ajt.12830) |

IV antibiotics to tablets has its own home: [IV to Oral](https://github.com/abrahamnash/iv-to-oral-cdss).

## What is on each screen

1. The record: patient banner, allergies, problems, medicines (never a dose), results with units, ranges and flags, reports and notes.
2. The tool beside it, in three layers: it **works it out**, **shows why**, and **puts it in words**. What is missing, and who to ask. Every option, with the reasons for and against.
3. Choose, and see what happens next. Undo. If a fact changes after you chose, it says so.

No language model runs here. The words are fixed sentences filled in from the facts, and a number that isn't in the record is thrown out.

## How one is made

```
prototypes/
  blood/demo.json     the made-up people, the facts, the options, the safety rules, the sources
  blood/logic.js      the rules for this one decision, short enough to read aloud
  parts/engines.js    the toolkit's engines in the browser: safety rules, change or chance, trend, weighing options
  parts/tool.js       applies the safety rules, lists what is missing, checks the words
  parts/screen.js     the screen they all share. It knows no medicine
  build.py            makes blood/index.html, one file that opens anywhere
  test_prototypes.py
```

```
python prototypes/build.py
python -m pytest prototypes -q        (needs Node)
```

To add one: copy a folder, change `demo.json` and `logic.js`, build, then add a row here and a few cases to the tests. A safety rule is one line in `demo.json`, such as `{"if": "oxygen < 90", "never": "home", "because": "Oxygen is too low to leave hospital."}`, and it outranks everything else.

Found something clinically wrong? Please [open an issue](https://github.com/abrahamnash/ai-cdss-toolkit/issues). That is the most useful thing anyone can do here.

**Are you a clinician?** [These short questions](QUESTIONS.md) are sorted by specialty. Each takes under a minute, and each one would make a tool safer.

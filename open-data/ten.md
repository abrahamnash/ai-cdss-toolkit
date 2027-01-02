# The best data for ten decisions

[← Datasets](README.md)

Looked up on 2 January 2027. We start with these ten because hospitals meet them every day. Each table lists the five datasets to begin with, in order.

**What the data must hold:** who the patient was, what was known at that moment, which option was chosen, and what happened next. "By chance" means a trial picked the option, so it can show what works. Ordinary records can't, because sicker people get stronger treatment.

**How to get it:** *Now* means a download or a free login. *Ask* means an account, a form or an agreement first. We have requested none of them.

## 1. Hospital antibiotics

| | Dataset | It can show | It can't show | Get it |
| --- | --- | --- | --- | --- |
| 1 | [Pneumonia trial, when to stop](https://doi.org/10.1371/journal.pone.0307193). 468 ward patients | If a blood test lets you stop sooner, by chance | Which drug. Drip or tablet | Now |
| 2 | [Stanford germ tests](https://doi.org/10.1038/s41597-025-05649-7). 280,000+ people | Which drug would work on this germ | When to switch or stop. Whether people got better | Now |
| 3 | [MIMIC-IV](https://doi.org/10.1038/s41597-022-01899-x) | Each drug ordered and given, and deaths | What works. One US hospital | Ask |
| 4 | [OVIVA](https://doi.org/10.1056/NEJMoa1710926). 1,054 people | Tablet or drip, by chance | Anything but bones and joints | Ask |
| 5 | [GEMINI](https://geminimedicine.ca/access-gemini-data/). About 40 Ontario hospitals | The same choices on Toronto wards | What works, on its own | Ask |

**Biggest gap:** an open trial of drip to tablet in adults on ordinary wards. Two to ask for: [BALANCE](https://clinicaltrials.gov/study/NCT03005145), 7 or 14 days, led from Sunnybrook in Toronto, and [RAIN](https://clinicaltrials.gov/study/NCT03247920), drip to liquid medicine in 510 newborns.

## 2. Tests, blood and scans

| | Dataset | It can show | It can't show | Get it |
| --- | --- | --- | --- | --- |
| 1 | [Child head injury](https://pecarn.org/datasets/). 42,412 children | Who had a CT, and who had a serious injury | Adults. Blood tests | Ask |
| 2 | [Alerts on costly scans](https://doi.org/10.1371/journal.pone.0213373). 3,511 clinicians | Whether an alert changes what gets ordered, by chance | Whether patients did better | Now |
| 3 | [PROMISE](https://doi.org/10.1056/NEJMoa1415516). 10,003 people | Heart CT or stress test, by chance | Doing no test at all | Ask |
| 4 | [MIMIC-IV](https://doi.org/10.1038/s41597-022-01899-x) | Which repeat blood tests come back the same | If skipping one is safe | Ask |
| 5 | [GEMINI](https://geminimedicine.ca/access-gemini-data/) | Ordering habits across Ontario | If skipping one is safe | Ask |

**Biggest gap:** nobody records what a result changed. Without that, we can spot a predictable test but not prove a useless one.

## 3. The right bed

| | Dataset | It can show | It can't show | Get it |
| --- | --- | --- | --- | --- |
| 1 | [Yale emergency visits](https://github.com/yaleemmlc/admissionprediction). 560,486 visits | Admit or send home, from what triage knew | If it was the right call. Intensive care | Now, but it has no licence |
| 2 | [MC-MED](https://doi.org/10.1038/s41597-025-05419-5). 118,385 visits | Where people went, with minute-by-minute readings | People not on a monitor | Ask |
| 3 | [MIMIC-IV-ED](https://physionet.org/content/mimic-iv-ed/). 400,000+ visits | Admission, and return within 72 hours | A second hospital | Ask |
| 4 | [ICE-CUB 2](https://doi.org/10.1001/jama.2017.13889). 3,037 people over 74 | If more intensive care helps, by chance | Younger people | Ask |
| 5 | [GEMINI](https://geminimedicine.ca/access-gemini-data/) | Toronto wards and later moves | Who was sent home instead | Ask |

**Biggest gap:** people considered for an intensive care bed and turned down. National registries hold only those who got one.

## 4. Leaving hospital safely

| | Dataset | It can show | It can't show | Get it |
| --- | --- | --- | --- | --- |
| 1 | [Help for frail older people](https://doi.org/10.1371/journal.pone.0121340). 433 people | If a geriatrician's help after discharge pays off, by chance | Who gains most. It is small | Now |
| 2 | [US diabetes stays](https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008). 100,000+ | Who comes back in 30 days | What help they had. It ends in 2008 | Now |
| 3 | [US readmissions database](https://hcup-us.ahrq.gov/nrdoverview.jsp). 13 to 17 million stays a year | Returns to any hospital in the state files | Blood tests. Why they came back | Ask |
| 4 | [MIMIC-IV](https://doi.org/10.1038/s41597-022-01899-x) | Full detail before discharge, and deaths | Returns to other hospitals | Ask |
| 5 | [GEMINI](https://geminimedicine.ca/access-gemini-data/) | Older medical patients in Ontario | Home care, unless linked | Ask |

**Biggest gap:** what help each person got at home. We can guess who returns, not who needed what. Ontario's home care records at ICES may fill it. We haven't checked.

## 5. Spotting decline early

| | Dataset | It can show | It can't show | Get it |
| --- | --- | --- | --- | --- |
| 1 | [INSPIRE](https://doi.org/10.1038/s41597-024-03517-4). About 130,000 operations | Ward readings 4 to 6 times a day, then intensive care or death | Medical patients. One Korean hospital | Ask |
| 2 | [CONCERN trial](https://physionet.org/content/concern-early-warning/). 60,893 stays | If showing a warning saves lives, by chance | How to build one. Scores and readings are left out | Ask |
| 3 | [MC-MED](https://doi.org/10.1038/s41597-025-05419-5) | The first hours, minute by minute | The ward | Ask |
| 4 | [eICU](https://doi.org/10.1038/sdata.2018.178). 208 hospitals | If a tool holds up in other hospitals | Ordinary wards. It is intensive and step-down care | Ask |
| 5 | [GEMINI](https://geminimedicine.ca/access-gemini-data/) | Medical wards in Toronto | Not known if ward readings are complete | Ask |

**Biggest gap:** open readings from ordinary medical wards, with what staff did next.

## 6. Goals of care

| | Dataset | It can show | It can't show | Get it |
| --- | --- | --- | --- | --- |
| 1 | [SUPPORT2](https://archive.ics.uci.edu/dataset/880/support2). 9,105 people | A do-not-resuscitate order, its day, survival and function | Today's care. It is from 1989 to 1994 | Now |
| 2 | [MIMIC-IV](https://github.com/MIT-LCP/mimic-code/blob/main/mimic-iv/concepts/treatment/code_status.sql) | When an order changed in intensive care | If anyone talked with the patient first | Ask |
| 3 | [US study of older people](https://doi.org/10.1016/j.jpainsymman.2022.06.012) | What 5,547 people said they'd want | What they then got in hospital | Ask |
| 4 | [Oregon treatment orders](https://doi.org/10.1089/jpm.2018.0446). 29,694 deaths in two years | Signed wishes, matched to deaths | People who never signed | Ask |
| 5 | [US palliative care library](https://data.qdr.syr.edu/dataverse/pcrc) | Talks tested by chance, study by study | One large group. Studies are small | Ask |

**Biggest gap:** what the patient said mattered, next to what was then done. Also, a death forecast is not the same as needing a talk. No dataset marks who needed one.

## 7. High-cost drugs

| | Dataset | It can show | It can't show | Get it |
| --- | --- | --- | --- | --- |
| 1 | [Eye injection trials](https://public.jaeb.org/drcrnet/stdy). 31 trials | Start now or watch, and which drug, by chance | Joints, bowels and skin | Now. Read the terms |
| 2 | [Moorfields eye injections](https://doi.org/10.1136/bmjopen-2018-027441). 6,664 people | How spacing tracks with sight, in real clinics | What caused it | Now |
| 3 | [SPARE](https://doi.org/10.1016/S2468-1253(22)00385-5). 211 people | Stop infliximab or stay on it, by chance | Spacing out. It is small | Ask |
| 4 | [Immunoglobulin for nerve disease](https://doi.org/10.1093/brain/awac054). 60 people | Stop or stay on it, by chance | Who can stop. It is tiny | Ask |
| 5 | [Scotland's specialist drugs](https://doi.org/10.23889/ijpds.v8i6.3139). 41,000+ people | Real starts, gaps and stops | How the illness was doing, unless linked | Ask |

**Biggest gap:** trials of stopping are small and sit with separate owners. Nobody has joined them up, so we can't say who can safely stop.

## 8. Missed follow-up

| | Dataset | It can show | It can't show | Get it |
| --- | --- | --- | --- | --- |
| 1 | [To-dos in discharge letters](https://physionet.org/content/mimic-iii-clinical-action/). 718 letters | How to find the promised test in a letter | If anyone did it | Ask |
| 2 | [South African cervical screening](https://doi.org/10.1136/bmjopen-2026-124155). 8.5 million women | An abnormal result, the next test, and cancer | Why it was missed. Tests outside public labs | Ask |
| 3 | [UK family doctor records (CPRD)](https://doi.org/10.1093/ije/dyv098) | Tests and referrals over years | Who read the result | Ask |
| 4 | [mFOCUS](https://doi.org/10.1001/jama.2023.18755). 11,980 people | Which reminder works, by chance | Hospital results and scans. Sharing isn't stated | Ask |
| 5 | [US screening follow-up](https://doi.org/10.1158/1055-9965.EPI-26-0292). Ten systems | Follow-up within six months | It isn't public. Needs a partner inside | Ask |

**Biggest gap:** nothing open joins a result, who saw it, and what they did. A hospital partner has all three in its own system. This is the decision where a partner matters most.

## 9. Who is seen first

| | Dataset | It can show | It can't show | Get it |
| --- | --- | --- | --- | --- |
| 1 | [Chilean referrals](https://zenodo.org/records/4737751) | If a short Spanish referral fits a fast legal track, as marked by experts | How sick people were. What happened | Now |
| 2 | [Yale emergency visits](https://github.com/yaleemmlc/admissionprediction) | The nurse's urgency level, and admission | Clinic referrals | Now, but it has no licence |
| 3 | [Ontario eConsult](https://doi.org/10.2196/32101). 26,121 questions in a year | When written advice replaced a visit | What later happened to the patient | Ask |
| 4 | [Chilean waiting lists](https://doi.org/10.1186/s12889-019-6526-6). 987,497 people | Deaths while waiting | The letter itself | Ask |
| 5 | [Smart Triage](https://clinicaltrials.gov/study/NCT04304235). 18,693 children | If sorting on arrival speeds care | Adults. It isn't by chance | Ask |

**Biggest gap:** an English referral letter, the specialist's choice, and what they found at the visit. Ontario's eConsult program may be the nearest partner.

## 10. Organ offers

| | Dataset | It can show | It can't show | Get it |
| --- | --- | --- | --- | --- |
| 1 | [US transplant registry](https://www.srtr.org/requesting-srtr-data/data-requests/). 7.6 million kidney offers in four years | Each offer, yes or no, and what came next | The thinking behind a no | Ask |
| 2 | [US kidney offer file](https://doi.org/10.1001/jamanetworkopen.2019.10312). 280,041 people | The order of offers | Kidneys nobody took | Ask |
| 3 | [UK Transplant Registry](https://doi.org/10.1097/TP.0000000000004467) | The reason for a no, then both the patient and the kidney | Needs a UK transplant unit | Ask |
| 4 | [ORCHID](https://physionet.org/content/orchid/). 133,101 donor referrals | Which organs were recovered and used | Offers, and anyone who received one | Ask |
| 5 | [Eurotransplant rules in code](https://github.com/hansdeferrante/Eurotransplant_ETKidney_simulator) | How the next offer arrives, for a demo | Anything about real people. The data is made up | Now |

**Biggest gap:** the next offer. To say "wait", we must know what would have come. The US files can rebuild it. No Canadian offer file was found.

## How far to trust this

- Every dataset in the tables had its page or a paper about it opened, but no data file was opened. For most trials that was the paper or its summary, not a page saying how to get the files.
- 33 trials come from records that say they'll share patient files. That is a promise. Nobody has tested it.
- Few pages say if a product may be built from the data. Most rows say *check the terms*.
- Not searched well: China, India, the Middle East, Latin America outside Chile, and the company trial libraries.
- Papers and abstracts were found through PubMed.

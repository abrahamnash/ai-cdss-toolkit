# Is readmission likely enough after a COPD flare-up to arrange extra home support before discharge?

**A practice run on made-up people. It shows the parts work. It says nothing about real patients.**

Learned from 1,800 rows. Tested on 600 it had never seen. 2027-01-02.

| Measure | This tool | Compared with | |
| :--- | ---: | ---: | :--- |
| **Ranking**: ranks a person who had it above one who didn't | 0.89 | 0.76 | the best single fact (carbon dioxide) |
| **Honest chances**: gap between the chance it gives and what happened | 0.04 |  |  |
| **Worth using**: true finds per 100 people, after false alarms | 16.56 | 0.89 | acting on everyone, or no one |

| Gate | | Found |
| :--- | :---: | :--- |
| At least 100 people had the outcome? | ✅ | 154 did in this test set |
| Are its chances honest? | ✅ | Off by 3.9 points on average |
| Better than acting on everyone, or no one? | ✅ | 15.7 more true finds per 100 people (95% range 12.7 to 16.9) |
| Equally good in every group? | ✅ | A 0.89, B 0.88 |
| Can its reasons be trusted? | ✅ | Hiding its top two reasons moves the answer by 0.21, and two random facts by 0.14. The top reason survives a small nudge 93% of the time |

> It uses the readable model. The black box gains between -0.042 and -0.007. That isn't clearly more than 0.02, so keep the model people can read.

# Read this adult chest X-ray ahead of the queue for a possible collapsed lung or free air?

**A practice run on made-up people. It shows the parts work. It says nothing about real patients.**

Learned from 540 rows. Tested on 180 it had never seen. 2027-01-02.

| Measure | This tool | Compared with | |
| :--- | ---: | ---: | :--- |
| **Telling pictures apart**. Shown one picture with the finding and one without, it picks the right one 92 times in 100. A coin toss gets 50. | 92 in 100 | 53 in 100 | The brightest point alone |
| **Found**. Of every 100 pictures with the finding, it catches 94. | 94 in 100 |  |  |
| **Cleared**. Of every 100 normal pictures, it clears 59. The rest get a second look for nothing. | 59 in 100 |  |  |

| Test it must pass | | Found |
| :--- | :---: | :--- |
| At least 50 with the finding and 50 without? | ✅ | 87 with, 93 without |
| Misses no more than 10 in 100, give or take? | ✅ | Catches 94% (at least 90% with 95% confidence) |
| Are its chances honest? | ✅ | Off by 5.0 points on average |
| Does it look in the right place? | ✅ | In 55 of 60 pictures the part that mattered most was on the finding |
| Equally good in every group? | ✅ | A catches 95%, B catches 94% |


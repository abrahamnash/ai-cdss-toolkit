# Who goes to the operating room next?

**A practice run on made-up people. It shows the parts work. It says nothing about real patients.**

Learned from 1,440 rows. Tested on 480 it had never seen. 2027-01-02.

| Measure | This tool | Compared with | |
| :--- | ---: | ---: | :--- |
| **Harm left waiting**: added up over everyone not reached that day | 0.92 | 1.5 | longest wait first |
| **Reached**: people per day | 11.07 | 9.93 | longest wait first |
| **Overrun**: minutes past closing per day | 24.4 | 12.7 | longest wait first |

| Gate | | Found |
| :--- | :---: | :--- |
| At least 20 past days to test on? | ✅ | 30 days |
| Less harm than longest wait first? | ✅ | 0.58 less per day (95% range 0.46 to 0.74) |
| Are its time guesses honest? | ✅ | Planned for 60 in 100 cases to fit, and 64 did |
| No more overrun than now? | ✅ | 24 minutes a day, against 13 |
| Same chance for equal need in every group? | ✅ | A 69%, B 70%. Chance alone could give a gap of 8 points |

> Who set the harm scores matters more than the solver. Agree them in the open, and let people ask why they were passed over.
> The table has no `when` column, so people were held back at random. Add one to test on the newest.

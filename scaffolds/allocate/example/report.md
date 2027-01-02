# Who goes to the operating room next?

**A practice run on made-up people. It shows the parts work. It says nothing about real patients.**

Learned from 1,440 rows. Tested on 480 it had never seen. 2027-01-02.

| Measure | This tool | Compared with | |
| :--- | ---: | ---: | :--- |
| **Harm left waiting**. Each person not reached adds their harm score for that day, from 0 to 1 or more. This is the daily total. | 1.1 a day | 1.7 a day | Longest wait first |
| **People reached**. On a usual day, 10 people get their turn. | 10 a day | 9.3 a day | Longest wait first |
| **Running late**. On a usual day, the rooms run 23 minutes past closing, added together. | 23 minutes | 15 minutes | Longest wait first |

| Test it must pass | | Found |
| :--- | :---: | :--- |
| At least 20 past days to test on? | ✅ | 30 days |
| Less harm than longest wait first? | ✅ | 0.67 less per day (95% range 0.55 to 0.81) |
| Are its time guesses honest? | ✅ | Planned for 60 in 100 cases to fit, and 64 did |
| No more overrun than now? | ✅ | 23 minutes a day, against 15 |
| Same chance for equal need in every group? | ✅ | A 65%, B 64%. Chance alone could give a gap of 8 points |

> Who set the harm scores matters more than the solver. Agree them in the open, and let people ask why they were passed over.
> The table has no `when` column, so people were held back at random. Add one to test on the newest.

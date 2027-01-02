# Use D-dimer, go straight to CT angiography, or do neither when a lung clot is possible?

**A practice run on made-up people. It shows the parts work. It says nothing about real patients.**

Learned from 2,400 rows. Tested on 400 it had never seen. 2027-01-02.

| Measure | This tool | Compared with | |
| :--- | ---: | ---: | :--- |
| **Tests per person**: how many it asks for | 1.11 | 3 | every test for everyone |
| **Good done**: right treatment, minus harm and the cost of testing, per 100 people | 21.17 | 14.06 | no tests |

| Gate | | Found |
| :--- | :---: | :--- |
| At least 100 people had the condition? | ✅ | 774 in the training set |
| At least as good as testing everyone for everything? | ✅ | +9.0 per 100 people (95% range +7.6 to +10.4) |
| Better than no tests at all? | ✅ | +7.1 per 100 people (95% range +5.1 to +9.3) |
| Does testing less miss many more people? | ✅ | It misses 7% of people with it. Every test for everyone misses 5% |

> The costs and harms in config.json decide this. Agree them with clinicians and patients first.

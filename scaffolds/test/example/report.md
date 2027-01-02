# Use D-dimer, go straight to CT angiography, or do neither when a lung clot is possible?

**A practice run on made-up people. It shows the parts work. It says nothing about real patients.**

Learned from 2,400 rows. Tested on 400 it had never seen. 2027-01-02.

| Measure | This tool | Compared with | |
| :--- | ---: | ---: | :--- |
| **Tests per person**. It asks for about 1.3 tests for each person. | 1.3 tests | 3.0 tests | Every test for everyone |
| **Good done**. For every 100 people, it does as much good as treating 19 sick people correctly, after taking away the harm of needless treatment and testing. | 19 per 100 | 15 per 100 | Every test for everyone |

| Test it must pass | | Found |
| :--- | :---: | :--- |
| At least 100 people had the condition? | ✅ | 677 in the training set |
| At least as good as testing everyone for everything? | ✅ | +4.3 per 100 people (95% range +3.6 to +4.8) |
| Better than no tests at all? | ✅ | +8.8 per 100 people (95% range +6.2 to +11.6) |
| Does testing less miss many more people? | ✅ | It misses 4% of people with it. Every test for everyone misses 3% |

> The costs and harms in config.json decide this. Agree them with clinicians and patients first.
> 5 safety rules outrank the model. Still without a source: 5.

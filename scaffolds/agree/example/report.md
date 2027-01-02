# Choose home dialysis or in-center hemodialysis for a patient starting dialysis?

**A practice run on made-up people. It shows the parts work. It says nothing about real patients.**

Learned from 5,400 rows. Tested on 180 it had never seen. 2027-01-02.

| Measure | This tool | Compared with | |
| :--- | ---: | ---: | :--- |
| **Knows the person**: guesses their next two choices right | 0.67 | 0.55 | assuming they are like most people |

| Gate | | Found |
| :--- | :---: | :--- |
| At least 50 people? | ✅ | 180 |
| Is asking better than assuming? | ✅ | 12 more right per 100 choices (95% range 6 to 18) |
| Do the option results come from trials? | ❌ | Not yet: the numbers in option_brings are made up |

> Test it with real patients sitting next to you. Ask whether the questions made sense, and whether the result felt like them.

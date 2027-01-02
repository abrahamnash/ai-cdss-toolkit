# Raise, hold or lower long-acting insulin from this week's home readings?

**A practice run on made-up people. It shows the parts work. It says nothing about real patients.**

Learned from 1,440 rows. Tested on 60 it had never seen. 2027-01-02.

| Measure | This tool | Compared with | |
| :--- | ---: | ---: | :--- |
| **Guessing the next reading**: how far off it is | 0.52 | 0.75 | assuming nothing changes |
| **Learning the person**: the same, when it ignores the person's own readings | 0.52 | 1.01 | what is typical |

| Gate | | Found |
| :--- | :---: | :--- |
| At least 50 people with three or more readings? | ✅ | 60 people |
| Better than assuming nothing changes? | ✅ | Closer by 0.23 (95% range 0.19 to 0.29) |
| Is its 90% range honest? | ✅ | 87% of readings fell inside it |

> Check every step in config.json with a pharmacist before anyone sees this.

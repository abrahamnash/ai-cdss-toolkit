# Raise, hold or lower long-acting insulin from this week's home readings?

**A practice run on made-up people. It shows the parts work. It says nothing about real patients.**

Learned from 1,440 rows. Tested on 60 it had never seen. 2027-01-02.

| Measure | This tool | Compared with | |
| :--- | ---: | ---: | :--- |
| **Guessing the next reading**. Its guess at the next fasting glucose is usually within 9.9 mg/dL of the real one. | 9.9 mg/dL | 14 mg/dL | Assuming nothing changes |
| **Learning the person**. It learns from each person's own readings. This shows what that adds over treating everyone as typical. | 9.9 mg/dL | 18 mg/dL | Using only what is typical |

| Test it must pass | | Found |
| :--- | :---: | :--- |
| At least 50 people with three or more readings? | ✅ | 60 people |
| Better than assuming nothing changes? | ✅ | Closer by 3.63 (95% range 2.58 to 4.59) |
| Is its 90% range honest? | ✅ | 89% of readings fell inside it |

> Check every step in config.json with a pharmacist before anyone sees this.
> 2 safety rules outrank the model. Still without a source: 2.

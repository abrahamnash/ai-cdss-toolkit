# Call the rapid response team for a ward patient whose risk score is rising?

**A practice run on made-up people. It shows the parts work. It says nothing about real patients.**

Learned from 17,662 rows. Tested on 140 it had never seen. 2027-01-02.

| Measure | This tool | Compared with | |
| :--- | ---: | ---: | :--- |
| **Caught in time**: share of events with an alarm in the 6 hours before | 1 | 0.79 | one limit on breathing rate, with as many false alarms |
| **Warning**: typical hours of warning | 3 |  |  |
| **False alarms**: per person per day | 0.2 |  |  |

| Gate | | Found |
| :--- | :---: | :--- |
| At least 30 events to test on? | ❌ | 29 |
| No more false alarms than staff agreed to bear? | ✅ | 0.20 per person per day. The limit is 0.25 |
| Catches more than one simple limit? | ✅ | 21 more per 100 events (95% range 7 to 34) |
| Is there time to act? | ✅ | 3 hours of warning, typically |
| Does every alarm have an owner? | ✅ | the bedside nurse (15 minutes) then the doctor on call (30 minutes) then the rapid response team |

> Of every 10 alarms, about 4 are real. Tell the staff that.

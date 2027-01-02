# Call the rapid response team for a ward patient whose risk score is rising?

**A practice run on made-up people. It shows the parts work. It says nothing about real patients.**

Learned from 17,662 rows. Tested on 140 it had never seen. 2027-01-02.

| Measure | This tool | Compared with | |
| :--- | ---: | ---: | :--- |
| **Caught in time**. Of every 100 people who had cardiac arrest or intensive care, it warned about 100 in the 6 hours before. | 100 in 100 | 79 in 100 | One limit on breathing rate, with as many false alarms |
| **Warning**. When it does warn, staff usually have about 6.0 hours to act. | 6.0 hours |  |  |
| **False alarms**. That is about 30 false alarms a day for every 100 people watched. | 0.3 a day |  |  |

| Test it must pass | | Found |
| :--- | :---: | :--- |
| At least 30 events to test on? | ❌ | 29 |
| No more false alarms than staff agreed to bear? | ❌ | 0.30 per person per day. The limit is 0.25 |
| Catches more than one simple limit? | ✅ | 21 more per 100 events (95% range 7 to 34) |
| Is there time to act? | ✅ | 6 hours of warning, typically |
| Does every alarm have an owner? | ✅ | the nurse in charge (15 minutes) then the doctor on call (15 minutes) then the rapid response team |

> At 40% or more, or on one of 6 dangerous readings, it calls the rapid response team at once, and never goes quiet. 338 of 5,813 readings here did that
> Of every 10 alarms, about 3 are real. Tell the staff that.
> The people it was tested on look like those it learned from.

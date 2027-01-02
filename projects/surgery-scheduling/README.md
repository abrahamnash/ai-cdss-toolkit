# Surgery scheduling

**Who goes to the operating room next, and what happens to everyone else when the plan changes?**

> **Plan only. Nothing is built yet.** Research only, never for patient care. No clinician has checked this page.

Emergencies arrive, operations run long, and planned patients get canceled. Today the order is often worked out by phone. A tool could keep a live list that shows each patient's safe limit, what moving them would cost others, and why. The surgeon and the team decide.

## The decisions

**The emergency queue**

| Decision | Choices | What it turns on | AI’s role |
| --- | --- | --- | --- |
| **Which emergency patient goes next when two need the only free operating room?** `genera-277` | Operate first on the patient closest to harm; Open a second room or call in another team; Hold one safely with antibiotics, drainage or blood and operate in turn; Transfer one patient | hours left before each patient's safe limit, blood pressure and signs of sepsis, bleeding or blocked blood supply, expected length of each operation, what can safely hold each patient, time to open another room | AI informs, the physician decides |
| **Interrupt the planned list for this emergency, or wait for the next free room?** `genera-278` | Use the next room that opens, moving a planned patient; Wait with set rechecks and a latest start time; Open an extra room | safe limit for the emergency, trend in vital signs, time until a room frees up, urgency of the planned patient who would be moved, whether that patient was canceled before, staff and equipment needed | AI informs, the physician decides |
| **Move a patient up the emergency surgery list because they are getting worse while waiting?** `genera-279` | Operate now; Move up and recheck within the hour; Keep the place and recheck at a set time; Return to the surgeon to rethink the plan | heart rate and blood pressure trend, lactate, pain that is spreading or worsening, urine output, hours waited against the safe limit, new imaging | AI informs, the physician decides |

**The waiting list**

| Decision | Choices | What it turns on | AI’s role |
| --- | --- | --- | --- |
| **Move a patient up the planned surgery waiting list because waiting has become riskier?** `genera-280` | Move up now; Same place with a set review date; Treat or support while waiting; Refer to a hospital with a shorter wait | diagnosis and agreed priority level, weeks waited, emergency visits while waiting, pain and lost function, cancer or organ at risk, other illnesses, missed contact because of language or distance | AI informs, the physician decides |
| **Who gets the first new date when several operations were canceled?** `genera-281` | Rebook by risk of delay, within a week when the condition is time-limited; Rebook by longest wait when risk is equal; Send to another hospital with space | safe limit for each condition, days since cancellation, number of earlier cancellations, tests or blood thinner plans that will expire, travel and home support, intensive care bed needed | AI informs, the physician decides |

**The day plan**

| Decision | Choices | What it turns on | AI’s role |
| --- | --- | --- | --- |
| **How long should the room be booked for this operation?** `genera-282` | Book the predicted time; Book extra time when the prediction is uncertain; Split a long case or add a second surgeon | planned procedure and likely extra steps, surgeon's own past times, body size, earlier surgery in the same area, anesthesia type, teaching case or not | AI recommends, the physician decides |
| **Which patient should go first on tomorrow's planned list?** `genera-283` | Child, diabetes or latex allergy early; Long or uncertain case first with a fixed backup plan; Resistant infection last when this is safe; Order by bed and equipment needs | diabetes or long fasting risk, child or person with dementia, latex allergy, resistant infection, same-day discharge planned, intensive care bed needed, chance the case runs long | AI informs, the physician decides |
| **Which planned operation should be canceled when the day is running late?** `genera-284` | Run late to finish; Move a case to another room or team; Cancel the patient with least harm from waiting and give a new date today | harm from waiting for each patient, earlier cancellations, hours already fasted, travel and support at home, expected length, staff hours and beds left | AI informs, the physician decides |

## What good practice already says

- Emergency operations can be sorted by how long each can safely wait. An international group updated its [timing scheme for emergency surgery](https://doi.org/10.1186/s13017-023-00499-3) in 2023.
- During COVID-19, hospitals scored planned operations by need, risk and resources, with a tool called [MeNTS](https://doi.org/10.1016/j.jamcollsurg.2020.04.011).
- In one [trial](https://doi.org/10.1001/jamasurg.2020.6361) of 683 patients, AI predicted how long each operation would take. The average wait to start fell from 49 to 16 minutes.

These were read as summaries.

## Where the gap is

Many companies sell tools that fill operating rooms. We found no trial of AI helping to choose which emergency patient goes first. That makes the emergency queue the most useful place to start, and the hardest to prove.

## Data

| Need | What exists |
| --- | --- |
| How long operations take | Operating room records such as [VitalDB](https://vitaldb.net/dataset/), 6,388 operations, free for any use |
| Who arrives, when, and what delay does to them | **None found that is open.** This needs a partner hospital |
| A safe place to test | A made-up hospital: invented patients, rooms and delays. It can show a schedule works, not that patients do better |

## Next steps

1. **Build the made-up hospital.** A day with 6 rooms, planned cases and random emergencies.
2. **Code the plain rule first:** closest to their safe limit goes next.
3. **Compare it with first come, first served,** counting minutes past the safe limit and planned patients canceled.
4. **Show the trade-off in words:** "Moving her up delays two planned patients. Neither passes a safe limit."
5. **Show it to a surgeon, an anesthetist and the person who runs the list.**

To start the code: `python -m cdss new genera-277 --folder surgery-queue-kit`.

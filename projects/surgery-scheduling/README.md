# Surgery scheduling

[← Our tools](../README.md)

**Who goes to the operating room next, and what happens to everyone else when the plan changes?**

> **Plan only. Nothing is built yet.** Research only. No clinician has reviewed it. Never use it for patient care.

Emergencies arrive, operations run long, and planned patients get canceled. Today the order is often worked out by phone. A tool could keep a live list that shows each patient's safe limit, what moving them would cost others, and why. The surgeon and the team decide.

## The decisions

Each link opens its choices and the facts that settle it.

**The emergency queue**

| Decision | How far AI should go |
| --- | --- |
| [Which emergency patient goes next when two need the only free operating room?](https://abrahamnash.github.io/clinical-decision-atlas/map/#genera-277) | ▲ AI informs, the clinician decides |
| [Interrupt the planned list for this emergency, or wait for the next free room?](https://abrahamnash.github.io/clinical-decision-atlas/map/#genera-278) | ▲ AI informs, the clinician decides |
| [Move a patient up the emergency surgery list because they are getting worse while waiting?](https://abrahamnash.github.io/clinical-decision-atlas/map/#genera-279) | ▲ AI informs, the clinician decides |

**The waiting list**

| Decision | How far AI should go |
| --- | --- |
| [Move a patient up the planned surgery waiting list because waiting has become riskier?](https://abrahamnash.github.io/clinical-decision-atlas/map/#genera-280) | ▲ AI informs, the clinician decides |
| [Who gets the first new date when several operations were canceled?](https://abrahamnash.github.io/clinical-decision-atlas/map/#genera-281) | ▲ AI informs, the clinician decides |

**The day plan**

| Decision | How far AI should go |
| --- | --- |
| [How long should the room be booked for this operation?](https://abrahamnash.github.io/clinical-decision-atlas/map/#genera-282) | ● AI recommends, the clinician decides |
| [Which patient should go first on tomorrow's planned list?](https://abrahamnash.github.io/clinical-decision-atlas/map/#genera-283) | ▲ AI informs, the clinician decides |
| [Which planned operation should be canceled when the day is running late?](https://abrahamnash.github.io/clinical-decision-atlas/map/#genera-284) | ▲ AI informs, the clinician decides |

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
| Who arrives, when, and what delay does to them | **None found that is open.** A hospital would have to share it |
| A safe place to test | A made-up hospital: made-up patients, rooms and delays. It can show a schedule works, not that patients do better |

## Next steps

1. **Build the made-up hospital.** A day with 6 rooms, planned cases and random emergencies.
2. **Code the plain rule first:** closest to their safe limit goes next.
3. **Compare it with first come, first served,** counting minutes past the safe limit and planned patients canceled.
4. **Show the trade-off in words:** "Moving her up delays two planned patients. Neither passes a safe limit."
5. **Show it to a surgeon, an anesthetist and the person who runs the list.**

To start the code: `python -m cdss new genera-277 --folder ../surgery-queue`.

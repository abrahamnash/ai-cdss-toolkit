# Where, and how fast?

**Build a simple rule that says who can safely go home, with a real service to receive them. Better ranking alone mostly changes flow, not health.**

| It worked | It didn't |
| --- | --- |
| [Sick young babies](https://doi.org/10.1016/S2214-109X(25)00243-8), six countries, 7,001 babies with **one single low-risk sign**: injections and syrup at home were no worse than hospital. Deaths 0.3%, against 0.7%. Not for babies with any other danger sign | [EPOCH](https://doi.org/10.1001/jama.2018.0948), 21 hospitals: a children's warning score did not cut deaths |
| [HOME-PE](https://doi.org/10.1093/eurheartj/ehab373), 1,970 people with lung clots: a checklist and a score were equally safe. Doctors overruled the checklist far less (3.4% against 28.5%) | [ICE-CUB2](https://doi.org/10.1001/jama.2017.13889): more intensive care for the very old, no fewer deaths at 6 months |
| [Canadian pneumonia pathway](https://doi.org/10.1001/jama.283.6.749): low-risk admissions 31%, against 49%, with the same health | |

## Steps for the kit

1. Danger signs first.
2. Stop rules and missing facts, before any number.
3. The risk of a **named** event by a **named** time.
4. Is it getting worse?
5. What does each place add, for this illness? [Intensive care](https://doi.org/10.1164/rccm.202106-1350OC) went with fewer deaths in failing lungs and **more** in sepsis, in old records.
6. Show the preferred place and the available place separately. [With three beds](https://doi.org/10.1093/jamia/ocad006), a good model does much less good.
7. The person decides, and overrules with a reason.
8. Book the follow-up.

**Check fairness by changing only the age, sex or ethnic group.** The UK liver score gave [people over 60 about twice the expected gain](https://doi.org/10.1016/S2666-7568(24)00044-8) of ages 25 to 49 at the same illness level.

**Code:** [patientflow](https://github.com/UCL-CORU/patientflow) for beds (MIT). [QuCAD](https://github.com/DIDSR/QuCAD) for queues (CC0, free to use).

**Real decisions that fit:** `emerge-094` (lung clot: home or admit, start here), `emerge-045` (pneumonia), `emerge-355` (someone who has waited for hours).

**Our engine today** said "Home", with a risk of under 1%, when a blood count was typed in the wrong unit. It also checks stop rules after the risk, and ignores how many beds there are. Fix these first.

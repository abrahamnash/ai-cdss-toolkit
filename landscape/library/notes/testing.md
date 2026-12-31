# Notes: testing (judging, honest doubt, updating, wording). 31 December 2026

**Most important finding.** Rule 4 is too strong. The trials suggest alerts work when the doctor can act at that moment, more than when they are urgent or loud. This compares across trials, so it is not proof. Three from one Yale group: kidney warning [failed](https://doi.org/10.1136/bmj.m4786), a risk number alone [failed](https://doi.org/10.1001/jamacardio.2022.2496) (38.9% v 39.3% bad outcomes), a tailored drug prompt with an order set [raised prescribing](https://doi.org/10.1016/j.jacc.2022.03.338) (26% v 19%; patient health not shown).

## The six rules: best evidence for, best against, suggested wording
**1. Start simple. Fair, keep.**
- For: [71-study review](https://doi.org/10.1016/j.jclinepi.2019.02.004): no gain from machine learning over ordinary regression in 145 fair comparisons; a gain appeared only in biased ones. Searched to 2017.
- Against: [heart trials review](https://doi.org/10.1038/s41746-026-02690-7): AI decision support cut deaths (risk ratio 0.84, 0.75 to 0.94), but not compared with simple scores. A [second review](https://doi.org/10.1093/ehjdh/ztag164) found 84% of such trials had bias concerns.

**2. Test with wrong advice. Fair, keep. Say it rests on written cases.**
- For: [227 physicians](https://doi.org/10.1038/s43856-026-02008-4): showing doubt did not reliably reduce following wrong advice. [101 radiologists](https://www.medrxiv.org/content/10.1101/2025.03.04.25323357.full.pdf): many followed wrong five-item lists.
- Against: [30 pharmacists](https://doi.org/10.2196/59946) looked longer at the real image when AI was unhelpful, so some do catch errors. No ward trial measured harm from wrong advice, as far as we found.

**3. Persuasive isn't correct. Headline fair; "plain words make doctors follow advice more" is too strong (one Seoul study of 63).**
- For: [320 lay people](https://arxiv.org/abs/2605.23867): AI-written reasons raised reliance, accuracy unchanged.
- Against: the 101-radiologist preprint: step-by-step reasons raised accuracy 12.2 points over no AI. [Antwerp](https://arxiv.org/abs/2309.17057): 83.8% v 33.8% understood a story v a SHAP chart (one of four questions; lay readers). Words can also help people be right.

**4. "Interrupt only when urgent and the next step is clear." TOO STRONG on "only when urgent".**
- For: kidney alerts pooled, [6 trials, 40,146 people](https://doi.org/10.1186/s12916-024-03639-x): deaths unchanged (1.02), more dialysis (1.14). [Wales](https://doi.org/10.1016/j.kint.2026.01.019): no effect, pop-up or quiet. [Drug interaction alerts](https://doi.org/10.1093/jamia/ocaf139): no fewer harms.
- Against: [BETTER CARE-HF](https://doi.org/10.1016/j.jacc.2023.02.005): not urgent, not blocking, 29.6% v 11.7%. [NYU](https://doi.org/10.1016/j.ijmedinf.2019.103956): pop-up 79.6% v quiet 74.2%, but 14 alerts a stay. [Quiet nudges](https://doi.org/10.1093/jamia/ocad083): 19 of 24 helped, only 1 of 18 studies at low risk of bias.
- Mixed: [statins, 82 cardiologists](https://doi.org/10.1001/jamacardio.2020.4730): neither pop-up nor quiet prompt clearly worked. [122 trials](https://doi.org/10.1136/bmj.m3216): one-click action +4.4 points; interrupting +3.2 (-0.4 to 6.7).
- "At two smaller hospitals more people died" is one subgroup; pooled trials show no rise in deaths. Say so beside it.
- Suggested: **"Prompt at the moment of decision, for few well-chosen patients, with the action one click away. Block the screen only if delay does harm. Never alert with a risk number alone."**

**5. "A finding must speed up the next step." Slightly too narrow.**
- For: [stroke trial](https://doi.org/10.1001/jamaneurol.2023.3206): 11.2 minutes faster, yet no clear gain in independence. Speed alone may not be enough either.
- Against: [England](https://doi.org/10.1016/j.landig.2025.100927): clot removal rose 2.3% to 4.6% at AI sites, 1.6% to 2.6% elsewhere. It changed who was treated. Not randomized; senior author works for the maker.
- Suggested: **"A finding must change what happens next: who is treated, how, or how soon."**

**6. "Check and adjust at every new hospital." Direction strong; our number is the worst case.**
- For: average fall [0.037](https://doi.org/10.1186/s12911-024-02830-7) in intensive care AI; median [11.1%](https://doi.org/10.1161/CIRCOUTCOMES.121.007858) in heart scores; [6%](https://doi.org/10.1007/s00330-022-08784-6) in X-ray AI. [Epic tools](https://doi.org/10.1007/s11606-026-10381-y) vary widely by site. Sepsis usefulness fell [0.381 to -0.164](https://doi.org/10.1038/s41746-025-01587-1).
- Against: [cardiac arrest scores](https://doi.org/10.1161/JAHA.119.017625) fell only 1.6%. [Half](https://doi.org/10.1161/CIRCOUTCOMES.121.008487) of one fall was patient mix. [ADNEX, 36 centres](https://arxiv.org/abs/2607.02321): already worth using almost everywhere. Adjusting on too little data [overfits](https://doi.org/10.1002/sim.7179); retraining after use can [harm](https://doi.org/10.7326/M23-0949).
- Suggested: **"Check at every new hospital. Adjust only if the check says so, and by the smallest change that works."**

## Is "adjust on about 500 local patients" supported? Only for common outcomes
- Established work counts events, not patients: [100 events and 100 non-events](https://doi.org/10.1016/j.jclinepi.2004.06.017), [ideally 200](https://doi.org/10.1002/sim.6787). These are for checking. Riley's 2024 guide says it does not cover updating. We found no agreed number for adjusting; [Riley 2026](https://doi.org/10.1186/s12874-026-02856-7) gives a method.
- Examples run from [522](https://arxiv.org/html/2504.15923v2) (common outcome) to [9,835](https://doi.org/10.1002/sim.9025) (1.8% have the event).
- Our own sum, not published: with 500 patients, the measured average risk could be off by 0.54 to 1.85 times if 2% have the event, 0.77 to 1.30 if 10%, 0.87 to 1.14 if 30%.
- Suggested: aim for 100+ local events to check, more for a full percentage curve. With fewer, shift only the average, and show the doubt.

## "No trial where a language model beat a good template": still true for health, but "few have looked" needs updating
- Two direct trials: [diet, 81 people](https://aclanthology.org/2025.inlg-main.44/) and [Woebot, 160](https://doi.org/10.2196/67365). Neither showed better health; both small. A [Salzburg study](https://arxiv.org/abs/2603.06330) (54 active users) rated AI messages more helpful (3.8 v 2.6 of 5); behaviour not shown.
- Against human-written leaflets: [vaccine chat](https://pmc.ncbi.nlm.nih.gov/articles/PMC13247808/) no better, and faded by 45 days; [bowel screening](https://arxiv.org/abs/2507.08211) about 5 to 6 points more intent for stool tests, not colonoscopy.
- Coming: NCT07883993 (scripted v AI pregnancy chat, 2,500), NCT07822828, NCT07410689. None found tests AI against template text explaining a prediction to clinicians.
- Checker: [Patras](https://arxiv.org/abs/2604.12543), a second model raised correct explanations from 77.8% to 95.2%, so about 1 in 20 still wrong. Authors judged it themselves.

## Contradictions
- Sepsis alerts: [all study types](https://doi.org/10.1001/jamanetworkopen.2024.22823) deaths down (0.81); [randomized only](https://doi.org/10.1007/s11606-025-09569-5) unproven (0.84, 0.60 to 1.18). The randomized-only review searched to June 2024, so it predates our Saudi trial.
- Antwerp (stories are better) v Göttingen (good stories do not help decisions). Conformal "holds under shift" ([Utah](https://doi.org/10.64898/2026.05.12.26353057)) v "breaks" (Heidelberg). Resetting locally fixes it.

## Found nothing, refused, not checked
- No randomized test of conformal sets with clinicians found. Helped in [non-medical tasks](https://arxiv.org/abs/2401.13744), but can [widen group gaps](https://arxiv.org/abs/2410.01888).
- Vanderbilt statin trial NCT06456658 (3,332; pop-up v quiet v none) is finished; no results found. Copenhagen NCT07402668 (246 doctors; percentage v yes/no) finished; no results found.
- GitHub pages were rate limited: repo licences not checked. nature.com sepsis page and medicalxpress refused. "Full" numbers came from targeted passages or a page-reading tool, not cover-to-cover reading.

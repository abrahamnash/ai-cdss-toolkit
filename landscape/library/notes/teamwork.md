# Teamwork: notes behind the picks

## The most important finding
Keeping the doctor's and the AI's answers apart, and calling a second doctor only when they disagree, beat showing doctors AI advice in all 10 datasets tested ([Berger 2026](https://arxiv.org/abs/2603.29866)). But when the AI was wrong it did 11.9 points **worse**. Better on average and safer when wrong are two different goals. Report both.

## Answers to the key questions
**Simplest honest way to combine opinions.** Collect them separately, then count votes or take a plain average.
- Family doctors: plain counting beat confidence and seniority in all five settings ([Blanchard 2024](https://doi.org/10.1177/0272989X241241001)).
- But in groups of four or fewer medical students, the most confident person did best ([Kämmer 2017](https://doi.org/10.1177/0272989X17696998)). So confidence weights are unsettled for small groups.
- Pooling beats the best doctor only when skills are similar ([Kurvers 2016](https://doi.org/10.1073/pnas.1601827113)). If most people share a mistake, voting makes it worse.
- Nine Human Dx users: 85.6% against 62.5% alone ([Barnett 2019](https://doi.org/10.1001/jamanetworkopen.2019.0096)). An author held shares in Human Dx.

**What does swarm add?** Not much that has been proven.
- First study, Table 1: swarm 84%, plain average 80%, majority 80%, single doctor 76%. That is 42 against 40 of 50 X-rays, in each of two sessions.
- Ranking score: 0.868 against 0.853 for the plain average, not marked as a real difference. Accuracy was marked as different only after both sessions, on the same 50 X-rays, were added together.
- The company's "33% fewer errors" fits 24% falling to 16%, against a single average doctor. Against the free plain average it would be 20% (our arithmetic; the company does not say what it compared with).
- A second hospital's test (36 knees) leaned towards swarm but was too small, and the software was a gift.
- No study found compares swarm with a proper confidence-weighted average, or with doctors simply looking twice.
- The best controlled idea nearby is anonymous sharing: +5.0 points, against +2.5 for rethinking alone ([Centola 2023](https://doi.org/10.1073/pnas.2108290120)).

**Is "test with wrong advice on purpose" supported?** Yes, with four changes.
1. Also test with **right** advice that doctors may reject. In head CT, that mistake cost more ([Gaube 2026](https://doi.org/10.1016/j.landig.2026.101050)).
2. Report right and wrong cases separately. The Lahore nudge trial did not, in what we could read.
3. Use enough wrong cases. Two per doctor was too few in the Berlin sepsis trial.
4. Count how often someone who was right alone is made wrong by the tool.
- More support: US pharmacists were 26.1% correct with wrong AI advice and 80.2% with right advice ([Surdilla 2026](https://doi.org/10.1093/ajhp/zxag259)).
- A fair objection: wrong advice can still prompt a useful test, so score the final action too ([Sivaraman 2025](https://arxiv.org/abs/2504.07423)).
- Everything here is planted in tests. We found no study that plants wrong advice in live care, and do not suggest it.

**Do explanations ever help reject wrong advice?** Sometimes, and never yet shown in real care.
- Yes: Romanian nurses followed wrong alerts 25.5% against 37.8%, but the reasons came with a confidence line (already in our library).
- Yes: the public solving hard mazes, where the reason was quick to check ([Vasconcelos 2023](https://arxiv.org/abs/2212.06823)).
- Partly: experienced primary care doctors were not misled by language model reasons, but the public was ([Xu 2026](https://doi.org/10.1038/s41591-026-04553-w), in our library).
- No: Chinese medical students did worse with reasons when the AI was wrong. Neurosurgeons gained nothing extra ([Jin 2024](https://doi.org/10.1016/j.artmed.2023.102751)).
- Pattern worth testing: reasons may help when they are quick to check **and** people later learn the truth.

## Contradictions
- **Who goes first?** "Own view first" is common advice. Italian readers did better AI first ([Cabitza 2023](https://doi.org/10.1016/j.artmed.2023.102506)). Stanford found no clear difference. Xu warns AI first may anchor doctors.
- **Skill loss.** Poland: 28.4% to 22.4%. Norway: no clear loss. One author, Mori, is on both. They measured different things.
- **Human plus AI.** The 2026 update (420 papers) still finds teams below the better partner. Berger says the studies never let people learn.
- **TREWS.** Better survival was seen in patients whose alert was confirmed quickly, not in a randomized trial. The sharpest critics own a rival company.
- **Hand-over message.** Showing the AI's guess on cases it handed over misled people when it was wrong (animal photos, not medicine).

## Searched and found nothing, or not checked
- No randomized trial of lists of likely answers (conformal sets) shown to doctors. The public trials helped on average, unevenly by group. A 2026 "clinical evaluation" tested reports, not doctors.
- No trial comparing separate votes before a tumour board with discussion alone. No live trial of learning to defer.
- No study of pooling several doctors on dose, or on where and how fast to send a patient.
- Navajas was not searched. Halabi's present post was not confirmed. FDA clearance of TREWS (May 2026) was read on a news site only.
- Refused or failed: one Nature page (read through PubMed instead) and one news page.
- "Full" means I read the text or its key passages. "Summary" includes papers seen as extracts of the full text. No code was run.

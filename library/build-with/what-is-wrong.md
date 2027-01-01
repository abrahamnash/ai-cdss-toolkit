# What is wrong?

**Build a tool that adds facts one at a time, can say "none of these", and names the one test that would change the plan.** Nobody we found has shown that an AI which names the disease clearly improves patients' health.

| It helped, or came close | It didn't |
| --- | --- |
| [e-POCT](https://doi.org/10.1371/journal.pmed.1002411), Tanzania: fever steps and quick tests. 2.3% of children not better by day 7, against 4.1% with an older tablet guide. Built to show "no worse" | [DDx-BRO](https://doi.org/10.1016/S2589-7500(24)00250-4), Switzerland: 18% had signs of a poor diagnosis with the list, and 18% without |
| [PROSPECT](https://doi.org/10.1371/journal.pmed.1003752), Malawi: TB treatment began after 1 day, against 11. Only 20 people in those two groups were treated | [STADIA](https://doi.org/10.1111/jcpp.14090), England: 11% of children diagnosed, against 12% |
| [AIR score](https://doi.org/10.1002/bjs.10637), Sweden: in low-risk people, needless appendix operations were 1.6%, against 3.2%. Before and after | Nothing clear from language models yet |

## Steps for the kit

1. The doctor lists their own ideas first.
2. Is this the kind of person it was tested on?
3. Set the local starting chance.
4. Add facts one at a time, each with a visible push.
5. **Always offer "something not on this list".** A list without the true answer gave [43% right, against 49% with no list](https://doi.org/10.1111/medu.14596). The gap may be chance.
6. Act, show several answers, or pass to a person: [StratCP](https://doi.org/10.64898/2026.02.23.26346927) was wrong in 4.6% of the brain tumour slides it acted on, where the usual method was wrong in 9.6%. The limit was 5%. Past data, not yet peer reviewed.
7. Name the one test that would change the plan, and do it the same day.
8. Attach the care. In [Canada](https://doi.org/10.1056/NEJMoa2401389), finding hidden lung disease paid off when specialists then treated it.

**Real decisions that fit:** `infect-048` (bacterial, viral or neither), `emerge-018` (vertigo: ear or stroke), `emerge-002` (breathlessness).

**Data:** [children's appendicitis, two German hospitals](https://github.com/i6092467/pediatric-appendicitis-ml-ext). No licence found, so ask first. [Phenopacket Store](https://github.com/monarch-initiative/phenopacket-store): published rare cases, BSD-3-Clause.

**Our engine today** assumes one disease only, stops if a single fact is blank, and treats a dangerous miss like a mild one. Fix these first.

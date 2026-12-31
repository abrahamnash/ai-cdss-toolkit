# Job A: the methods search

## Paste this into a new chat

> Read `handoffs/README.md` and `handoffs/A-methods.md` in the private repo `abrahamnash/ai-cdss-toolkit`, then `landscape/README.md`. Do stage 1 only, show me the result, and wait for my go-ahead before stage 2. Be critical, keep it plain, and don't build anything new until stage 4.

## What we already have

`landscape/` lists 1,294 open code projects and 1,311 running studies, sorted by keyword and mostly not read. It showed three things:

- Only 2% of the projects mention all three layers: predict, explain, put into words.
- 58% have no licence.
- Most help doctors see something. Most decisions are about choosing something.

**Don't repeat that search.** This job reads, tests and chooses.

## Stages

1. **Test the ten shapes.** Take 100 random Atlas decisions, sort each into a shape twice, and count the disagreements. *Done when* the list is settled.
2. **Find the candidates, layer by layer.** Fill the grid below. For each layer, find about 25 works: the best-known, the newest, and at least half from outside the usual groups. Tag each with the shapes it serves. Record what it needs, what it was tested on, its licence, and how it could be wrong.
3. **Read the best few per layer in full, and run their code** on public or made-up data. *Drop any* whose main result can't be repeated.
4. **Write one recipe per shape.** Each gives the simple baseline, the better method, the explanation, the doubt, the wording check and the stop rule, with code that runs on made-up patients.
5. **Prove one recipe on real data.** Suggested: early warning in intensive care, because two public databases allow a true outside test.

*Stop and rethink if,* after stage 3, fewer than five shapes have a method that works outside the hospital it came from. That would be an important finding in itself.

## The grid to fill

| | Best-known | Newest | From elsewhere | Open code we ran | Verdict |
| --- | --- | --- | --- | --- | --- |
| **1. Base** | | | | | |
| **2. Explanation** | | | | | |
| **3. Language** | | | | | |
| **Screens** | | | | | |
| **All layers together** | SurvXAI, TRIAGE, ALEX (in `landscape/`) | | | | |

Keep one grid per layer, then one page that shows how the winners fit together. Works that join all the layers matter most, because almost nobody does it.

## Where to start looking

**People and groups. These are seeds, not the answer.** Check each one's current work, and follow their students and co-authors.

- **Cambridge, van der Schaar:** risk models built automatically, treatment effects over time, synthetic data, explanations. Four of the group's libraries are already in `landscape/`.
- **Cambridge, Liò, Jamnik and Weller:** models that reason through ideas people recognize, and models that join several kinds of data.
- **Models simple enough to read:** Rudin at Duke, and Caruana at Microsoft.
- **Which treatment for whom:** Susan Athey and Stefan Wager at Stanford, and Uri Shalit at the Technion.
- **Do doctors use it well?** Suchi Saria at Johns Hopkins, Marzyeh Ghassemi at MIT, and studies of doctors following wrong advice.
- **Putting explanations into words:** start with the closest works in `landscape/README.md`, then search for language models paired with explanation methods, and for checkers that catch invented reasons.
- **Screens:** CDS Hooks and SMART on FHIR, studies of alert fatigue (staff ignoring warnings because there are too many), listening assistants in clinics, and design studies on phones, wearables and glasses.
- **Judging prediction models:** Richard Riley, Gary Collins, Ewout Steyerberg and Ben Van Calster. Use their checklists, TRIPOD+AI and PROBAST+AI.

The names above come from general knowledge and were not looked up for this note. Check them first.

**Search by problem too:** each shape's plain question, plus "external validation", "decision curve", "conformal", "treatment effect", "prospective" and "randomized". Include work from Africa, Asia and Latin America, where the setting often differs most.

## Questions to answer, not assume

- Does the explanation help doctors decide better, or only trust more?
- Does the language model add anything over a well-written template?
- When does a complex model truly beat a simple score?

## Waiting on Abraham

- Apply for PhysioNet access. Stage 5 needs it, and it takes time.
- Name two or three clinicians who could read examples.

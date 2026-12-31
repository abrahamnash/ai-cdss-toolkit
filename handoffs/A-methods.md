# Job A: the methods search

## Paste this into a new chat, once you approve stage 3

> Read `handoffs/README.md`, `handoffs/A-methods.md` and `landscape/library/README.md` in the private repo `abrahamnash/ai-cdss-toolkit`. Stage 2 is finished and I approve stage 3. Do it as written in `landscape/library/STAGE3.md`, and report to me after number 4. Be critical and keep it plain.

## What we already have

`landscape/` lists 1,294 open code projects and 1,311 running studies, sorted by keyword and mostly not read. It showed three things:

- Only 2% of the projects mention all three layers: predict, explain, put into words.
- 58% have no licence.
- Most help doctors see something. Most decisions are about choosing something.

**Don't repeat that search.** This job reads, tests and chooses.

## Stages

1. **Test the shapes.** Done on 31 December 2026. See [`README.md`](README.md): four actions cover about nine in ten decisions, and the rest of the old list are ingredients.
2. **Find the candidates, layer by layer.** Done on 31 December 2026: 344 works, with picks, a map of 383 people and a list of places searched, in [`landscape/library/`](../landscape/library/README.md). A skeptical review changed several picks and softened the rules: see [`REVIEW.md`](../landscape/library/REVIEW.md).
3. **Next, once Abraham says go.** The plan is in [`STAGE3.md`](../landscape/library/STAGE3.md). **Read the best few per layer in full, and run their code** on public or made-up data. *Drop any* whose main result can't be repeated.
4. **Write one recipe per action:** choose a treatment, how much, which test, and where or how fast. Each gives the simple baseline, the better method, the explanation, the doubt, the wording check and the stop rule, with code that runs on made-up patients.
5. **Prove one recipe on real data.** Suggested: early warning in intensive care, because two public databases allow a true outside test.

*Stop and rethink if,* after stage 3, fewer than two of the four actions have a method that works outside the hospital it came from. That would be an important finding in itself.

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

**Search by problem too:** each action's plain question, plus "external validation", "decision curve", "conformal", "treatment effect", "prospective" and "randomized". Include work from Africa, Asia and Latin America, where the setting often differs most.

## Questions to answer, not assume

- Does the explanation help doctors decide better, or only trust more?
- Does the language model add anything over a well-written template?
- When does a complex model truly beat a simple score?

## Waiting on Abraham

- **Apply for PhysioNet access now.** Stage 5 can't start without it. See the steps in [`B-data.md`](B-data.md).
- Name two or three clinicians who could read examples.

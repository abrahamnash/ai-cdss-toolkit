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
2. **Find the candidates.** For each shape, find about ten works: the best-known, the newest, and at least three from outside the usual groups. Record what each needs, what it was tested on, its licence, and how it could be wrong.
3. **Read the best three per shape in full, and run their code** on public or made-up data. *Drop any* whose main result can't be repeated.
4. **Write one recipe per shape.** Each gives the simple baseline, the better method, the explanation, the doubt, the wording check and the stop rule, with code that runs on made-up patients.
5. **Prove one recipe on real data.** Suggested: early warning in intensive care, because two public databases allow a true outside test.

*Stop and rethink if,* after stage 3, fewer than five shapes have a method that works outside the hospital it came from. That would be an important finding in itself.

## Where to start looking

**People and groups. These are seeds, not the answer.** Check each one's current work, and follow their students and co-authors.

- **Cambridge, van der Schaar:** risk models built automatically, treatment effects over time, synthetic data, explanations. Four of the group's libraries are already in `landscape/`.
- **Cambridge, Liò, Jamnik and Weller:** models that reason through ideas people recognize, and models that join several kinds of data.
- **Models simple enough to read:** Rudin at Duke, and Caruana at Microsoft.
- **Which treatment for whom:** Susan Athey and Stefan Wager at Stanford, and Uri Shalit at the Technion.
- **Do doctors use it well?** Suchi Saria at Johns Hopkins, Marzyeh Ghassemi at MIT, and studies of doctors following wrong advice.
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

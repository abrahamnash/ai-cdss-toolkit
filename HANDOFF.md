# Pick up the work

Last updated 2 January 2027.

| Part | Where it stands | Next |
| :--- | :--- | :--- |
| [`scaffolds/`](scaffolds/README.md) | Eleven, all working. Five met real public data: one passed its gates, four turned themselves down | Open data for allocate, chase, agree, time, read and check. Put a stronger engine in one and see if it wins |
| [`prompts/BUILD.md`](prompts/BUILD.md) | Tested once, cold, by an AI. It built a tool and rightly called it not ready. Its main faults are fixed | Test it on a decision of a different kind, and with a clinician |
| [`library/labs/`](library/labs/README.md) | 1,104 projects from 66 labs, sorted by computer. **None run** | Run the [49 picks](library/labs/picks.csv) |
| [`library/`](library/README.md) | About 3,200 papers, 2,200 code projects, 353 systems | Computer science conferences |
| [`matches/`](matches/README.md) | Every problem in the Atlas | Search words for the 679 new problems |
| [`open-data/`](open-data/README.md) | 7,325 datasets listed, 77 of the best 244 checked | Check the rest |
| [`explore/`](explore/) | The moving page, now on the eleven kinds | |
| [`configurations/`](examples/teaching-kit/README.md) | One teaching kit | Leave it. Scaffolds replaced it |

## After you change something

| You changed | Run |
| :--- | :--- |
| The Atlas | `python scripts/update_starter.py ../clinical-decision-atlas`, then `explore/build.py` and `matches/build.py` with the same path |
| A scaffold | `python -m scaffolds.showcase`, `python -m scaffolds.real.run`, `python -m scaffolds.docs` |
| The labs | `python library/labs/build.py` |
| The menu on every page | `python scripts/nav.py ../clinical-decision-atlas`, then rebuild the pages made from templates |
| Anything | `python -m pytest` |

## Waiting for a person

- **Clinicians** to try the scaffolds and say what is wrong. None has yet.
- **Which language model** may be used, and on whose account?
- **MIMIC-IV access,** a large set of anonymous US hospital records. It needs a short course and a signature.

## Rules to keep

- No patient data here, and no real person on any page, not even one row. Totals only.
- No doses, and no copied guideline text.
- Everything here is public. Check for contact details, private notes and file paths before each push.
- Nothing about one disease. Each finished tool gets its own repo.
- An AI check is never called a clinician's review.

The thinking is in [`docs/design.md`](docs/design.md), and the first plans in [`docs/plans/`](docs/plans/README.md).

# For whoever continues the work

Last updated 2 January 2027. Version 0.6. Visitors want the [README](README.md). The whole site, its look and its aims are in the [Atlas handover](https://github.com/abrahamnash/clinical-decision-atlas/blob/main/HANDOFF.md).

## Do next

| Part | Where it stands | Next |
| :--- | :--- | :--- |
| [The eleven tools](scaffolds/README.md) | All run. Five met real public data, and one passed its tests | Open data for the other six. A stronger engine in one |
| [Nine prototypes](prototypes/README.md) | Working screens on made-up people, with 57 tests | A clinician to check each one. Then real records |
| [By clinical task](library/by-task/README.md) | The research, code and data behind each tool | Fill the gaps each page lists |
| [The one prompt](prompts/BUILD.md) | Run once, by an AI. It built a tool and rightly called it not ready | Run it on a different kind of decision, and with a clinician |
| [The labs](library/labs/README.md) | 1,104 projects listed. None run | Run the [picks](library/labs/picks.csv) |
| [Existing tools and studies](matches/README.md) | Every problem in the Atlas | Search words for the 679 newest problems |
| [Datasets](open-data/README.md) | 22,834 listed, 77 looked up at the source | Look up the rest of the short list |

## After a change

| You changed | Run |
| :--- | :--- |
| The Atlas | `python scripts/update_starter.py ../clinical-decision-atlas`, then `explore/build.py` and `matches/build.py` with the same path |
| A scaffold | `python -m scaffolds.showcase`, `python -m scaffolds.real.run`, `python -m scaffolds.docs` |
| The labs | `python library/labs/build.py` |
| The studies by specialty | `python library/landscape/scripts/build.py` |
| The shared look | `python scripts/brand.py ../clinical-decision-atlas`, then rebuild the pages made from templates |
| A prototype, or the shared look | `python prototypes/build.py` |
| The picture in the README | `python scripts/build_hero.py` |
| Anything | `python -m pytest` |

## Rules to keep

- No patient data, and no real person on any page, not even one row. Totals only.
- No doses, and no copied guideline text.
- Everything here is public. Check for contact details, private notes and file paths before each push.
- Nothing about one disease. Each finished tool has its own repo.
- An AI check is never called a clinician's review.

Why it is built this way: [`docs/design.md`](docs/design.md). What the first plans were: [`docs/plans/`](docs/plans/README.md).

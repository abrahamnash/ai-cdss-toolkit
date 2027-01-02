# The labs

**[Open the map](https://abrahamnash.github.io/ai-cdss-toolkit/library/labs/)**: open code from 66 leading medical AI labs and communities, sorted by clinical task: risk, diagnosis, treatment, dose and more.

| File | Holds |
| :--- | :--- |
| [`labs.csv`](labs.csv) | Each lab, who leads it, and how many projects fit each [scaffold](../../scaffolds/README.md) |
| [`projects.csv`](projects.csv) | 1,104 projects, with licence, last change and technique |
| [`picks.csv`](picks.csv) | The ones to try first inside each scaffold, and why |
| [`other_fields.csv`](other_fields.csv) | 68 tools from airlines, banking, robotics, weather and law |

It starts with the van der Schaar lab, Pietro Liò's group, and the Cambridge Centre for AI in Medicine, then MIT, Stanford, Harvard, Oxford, Imperial, UCL, ETH Zurich, Toronto, Mila, Heidelberg, Singapore, Hong Kong, Shanghai, Seoul and more.

## What stands out

- **The labs build for reading.** More than half of the projects can help with scans, slides or notes.
- **Almost nobody builds for the rest of the day.** We found 2 projects for choosing the next test, and none for chasing lost results.
- **From Cambridge:** models that reason through ideas a doctor can name, treatment effects over time, and made-up patients for safe practice.
- **One in four has no licence.** You can read it, and you can't build on it until you ask.

## How sure are we?

Collected from GitHub on 2 January 2027. A computer sorted the projects from their names and descriptions, so some sit in the wrong place. We ran none of them. "Liò group and alumni" uses the personal pages of current and former members, and not everything there was made in his group. To refresh it, run the files in [`scripts/`](scripts/), then `python library/labs/build.py`.

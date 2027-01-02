# The labs

[← The library](../README.md)

**1,104 open projects from 66 leading medical AI labs and communities, sorted by clinical task.** [Search them on the web](https://abrahamnash.github.io/ai-cdss-toolkit/library/labs/), or open a file here.

| File | Holds |
| :--- | :--- |
| [`picks.csv`](picks.csv) | **Start here.** The projects to try first for each task, and why |
| [`projects.csv`](projects.csv) | All 1,104, with a link, licence, last change and technique |
| [`labs.csv`](labs.csv) | Each lab, who leads it, and how many projects fit each task |
| [`other_fields.csv`](other_fields.csv) | 68 tools from airlines, banking, robotics, weather and law |

The labs include Cambridge, MIT, Stanford, Harvard, Oxford, Imperial, UCL, ETH Zurich, Toronto, Mila, Heidelberg, Singapore, Hong Kong, Shanghai and Seoul.

## What stands out

- **The labs build for reading.** More than half of the projects help with scans, slides or notes.
- **Almost nobody builds for the rest of the day.** We found 2 projects for choosing the next test, and none for finding lost results.
- **One in four has no licence.** You can read it, and you can't build on it until you ask.

What we use, and what is only worth adding, is on [each task's page](../by-task/README.md).

## How far to trust it

Collected from GitHub on 2 January 2027. A computer sorted the projects from their names and descriptions, so some sit in the wrong place. **We ran none of them.** "Liò group and alumni" comes from members' own pages, and not everything there was made in the group.

**To add a lab,** put its GitHub name in [`scripts/labs.txt`](scripts/labs.txt), run the scripts in that folder, then `python library/labs/build.py`. To add one project, one row in [`sources.csv`](../by-task/sources.csv) is enough.

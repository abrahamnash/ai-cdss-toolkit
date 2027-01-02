# Existing tools and studies

[← Toolkit](../README.md)

**For each of the 2,785 clinical problems in the [Atlas](https://github.com/abrahamnash/clinical-decision-atlas), what already exists.** [Search it on the web](https://abrahamnash.github.io/ai-cdss-toolkit/matches/).

| We found | Problems | Decisions in them |
| --- | ---: | ---: |
| AI studies | 849 | 5,992 |
| Open data | 753 | 5,294 |
| Running studies | 741 | 5,413 |
| Data free for any use, products included | 332 | 2,486 |
| Data from treatment trials | 260 | 2,233 |
| Open code | 209 | 1,839 |
| AI tools, including FDA-authorized products | 134 | 1,392 |
| **Nothing found yet** | **1,655** | **5,403** |

679 of these problems are new and have no search words yet, so only their names were searched.

## How far to trust it

A computer matched names for the same condition, using words an AI chose. Some matches are wrong and some are missed. A match doesn't mean a tool or dataset fits that exact decision. No clinician has checked it.

**To fix a bad match,** change its search words in [`words.csv`](words.csv), then run `python matches/build.py path/to/clinical-decision-atlas`. The results are in [`matches.csv`](matches.csv), one row for each problem.

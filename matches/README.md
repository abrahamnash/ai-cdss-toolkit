# What exists for each decision

The [Clinical Decision Atlas](https://github.com/abrahamnash/clinical-decision-atlas) has 12,810 decisions in 2,785 clinical problems. This folder matches each problem to what already exists for it.

**[Open the page](https://abrahamnash.github.io/ai-cdss-toolkit/matches/)**, or download the repo and open `index.html`. Nothing to install.

| We found | Problems | Decisions in them |
| --- | ---: | ---: |
| AI studies | 849 | 5,992 |
| Open data | 753 | 5,294 |
| Hospitals studying it | 741 | 5,413 |
| Data marked free for any use, products included | 332 | 2,486 |
| Data from treatment trials | 260 | 2,233 |
| Open code | 209 | 1,839 |
| AI tools, including US authorized products | 134 | 1,392 |
| **Nothing found yet** | **1,655** | **5,403** |

679 of these problems are new and have no search words yet, so only their names were searched. Expect more matches once words are added.

## How far to trust it

Matches come from searching names for the same condition, using the words in [`words.csv`](words.csv), which an AI chose. Some matches are wrong and some are missed. A match doesn't mean a tool or dataset fits that exact decision. No clinician has checked it.

## Files

| File | Holds |
| --- | --- |
| [`matches.csv`](matches.csv) | One row for each problem, with counts |
| `matches.js` | The full matches, for the page |
| [`words.csv`](words.csv) | The search words for each problem. **Fix these to fix a bad match** |
| [`build.py`](build.py) | Makes the other files again: `python matches/build.py path/to/clinical-decision-atlas` |

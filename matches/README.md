# What exists for each decision

The [Clinical Decision Atlas](https://github.com/abrahamnash/clinical-decision-atlas) has 10,720 decisions in 2,106 clinical problems. This folder matches each problem to what already exists for it.

**[Open the page](https://abrahamnash.github.io/ai-cdss-toolkit/matches/)**, or download the repo and open `index.html`. Nothing to install.

| We found | Problems | Decisions in them |
| --- | ---: | ---: |
| AI studies | 831 | 5,571 |
| Open data | 737 | 4,890 |
| Hospitals studying it | 728 | 5,025 |
| Data marked free for any use, products included | 326 | 2,311 |
| Data from treatment trials | 257 | 2,069 |
| Open code | 207 | 1,710 |
| AI tools, including US authorized products | 133 | 1,283 |
| **Nothing yet** | **1,006** | **3,849** |

## How far to trust it

Matches come from searching names for the same condition, using the words in [`words.csv`](words.csv), which an AI chose. Some matches are wrong and some are missed. A match doesn't mean a tool or dataset fits that exact decision. No clinician has checked it.

## Files

| File | Holds |
| --- | --- |
| [`matches.csv`](matches.csv) | One row for each problem, with counts |
| `matches.js` | The full matches, for the page |
| [`words.csv`](words.csv) | The search words for each problem. **Fix these to fix a bad match** |
| [`build.py`](build.py) | Makes the other files again: `python matches/build.py path/to/clinical-decision-atlas` |

# Brief for repairing a search file that failed its re-check

A fresh checker opened one row in ten of this file and found more than one in ten wrong. So **every other row must be compared with its source again and corrected.** You are not the person who wrote it. Assume mistakes are there.

Work from the top folder of this repo. Read `library/scripts/SEARCH-BRIEF.md` first, above all "Mistakes the first wave made". Its tools, ration and rules apply to you.

1. Read your file, `library/inbox/<number>.csv`. Skip rows whose link is already in any `library/inbox/checks-*.csv`, and `group` rows.
2. Open every other row's source again. Papers: put up to 20 PubMed ids in one `get_article_metadata` call (find ids by searching several DOIs joined with OR). Read the full text when the row rests on something the abstract doesn't say. Code: `repo.py` with several names at once.
3. Compare: year, who, every number in `evidence`, the true design behind `how_it_could_be_wrong`, `status`, any "readable" claim, `code` and `licence`, layer and decision. Correct the row in place. Delete a row only if its source doesn't exist or isn't about helping a decision.
4. Correct what is wrong. Don't restyle what is right.
5. Write the corrected file with a Python script that changes named cells, never by retyping the whole table. Then run `check_inbox.py`, ignoring its "we already have it, in library/systems.csv, code.csv, papers.csv or groups.csv" lines: those come from the merge.
6. Write `library/inbox/repair-<number>.csv` with columns `name,link,column,old_value,new_value,why`, one line per changed cell.

**Your last message, under 200 words:** rows compared, rows changed, how many were truly wrong rather than polished, the three changes that matter most to someone relying on this list, and what you couldn't open.

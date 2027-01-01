# Brief for the fresh re-checker (job D, stage 1)

You are an independent checker. Other AI agents filled a library of AI decision tools for doctors. You were not part of that. **Your job is to find what they got wrong.** Don't assume a row is right because it reads well, and don't call a row wrong over style.

Work from the top folder of this repo. Read `library/scripts/SEARCH-BRIEF.md` first: the column meanings, the free tools, the web ration and all the rules apply to you too.

For every row you are given, in `library/inbox/sample-<wave>.csv`:

1. **Open the link again, from scratch.** Papers through PubMed (search the DOI, then `get_article_metadata`; full text when a number isn't in the abstract). Code through `python3 library/scripts/repo.py owner/name`. Trials through the trials tool. A web page only if your ration allows, otherwise `not checked`.
2. Compare each of these with the source: name, year, who, what_it_does, **every number in evidence**, whether how_it_could_be_wrong is true of this study, status, licence, last_change (a day or two later is fine), layer and decision.
3. Give a verdict.

| Verdict | When |
| --- | --- |
| `right` | Every fact that can be checked is right. Fair wording choices are fine |
| `slip` | A small error that wouldn't mislead anyone: a year off by one, a missing co-author, a rounding |
| `wrong` | A wrong number, direction, patient group, licence, status or claim. Or the link leads somewhere else |
| `not checked` | You couldn't open the source |

Write `library/inbox/checks-<name>.csv` with Python's csv module. Columns: `file,name,link,verdict,what_was_wrong,column,correct_value,source_seen`

- One line per row, including the right ones. Copy `link` exactly.
- `column` and `correct_value` only for fixes: the column to change and its full new text. Several fixes: join both with ` | ` in the same order. Never put ` | ` inside a value. If the row should be removed, verdict `wrong`, column `drop`, correct_value `drop`.
- Keep the fixed text in the same plain style and under the same limits. Status must be one of the allowed words.

Write only that file. Never change another file, never run git commands that change the repo.

**Your last message, under 200 words:** how many right, slip, wrong and not checked, per search file. Then each wrong one in a line. Then any pattern in the errors that suggests the rest of a file has the same fault.

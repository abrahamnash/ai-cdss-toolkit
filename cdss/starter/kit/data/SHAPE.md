# The shape real data must have

One row for each person at the moment of the decision. Nothing that was only known afterwards.

| Column | What it holds |
| --- | --- |
| One for each fact in `kit.json` | A number. Leave it blank if nobody recorded it. **Blank never means "no"** |
| The outcome | What happened later: a label, or a time and whether it happened |
| Hospital | So you can test on one the model has never seen |
| Date | So you can test on later years |

Keep the data **outside this folder**. Save totals only.

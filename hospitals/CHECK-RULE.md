# How the 20 rows are checked

Written before the check was run.

1. The 40 rows are first filled from published papers and the public study register, not from the hospitals' own websites.
2. Twenty of the 40 are drawn at random by computer (Python, seed 20261231).
3. A separate AI reader, which did not fill the rows, compares each row with the hospital's own website, or its official parent body's website.
4. **Right:** the name and city match, at least one other fact is confirmed, and nothing in the row is contradicted.
   **Wrong:** something in the row is contradicted. A bed count more than 10% away from the website's current figure is wrong, even if it was true when the paper was written.
   **Could not be checked:** no official page could be opened, or the page says nothing about the facts. This is never counted as right.
5. Wrong facts are then corrected from the website, and the old value is kept in the check file.

This is an AI check. No clinician or hospital has reviewed it.

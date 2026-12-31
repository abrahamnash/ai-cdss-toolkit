# Handoffs: two searches, two new chats

Written 31 December 2026. Each file holds everything a new chat needs. Open a new chat, attach or link this repo, and paste the prompt at the top of the file.

| Job | File | Ends with |
| --- | --- | --- |
| **A. Methods:** papers and open code for AI decision support | [`A-methods.md`](A-methods.md) | About ten tested recipes in this repo |
| **B. Data:** open medical datasets | [`B-data.md`](B-data.md) | A new repo that says which dataset can serve which decision |

Run A first, or both at once in separate chats. They share only the decision IDs and the ten problem shapes below, so neither has to wait.

## The vision

> For any decision a clinician makes, look it up, see what evidence, data and methods exist, and build an honest support tool from tested parts.

The Clinical Decision Atlas lists 9,945 decisions. Nobody can build 9,945 tools one at a time. **The bet is that they come in about ten shapes**, and that one good recipe per shape would carry most of the work.

| Shape | Plain question | Example |
| --- | --- | --- |
| 1. Risk now | How likely is this condition? | Chest pain in the emergency room |
| 2. Risk over time | When might it happen? | Return of a cancer |
| 3. Early warning | Is this patient getting worse? | Sepsis on a ward |
| 4. Which treatment | Who does better with A than with B? | Choosing a blood thinner |
| 5. How much, how often | What dose, and when to change it? | Spacing out Gaucher infusions |
| 6. Which test next | Is another test worth it? | MRI after a normal X-ray |
| 7. See and measure | What is in this image, and how big? | Gaucher bone MRI |
| 8. Has it changed? | Is the change real, or measuring error? | Two scans a year apart |
| 9. Read the record | What do the notes say? | Finding a missed rare disease |
| 10. Weigh it together | How do scan, blood tests and story add up? | A Gaucher review visit |

This list is a guess. Job A's first task is to test it on 100 random Atlas decisions. *Change it if* more than 15 don't fit.

## What every recipe must contain

1. **A sound base.** A simple statistical model first. A complex one only if it beats the simple one on people from another hospital.
2. **Honest doubt.** A margin of error, and the right to answer "not sure".
3. **An explanation that is true to the model,** tested by changing the input and seeing whether the answer changes.
4. **Plain words.** A language model may word the result and read notes. It never makes the prediction, and a checker compares its words with the numbers.
5. **A screen a busy person can use.**
6. **A stop rule,** written before the work starts.

[`gaucher-cdss`](https://github.com/abrahamnash/gaucher-cdss) is the first worked example. It covers shapes 7, 8 and 10.

## Rules for both jobs

- **Few and good.** Ten things we have run beat a thousand links. We already have the thousand links.
- **Say what was read:** title only, summary, full paper, or code run. Never blur these.
- **Look for the reason a result is wrong** before recommending it: answers leaking into the inputs, no outside test, too few people, one hospital.
- **Look beyond the famous groups.** At least half of what is recommended should come from outside Cambridge, Oxford, Stanford, MIT and Harvard. Search by problem as well as by name.
- **No patient data in any repo.** Name and link to datasets. Never copy them.
- **Nothing without a licence gets copied.** List it, and draft an email to its author for Abraham to send.
- **North American focus** for guidelines, and don't use NICE.
- **AI checks are recorded as AI checks,** never as a clinician's review.
- **Work in batches of about 25.** In the Atlas, small batches found more faults than large ones.
- **Abraham writes in plain words and wants them back.** Explain every technical term.

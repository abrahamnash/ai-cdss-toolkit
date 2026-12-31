# Handoffs: three searches, three new chats

Written 31 December 2026. Each file holds everything a new chat needs. Open a new chat, attach or link this repo, and paste the prompt at the top of the file.

| Job | File | Ends with |
| --- | --- | --- |
| **A. Methods:** papers and open code for AI decision support | [`A-methods.md`](A-methods.md) | About ten tested recipes in this repo |
| **B. Data:** open medical datasets | [`B-data.md`](B-data.md) | A new repo that says which dataset can serve which decision |
| **C. Hospitals:** who could use, fund and test a tool | [`C-hospitals.md`](C-hospitals.md) | A worldwide map of hospitals with their record systems, strengths, data and doors to knock on |

They can run at the same time in separate chats. They share only the decision IDs and the shapes below, so none has to wait.

## The vision

> For any decision a clinician makes, look it up, see what evidence, data and methods exist, and build an honest support tool from tested parts.

The Clinical Decision Atlas lists 9,945 decisions. Nobody can build 9,945 tools one at a time. The first guess was that they come in ten shapes. **We tested that, and the answer is better than the guess.**

### Every decision is an action, fed by ingredients

Two AI reviewers, working blind, each sorted the same 200 random decisions. They agreed on 192. Neither is a clinician.

**The action: what the clinician must do**

| Action | Share of decisions | Example |
| --- | ---: | --- |
| **Choose a treatment**, or none | 47% | Treat this Gaucher patient now, or keep watching? |
| **How much, when, how long** | 18% | Space out the infusions? |
| **Order another test?** | 17% | An MRI after a normal X-ray? |
| **Where, how fast, and by whom** | 8% | Home, ward or intensive care? |
| Name the problem | 6% | Bone crisis or bone infection? |
| Everything else, such as consent or handing over safely | 5% | |

**The ingredients: what the tool must work out first**

Risk now. Risk later. Is it getting worse? What does the image show, and how big? Has it truly changed? What do the notes say? How does it all weigh together?

Ingredients were almost never the question itself. "Has it changed?" and "read the record" never appeared as a main decision, yet the Gaucher tool needs both.

**What this changes**

- **A recipe is one action plus its ingredients.** Four actions cover about nine in ten decisions.
- **Most AI builds ingredients and stops there.** A risk score isn't a decision. A recipe has to carry on: the options, what speaks for and against each, and what happens next.
- **Think two or three steps ahead.** Every tool should end with "if we do this, then what, and what if it fails?"
- **Choosing between treatments is the biggest action and the one with the weakest methods and data.** That is where to work hardest.

The Atlas writes its decisions as choices, which may push up the first number. The sorted sample is in [`landscape/data/shapes_sample.csv`](../landscape/data/shapes_sample.csv).

## The layers

Three layers do the thinking. Screens sit on top and only show the result.

| Layer | Its job | It must never | What to search for |
| --- | --- | --- | --- |
| **1. Base:** statistics and machine learning | Predict or measure, with a margin of error and the right to say "not sure" | Be complex without beating a simple model at another hospital | Methods, code, outside tests |
| **2. Explanation** | Show why, in a way that is true to the model. Tested by changing the input and watching the answer | Look convincing while being wrong | Models simple enough to read; ways to explain ones that aren't; tests of whether explanations are true |
| **3. Language** | Put layer 2 into plain words for a doctor or a patient. Read notes into boxes | Make the prediction, or add a fact. A checker compares its words with the numbers | Translators, plug-ins, checkers, and studies of how often they invent things |
| **Screens** | Show the answer where the decision happens | Hide the doubt, or change the answer | Hospital record add-ons, phone, voice, wearables, and studies of what busy clinicians really use |

### One answer card, any screen

Layer 3 should end in one standard **answer card**: the answer, the doubt, the reasons, what is missing, the sources, and who decides. Every screen draws the same card in its own way.

| When | Screens | What to check |
| --- | --- | --- |
| **Now** | Desktop, and inside the hospital record system | Two open standards, SMART on FHIR and CDS Hooks, let outside tools appear inside a record system |
| **Next** | Phone and tablet at the bedside; voice in the consultation | Is it safe when only part of the card fits, or when it is only heard? |
| **Later** | Watch, glasses, a shared screen for doctor and patient, an assistant that listens and prepares the card before it is asked | Does it help, or does it interrupt? |

Design the card first and the screens second. Then an old laptop and a future device can use the same tool. *Test it by* showing one Gaucher card on a desktop, on a phone and read aloud, and checking that a clinician reaches the same understanding from each.

## What every recipe must contain

All three layers, one answer card, at least two screens, and a stop rule written before the work starts.

[`gaucher-cdss`](https://github.com/abrahamnash/gaucher-cdss) is the first worked example. It joins three ingredients (measure, has it changed, weigh it together) to one action (start, change or keep a treatment), across all three layers: a measuring AI with error bars, an explanation tested by changing the picture, and a language model that only words the result.

## Abraham's original proposal

From his 2020 PhD proposal, about heart disease. He says the vision has moved on, so use these as starting ideas and not as limits.

| Idea in the proposal | Layer | What to look for now | Be careful |
| --- | --- | --- | --- |
| Pull a short set of readable rules out of a complex model (Müller and Liò 2019) | 1 and 2 | Rule lists, small scores, models that are readable from the start | Do the rules still predict as well at another hospital? |
| Join scans, blood tests and symptoms | 1 | Models that take several kinds of data and still work when one is missing | A scan can add nothing once the blood test is known. Always test with and without it |
| Ask what causes what, not only what goes together | 1 | Causal graphs, treatment-effect models, trials copied from records | Cause can't be proved from past records alone |
| Let the doctor add or drop a factor and see the answer change | 2 and screens | Interactive "what if" tools, tested with clinicians | People may drop the facts they don't like. Record what was dropped |
| Show likely paths ahead, with safe, uncertain and dangerous zones | Screens | Ways to show future risk that people understand correctly | Green can look like permission |
| Several doctors reasoning together | Screens | Tools for team decisions, and AI as one voice among several | Groups can agree on the wrong answer |
| Learn from what happened next | 1 | Safe ways to update a model after release | An updated model needs testing again |
| Shared decisions with patients and families | 3 and screens | Patient-facing explanations that were tested with patients | Simple must not mean falsely certain |

## Rules for every job

- **Few and good.** Ten things we have run beat a thousand links. We already have the thousand links.
- **Say what was read:** title only, summary, full paper, or code run. Never blur these.
- **Look for the reason a result is wrong** before recommending it: answers leaking into the inputs, no outside test, too few people, one hospital.
- **Look beyond the famous groups.** At least half of what is recommended should come from outside Cambridge, Oxford, Stanford, MIT and Harvard. Search by problem as well as by name.
- **No patient data in any repo.** Name and link to datasets. Never copy them.
- **Nothing without a licence gets copied.** List it, and draft an email to its author for Abraham to send.
- **North American focus** for guidelines, and don't use NICE. The hospital map (job C) is global.
- **AI checks are recorded as AI checks,** never as a clinician's review.
- **Work in batches of about 25.** In the Atlas, small batches found more faults than large ones.
- **Abraham writes in plain words and wants them back.** Explain every technical term.

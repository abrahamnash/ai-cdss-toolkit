# Handoff: AI-CDSS toolkit

Last updated 1 January 2027.

**New: any decision becomes code.** `python -m cdss new <atlas-id>` makes a runnable three-layer kit from [`cdss/starter/`](cdss/starter/). A random 60 were made and all passed their own tests. After the Atlas changes, run `python scripts/update_starter.py ../clinical-decision-atlas`. **Job D has landed on the branch `job-d-library`:** the library is filled and the first kit works. Connect `configurations/which-treatment/` to this command, so there is one way in and not two.

**Do this next:** the rest of [job D](handoffs/D-library-and-kits.md). Fix the engine faults listed there first, then run the best code (stage 2), then build the other four kits.

| Part | Where it stands | Next |
| --- | --- | --- |
| [`explore/`](explore/) | Four pages in one file: AI-CDSS explained, library, open data, hospitals. Rules sort all decisions, and agree with two AI reviewers on 77 of 96 they had never seen | A clinician checks a sample |
| [`library/`](library/README.md) | About 3,200 papers, 2,200 code projects and 353 existing systems. Nine short pages say [what to build with](library/build-with/README.md) | Run the best code. Search computer science conferences |
| [`configurations/`](configurations/README.md) | **"Which treatment?" works** on invented people: 120 tests. Reviewed by a second AI, which found serious faults, now fixed. No clinician has tested it | Four more kits |
| [`open-data/`](open-data/README.md) | 77 of 244 datasets checked | Check the rest. **Waits for Abraham** |
| [`hospitals/`](hospitals/README.md) | 40 profiles. About half passed a fact check, so treat them as leads | Parked. It is an extra, not a step |
| [`cdss/`](cdss/README.md) | Five decisions, seven ingredients and the XAI methods work on made-up patients. The starter command turns any decision into a kit. 85 tests | Fix the faults job D found, listed in [its handoff](handoffs/D-library-and-kits.md) |

**Where things go.** Code, tables and pictures live here. Interactive pages are Claude artifacts, built from `explore/`. Large downloads stay out. Patient data never enters any repo. Each finished tool gets its own repo, and nothing about one disease belongs here.

To rebuild the page: `python explore/build.py ../clinical-decision-atlas`.

## State

- **Going public.** Abraham decided this on 1 January 2027, for this repo and the Atlas. He has to flip the switch himself on GitHub (Settings, General, Danger Zone). Treat everything pushed here as visible to anyone, every branch included. Check for contact details, private notes and file paths before each push.

- Version 0.4 works from start to finish on made-up patients. All tests pass.
- The toolkit itself has never seen a real patient or a real language model. One tool built this way, `iv-to-oral-cdss`, has been run on 50 real anonymous records. The sentences come from a simple stand-in.

## What we decided

- **The problem:** AI explanations are written for engineers, as numbers and vectors. The toolkit turns them into words a doctor can use.
- **Two routes, both kept.** Translate any model's explanation, or start with a model simple enough to explain itself.
- **It stays general.** It isn't tied to one product or disease yet.
- **The language model only words the result.** It never produces the risk, and a checker compares its words with the numbers.

## Next steps for building, in order

1. **Connect a real language model** in `cdss/language.py`. Count how often the checker rejects its notes, and how often a wrong note gets through.
2. **Ask three to five clinicians** to read about 20 notes each. Do they understand them, and can they spot a wrong one?
3. **Run it on MIMIC-IV,** a large set of anonymized US hospital records. Access needs a short training course and a signed agreement, in Abraham's name.
4. **Choose one real decision** from the Clinical Decision Atlas.

5. **From the library:** make fixed-rule text the default, teach the checker to notice when reasons are listed in the wrong order, and include wrong advice in every test with clinicians.

*Stop if* clinicians trust wrong notes more because they read well. That is the main danger of this idea.

## Waiting on Abraham

- Which language model may we use, and with whose account?
- Who are the clinicians?
- Will you apply for MIMIC-IV access?

## Rules to keep

- No patient data in this repo. MIMIC-IV data must not be sent to an outside language model unless its terms allow it.
- Run `python -m pytest` after every change.
- The thinking and references are in [`docs/design.md`](docs/design.md).

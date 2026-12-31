# Handoff: AI-CDSS toolkit

Last updated 31 December 2026. The building work is **parked** while the Clinical Decision Atlas comes first. The search for existing work, in [`landscape/`](landscape/), is **active**: its next steps are in [`landscape/PLAN.md`](landscape/PLAN.md).

**Three jobs are ready, each for its own chat:** methods, open data, and hospitals. See [`handoffs/`](handoffs/README.md). The first findings are in [`landscape/library/`](landscape/library/README.md).

## State

- Version 0.2 works from start to finish on made-up patients. All 24 tests pass.
- `landscape/` holds a first list of studies, code and datasets. The published works closest to ours are in its README. Read those before building more.
- It has never seen a real patient or a real language model. The sentences come from a simple stand-in.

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

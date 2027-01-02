# Kit: Which treatment?

**It helps choose between two or more treatments for one person.** It shows what each would do for 100 people like them, rules out unsafe ones, and says plainly when choosing person by person is no better than giving everyone the same.

**Every person, medicine and number here is invented.** It shows that the parts fit together. It says nothing about real patients.

```
pip install -r requirements.txt
python examples/teaching-kit/which-treatment/run.py
```

That takes about 30 seconds, prints six example answers, and writes the doctor's card to `out/card.html`. Add `--same` to see an invented world where the treatments work equally for everyone. Add `--serve` to start a local server that a hospital record system could call.

Tests: `python -m pytest examples/teaching-kit/which-treatment`

## Use it when

- There are two to four real options, and someone has compared them in a **randomized trial** (people were given one or another by chance).
- The good and the harm pull in different directions, so the answer can differ between people.

**Don't use it** if you only have records of ordinary care. Sicker people get stronger drugs, which makes good drugs look bad, and no sum fully undoes that.

## What it does, in order

| Step | What happens | Why |
| --- | --- | --- |
| 1. Check the facts | Stops on a blank, an impossible value or a likely wrong unit. Never corrects one silently | 42 of 46 insulin apps didn't check typed numbers ([study](https://doi.org/10.1186/s12916-015-0314-7)) |
| 2. Safety rules | They outrank every sum. Only a real yes or no counts as an answer. Until then, no hint is given of which option leads | Our rule |
| 3. This person's risk | The chance with no new treatment. People who die of something else first are allowed for | Starting from risk: [PATH](https://doi.org/10.7326/M18-3667), expert rules for this job. The second part is our choice |
| 4. The average effect | From the trial, or copied from a paper | PATH |
| 5. Does the benefit differ? | Tests the person's risk, and the facts you named beforehand with a reason. If there is no clear sign, everyone gets the average | [ICEMAN](https://doi.org/10.1503/cmaj.200077), a checklist for such claims |
| 6. Weigh it | Benefit against harms, by what this person minds most. A tiny lead is called a close call | [Aspirin in New Zealand](https://doi.org/10.7326/M19-1132): the answer turned on how bad a bleed is |
| 7. Is this worth doing? | On a second trial, compares choosing this way with giving **everyone the one best option** | In [one trial](https://doi.org/10.1186/s12874-026-02982-2) a clear difference between people still gave no clear gain |

## Change these

| File | What's in it |
| --- | --- |
| **`kit.json`** | Names, units, limits, options, safety rules and what people mind. **Start here** |
| `data/shape.json` | What your real data must look like |
| `layer1_base.py` | Checks the facts, then the sums. Uses a model people can read, and tells you if a black box clearly beats it |
| `layer2_xai.py` | Why the risk is high, whether the treatment works differently here, what would flip the answer, and tests of those reasons |
| `layer3_words.py` | Fixed sentences. A language model may only reorder and join them. Anything else is thrown out |
| `proof.py` | The honesty tests |
| `screen/` | The card, and the connection to a hospital record by FHIR (the shared format for records) and CDS Hooks (how a record system asks an outside tool for advice) |
| [`build_with.md`](build_with.md) | The best papers, code and data for each part, and what is missing |

It is built on [`cdss/`](../../../cdss/README.md), and doesn't copy it.

## Three real decisions it would fit

From the [Clinical Decision Atlas](https://github.com/abrahamnash/clinical-decision-atlas). None has been built.

1. **`neurol-046`: close a small hole in the heart after a stroke? Start here.** It needs few facts, and [six pooled trials](https://doi.org/10.1001/jama.2021.20956) publish gain and harm by group. Closing helped two groups and not the third. Limit: no figures for its "anticoagulant alone" option.
2. **`cardio-053`: stent, bypass or drugs for narrowed heart arteries?** A published score covers stent and bypass only.
3. **`psychi-029`: which antidepressant first?** Side effects and wishes matter most. [PETRUSHKA](https://doi.org/10.1001/jama.2026.1327) is the trial to match.

**A warning case:** `neurol-152`, the first epilepsy drug. A model that predicted who would do well on each drug was little better than a coin toss in clinics it hadn't seen ([0.52 to 0.60](https://doi.org/10.1001/jamaneurol.2022.2514), where 0.5 is a coin toss). There, the average is the honest answer.

## What it can't do yet

- **It has never seen real data**, a real language model, a real record system or a clinician.
- Two settings are our guesses: when to call it close, and the smallest gain that matters. Agree them with clinicians and patients.
- If you only have a paper, it can't test whether the benefit differs, and it says so. Every option needs a figure: for `neurol-046` that means leaving out "anticoagulant alone".
- It tests whether the **benefit** differs between people. It doesn't test whether the harm does.
- A wrong unit that still gives a possible number gets through.
- Even when nothing differs, about 5 to 7 in 100 trials will look as if something does. Get a second trial.
- It assumes people who leave a trial early are like those who stay.
- No sign-in, encryption or record of use. A hospital must add them.
- Once it is meant for real patients it is probably a medical device in the UK and EU. That needs proper advice.

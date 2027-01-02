# For a hospital

**Nothing leaves your building.** Train it on your own records, on your own machine.

```bash
git clone https://github.com/abrahamnash/ai-cdss-toolkit && pip install -e ai-cdss-toolkit
python -m cdss train . --data yours.csv                  # learn and test
python -m cdss serve .                                   # answer over CDS Hooks, on this computer only
```

## Connect the record

1. Put the code for each fact under `fhir` in `config.json`, such as a LOINC number for a blood test.
2. Point your record system at `/cds-services`.
3. Put it behind your own gateway. This small server has no login of its own.

## Before it goes live

| Who | Settles |
| :--- | :--- |
| Clinical lead | The question, the limits, and what staff do with each answer |
| Pharmacy or safety lead | Every rule and every step |
| IT security | Access, logging and the gateway |
| Ethics or quality board | The silent run: it answers, and nobody sees it |
| Legal or regulatory lead | Whether it counts as a medical device where you are |

## After it goes live

- Each month, compare this month's patients with those it learned from: `python -m cdss drift . --data this-month.csv`. Then run the tests again.
- Train again only on purpose, with the old version kept.
- Name one person who can switch it off.

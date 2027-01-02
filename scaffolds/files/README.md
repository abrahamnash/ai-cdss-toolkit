# {{question}}

**{{Name}}.** {{asks}} Built on the [`{{name}}`](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/scaffolds/{{name}}) scaffold.

> [!NOTE]
> **Made-up people and numbers.** It runs, and it knows no medicine yet. Never use it for patient care.

| | |
| :--- | :--- |
| **See it** | Open [`results/screen.html`](results/screen.html) |
| **Does it work?** | [`results/report.md`](results/report.md) |
| **What it is built from** | [Code, research, data, and what is missing](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/by-task/{{name}}.md) |
| **Atlas decision** | {{id}} |

## In the clinic

**When:** {{moment}}

**For:** {{only_for}}

## It weighs

{{facts}}

## Between

{{options}}

## Make it real

1. **Settle the question.** Read [`config.json`](config.json) with a clinician. Fill in `moment` and `only_for`. Replace every made-up number and give its source. Then set `invented` to false and run `python -m cdss refresh .`
2. **Write the safety rules.** Who must never get this advice? Put them in `config.json`, each with its reason and its source. They outrank the model. [How to write one](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/scaffolds/rules.py)
3. **Bring a table.** Same columns as [`data/example.csv`](data/README.md). Put it in `data/private/`. It stays on your computer.
4. **Learn and test.** `python -m cdss train . --data yours.csv`
5. **Read the tests.** If it doesn't pass one, the tool isn't ready. That is worth knowing.
6. **Do a silent run.** It answers, and nobody sees it. [`docs/STUDY.md`](docs/STUDY.md) has the plan, and the outline of a paper.
7. **Connect it.** `python -m cdss serve .` opens a page where you type the facts in, and speaks CDS Hooks, the standard for hospital record systems. See [`docs/HOSPITAL.md`](docs/HOSPITAL.md).

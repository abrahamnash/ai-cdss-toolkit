# {{question}}

**{{Name}}.** {{asks}} Built on the [`{{name}}`](https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/scaffolds/{{name}}) scaffold.

> [!NOTE]
> **Made-up people and numbers.** It runs, and it knows no medicine yet. Never use it for patient care.

| | |
| :--- | :--- |
| **See it** | Open [`results/screen.html`](results/screen.html) |
| **How good is it?** | [`results/report.md`](results/report.md) |
| **Atlas decision** | {{id}} |

## It weighs

{{facts}}

## Between

{{options}}

## Make it real

1. **Settle the question.** Read [`config.json`](config.json) with a clinician. Replace every made-up number and give its source, then set `invented` to false and run `python -m cdss refresh .`
2. **Bring a table.** Same columns as [`data/example.csv`](data/README.md). It stays on your computer.
3. **Learn and test.** `python -m cdss train . --data data/private/yours.csv`
4. **Read the gates.** If one fails, the tool isn't ready. That is a finding, not a fault.
5. **Run it silently.** [`docs/STUDY.md`](docs/STUDY.md) has the plan, and the outline of a paper.
6. **Connect it.** `python -m cdss serve .` opens a page where you type the facts in, and speaks CDS Hooks, the standard for hospital record systems. See [`docs/HOSPITAL.md`](docs/HOSPITAL.md).

# Start, stop or wait

[All eleven](../README.md) · **The code: `time`** · [What it is built from](../../library/by-task/time.md)

**Start, wait, stop, or check again when?** It fits 2,650 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#time).

## In the clinic

Medical ward. Ward round, 8:10 am. The resident, with the pharmacist. The medication list is open. IV antibiotics, day 3. Switch from intravenous to oral antibiotics today?

[**Try it**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/time/example/). Made-up people, never for patient care. Or make your own copy:

```bash
python -m cdss new infect-027
```

## How it works

Table: one row per person per day (or visit). `id`, `when`, the facts that day, `action` (1 acted that day, 0 waited; or the option's name when
there is more than one way to act) and `outcome` (1 the bad thing followed). Rows after someone acted are left out: they no longer face the choice.
Every day is its own small comparison of "act today" with "wait". That avoids the classic error of crediting an action with the days a
person had to survive before they could receive it. It shares its engine, and its safety rules, with `choose`.

**It has to beat:** one rule for all.

**What a person decides, and the model can't change:** `never_if` in [`example/config.json`](example/config.json).

Code: [`scaffold.py`](scaffold.py), about 64 lines. Example: [settings](example/config.json), [report](example/report.md).

## The code, research and data behind it

[**Everything for this task**](../../library/by-task/time.md): what runs in our code today, what shaped it, open data to train on, and what is missing.

**Worth adding.** We found these and haven't run them. Each could go inside this tool:

| Project | What it adds | Can I build on it? |
| :--- | :--- | :--- |
| [d3rlpy](https://github.com/takuseno/d3rlpy) | Learns from past decisions without experimenting on anyone | Any use, with credit |
| [Counterfactual-Recurrent-Network](https://github.com/ioanabica/Counterfactual-Recurrent-Network) | What would have happened had we acted on another day | Any use, with credit |
| [CausalTransformer](https://github.com/Valentyn1997/CausalTransformer) | A newer take on the same question | Any use, with credit |

Keep the same `fit`, `test` and `decide`, and the screen and report follow.

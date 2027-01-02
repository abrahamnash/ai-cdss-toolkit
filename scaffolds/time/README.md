# Start, stop or wait

The `time` scaffold

[← All scaffolds](../README.md)

**Start, wait, stop, or check again when?** It fits 2,650 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#time).

[**Try it: Switch from intravenous to oral antibiotics today?**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/time/example/) Made-up people.

```bash
python -m cdss new --scaffold time --question "Switch from intravenous to oral antibiotics today?" --facts "first fact; second fact; third fact" --options "first option / second option" --folder my-tool
```

## How it works

Table: one row per person per day (or visit). `id`, `when`, the facts that day, `action` (1 acted that day, 0 waited) and `outcome`
(1 the bad thing followed). Rows after someone acted are left out: they no longer face the choice.
Every day is its own small comparison of "act today" with "wait". That avoids the classic error of crediting an action with the days a
person had to survive before they could receive it. It shares its engine with `choose`.

**It has to beat:** one rule for all.

Code: [`scaffold.py`](scaffold.py), about 51 lines. Example: [`example/config.json`](example/config.json), [report](example/report.md).

## Stronger engines to put inside

| Project | What it adds | Licence |
| :--- | :--- | :--- |
| [d3rlpy](https://github.com/takuseno/d3rlpy) | Learns from past decisions without experimenting on anyone | Any use, with credit |
| [Counterfactual-Recurrent-Network](https://github.com/ioanabica/Counterfactual-Recurrent-Network) | What would have happened had we acted on another day | Any use, with credit |
| [CausalTransformer](https://github.com/Valentyn1997/CausalTransformer) | A newer take on the same question | Any use, with credit |
| [RL-Set-Valued-Policy](https://github.com/MLD3/RL-Set-Valued-Policy) | Offers several near-best choices, so the clinician still chooses | No licence: ask first |
| [ruptures](https://github.com/deepcharles/ruptures) | Finds the moment something began to change | Any use, with credit |

We haven't run these. Keep the same `fit`, `test` and `decide`, and the screen and report follow.

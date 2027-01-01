# Eight van der Schaar lab tools: what the code says

Source files read on 31 December 2026. **None was installed or run.** Three faults were checked by copying the line's logic into a tiny script of our own (pandas 3.0.5). These are marked **checked**. The rest is our reading and could be wrong.

`df` is a table of invented patients: one row each, one column per fact, and an outcome column.

| Tool | Last change | Licence | Beats our simple version? |
| --- | --- | --- | --- |
| AutoPrognosis | 2025-03-25 | Apache-2.0 | As a rival only |
| TemporAI | 2023-12-14 | Apache-2.0 | Does more, but stopped |
| CliMB | 2025-12-19 | Apache-2.0 | Copy its questions, not its numbers |
| Interpretability | 2024-09-04 | MIT | No |
| HyperImpute | 2023-04-04 | MIT | No. Unsafe for one patient at a time |
| synthcity | 2025-06-17 | Apache-2.0 | Yes, for invented patients |
| CATENets | 2025-02-05 | BSD-3-Clause | Yes for the estimate, no for the doubt |
| Survival Quilts | 2024-01-09 | None found | Maybe, but we can't reuse it |

## 1. AutoPrognosis

- **Main classes:** `ClassifierStudy`, `RiskEstimationStudy` (time to event), `RegressionStudy`.
- **Call:** `ClassifierStudy(dataset=df, target="sick", sample_for_search=False).fit()`, then `.predict_proba(X)`.
- **Heavy parts:** torch, HyperImpute, redis, shap.
- **Faults:**
  - Above 10,000 rows it searches on a sample that favours the common outcome. In our copy, 1% with the illness became 0.02% (**checked**). `sample_for_search=False` avoids it.
  - `group_id`, for repeat visits, crashes with default settings (**checked**).
  - The search skips calibration.
  - A repeated study name reuses the old saved model.
- **Better than ours?** A fair rival for `choose_model()`. It has no "not sure" answer like `still_possible()`. Score it on people kept aside.

## 2. TemporAI

- **Main classes:** `plugin_loader`, plus datasets such as `TimeToEventAnalysisDataset`. Models include Dynamic DeepHit, a Cox version, neural differential equations, the Counterfactual Recurrent Network and SyncTwin.
- **Call:** `plugin_loader.get("time_to_event.dynamic_deephit").fit(dataset).predict(dataset, horizons=[1, 2])`. The dataset needs a table indexed by patient and time.
- **Heavy parts:** about 25 packages, including torch, dask, tsai and HyperImpute. Few have upper limits, so new versions will probably break it.
- **Neglect:** version 0.0.3, untouched for three years.
- **Limits:** its Dynamic DeepHit handles one outcome only, with no rival events. No explanation tools found.
- **Better than ours?** It does what `GettingWorse` can't: many readings at once. Use it for comparison, in its own sealed environment.

## 3. CliMB

- **Main parts:** a chat engine, 26 tools and a 41-step plan (`climb_v1_default.json`).
- **Call:** a web app. Upload `df` as a file, then chat.
- **Heavy parts:** conda, and a paid OpenAI or Azure key. It runs code the model wrote on your computer, with no sandbox we could find.
- **Faults:**
  - With no test file, its scores come from the patients it trained on, labelled "train data".
  - Its "conformal" doubt is also set on those patients, so the promised error rate doesn't hold.
  - Each model gets 5 seconds of search. The library's default is 360.
- **Better than ours?** Copy the plan: leaks, small samples, weak groups. `RiskNow.fit` already sets doubt on separate people.

## 4. Interpretability

- **Main classes:** `Explainer`, with SimplEx, Dynamask, Symbolic Pursuit and four thin SHAP wrappers.
- **Call:** make an explainer from the model, then `.fit(X)`, `.explain(X)`, `.summary_plot()`.
- **Heavy parts:** TensorFlow and torch together. `requirements.txt` fixes 2022 versions, such as pandas 1.3.5.
- **Faults:**
  - SimplEx and Dynamask need a torch model, so they can't explain a scikit-learn one.
  - It installs missing packages by itself when imported.
  - There are no real tests.
- **Warning:** `pip install interpretability` gets **a stranger's package**, under GPL. This one is only on GitHub.
- **Better than ours?** No. `xai.py` works on any model and has `trust.py` beside it. Take Symbolic Pursuit from its own project, changed in April 2025.

## 5. HyperImpute

- **Main classes:** `Imputers`, `HyperImputePlugin`.
- **Call:** `Imputers().get("hyperimpute").fit_transform(df)`.
- **Heavy parts:** torch, catboost, xgboost, Jupyter, loguru fixed at 0.6.0.
- **Faults:**
  - `fit()` learns nothing. `transform()` starts again on each new table, so a patient's filled value depends on who else is in it. `gain` and `EM` do the same. `ice` and `missforest` don't.
  - It writes values in a way pandas 3 ignores (**checked**), and pandas 3 isn't blocked. Gaps would keep their first rough guess.
- **Seen in real life:** a [knee injury model](https://github.com/simocasta/camkit-ai-analysis) using `gain` gave shifting answers, by up to 5 points, when facts were missing. This is probably why.
- **Better than ours?** No. Use a plain filler, and keep "was missing" as a fact.

## 6. synthcity

- **Main classes:** `Plugins`, `GenericDataLoader`, `SurvivalAnalysisDataLoader`, `Benchmarks`, and privacy checks such as `DomiasMIA`.
- **Call:** `m = Plugins().get("bayesian_network"); m.fit(GenericDataLoader(df, target_column="sick")); m.generate(count=500)`.
- **Heavy parts:** the heaviest of the eight. torch must be below 2.3 (now 2.16), numpy below 2, transformers below 4.33. It needs its own sealed environment.
- **Neglect:** little. It has many automatic tests. But those old limits lock out later security fixes.
- **Better than ours?** Yes. We have nothing like it. Start with `bayesian_network`, which is simple and needs no graphics card. **A privacy score isn't proof of safety.** Only feed it real patients with permission.

## 7. CATENets (treatment effects)

- **Main classes:** `TNet`, `SNet`, `DRNet`, `RNet` in jax. `TLearner`, `DRLearner` in torch.
- **Call:** `t = TNet(); t.fit(X, y, w); t.predict(X)`, where `w` is 1 if treated. You get each person's gain.
- **Heavy parts:** jax and torch, with no upper limits.
- **Faults:**
  - No range around any estimate.
  - No warning when almost nobody like this patient was treated.
  - No gaps allowed, and no time to event.
- **Better than ours?** It fills a real hole: `WeighItTogether` needs effects handed to it. First test whether benefit varies at all. Use trial data, and add a range before showing anyone.

## 8. Survival Quilts (survival)

Chosen over Dynamic DeepHit, which needs TensorFlow 1.13 and also has no licence. Korean teams have used Quilts on their own patients.

- **Main class:** `SurvivalQuilts`, in two files.
- **Call:** `q = SurvivalQuilts(); q.fit(X, T, Y); q.predict(X, [30, 365])`. `T` has one column, `time`.
- **What it does:** blends seven ordinary models, with different weights at each stage of follow-up.
- **Heavy parts:** every version is fixed. GPyOpt stopped in 2020.
- **Faults:** times become whole numbers, so use days. Slow. No tests, no rival events.
- **Better than ours?** Possibly at ranking. **No licence, so ask before copying.** The idea is easy to rebuild around `RiskLater`.

## What to do next

1. Sealed environments for AutoPrognosis and synthcity only.
2. Before any tool goes further, score one invented patient alone, then in a group. The answers must match.
3. Tell the makers about the pandas, `group_id` and sampling faults, if Abraham agrees.

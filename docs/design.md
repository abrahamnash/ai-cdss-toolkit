# Why it is built this way

[← Toolkit](../README.md)

AI models are mostly explained in a language only engineers read: vectors, scores and heat maps. This toolkit turns those into plain statements a clinician can use, then checks that nothing changed on the way.

| What the engineer sees | What the clinician reads (made-up example) |
| --- | --- |
| **SHAP values:** a signed number for each fact | The low platelet count raises the risk |
| **Counterfactual:** the nearest case with a different answer | If the spleen were 1 cm shorter, this would be low risk |
| **Embedding:** the model's own list of numbers for a patient | Of the 20 most similar past patients, 9 had the condition |
| **Concept vector:** a direction inside the model that stands for an idea | The model sees more marrow scarring than usual |
| **Saliency map:** a heat map of where the model looked | Warning: the model was looking outside the bone |

## Three layers, and a screen

Many sources feed the health record: notes, results, scans, tracings, orders and devices. A tool runs over it.

1. **Works it out.** Start with a model people can read, such as a weighted checklist. Use a complex one only if it clearly does better on people it has never seen. When it says 20%, about 20 in 100 such people should have the problem.
2. **Shows why.** Which facts pushed the answer, what would change it, and whether this person resembles those it learned from. Then test the reasons: hiding the top ones must move the answer.
3. **Puts it in words.** Fixed sentences, or a language model that only rewords them where it helps. A check compares every number and direction with layer 2. If it fails, the plain table is shown. The language model never makes the prediction.

**The screen** sits on top: one decision, one page, and a standard link back into the record.

## More than one route

| Route | Best when | Weak point |
| --- | --- | --- |
| **Readable from the start** | The facts are few and already in the record | May miss complex patterns, above all in pictures |
| **Translate a complex model** | It is clearly better | The explanation itself can be wrong |
| **Reason through known ideas:** find signs clinicians recognize, then decide | Scans and slides | Someone must label those signs |
| **Run a guideline as rules** | Good guidance exists | Can't handle cases the guideline doesn't cover |
| **Prove it works, explain little** | The result is easy to check, such as a flagged scan | Nobody can see why it failed |

Start with the first, and move down only for a reason.

## What the evidence says

- **Plain words persuade.** In a study of 63 doctors, they gave the advice more weight (0.73) when a clinician's explanation was added to a chart than with the chart alone (0.61) or the result alone (0.50) ([Hur 2025](https://doi.org/10.1038/s41746-025-01958-8)). That measures acceptance, and says nothing about being right.
- **Explanations don't catch errors.** In a US study of 457 clinicians, a good model with explanations raised accuracy by 4.4 points. A biased one cut it by 9.1 points even with explanations ([Jabbour 2023](https://doi.org/10.1001/jama.2023.22295)).
- **Experts disagree on the remedy.** [Rudin 2019](https://doi.org/10.1038/s42256-019-0048-x) argues for models that are readable from the start. [Ghassemi 2021](https://doi.org/10.1016/S2589-7500%2821%2900208-9) argues that thorough testing matters more. We try to do both.

These papers were read as summaries, except Hur 2025. So the measure of success is whether clinicians catch the model's mistakes, and we have not tested that yet.

More on each layer: [what to build with](../library/build-with/README.md).

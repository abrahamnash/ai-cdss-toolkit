# AI-CDSS toolkit


## What this is for

AI models are mostly explained in a language only engineers read: vectors, scores and heat maps. This toolkit turns those into plain statements a doctor can use, then checks that nothing changed in translation.

It grew from Abraham Nash's June 2022 Oxford proposal, which described AI that informs key decisions along a patient’s care. Each product built with it is its own project.

## The gap

Researchers have measured this problem. A study involving Cambridge interviewed people at organizations using explainable AI and found that most explanations went to the engineers who build the models, not to the people affected ([Bhatt 2020](https://doi.org/10.1145/3351095.3375624)) (not read in full).

| What the engineer sees | What the doctor could read (made-up example) |
| --- | --- |
| **SHAP values:** a signed number for each fact | The low platelet count raises the risk |
| **Counterfactual:** the nearest case with a different answer | If the spleen were 1 cm shorter, the model would call this low risk |
| **Embedding:** the model’s internal list of numbers for a patient | Of the 20 most similar past patients, 9 had the condition |
| **Concept vector:** a direction inside the model that stands for an idea | The model sees more marrow scarring than usual |
| **Saliency map:** a heat map of where the model looked | Warning: the model was looking outside the bone |

Version 0.2 of the toolkit produces all five kinds of sentence, on made-up data.

## Who is working on this

- **Cambridge, van der Schaar Lab:** sets out five types of explanation and argues that clinicians, patients and regulators each need different ones. It also has an [open-source library](https://github.com/vanderschaarlab/Interpretability) ([Imrie 2023](https://doi.org/10.1038/s42256-023-00698-2)) (not read in full).
- **Cambridge, Jamnik, Liò and Weller groups:** build models that reason through ideas people recognize, such as “scarring”, instead of raw numbers ([Espinosa Zarlenga 2022](https://arxiv.org/abs/2209.09056)) (not read in full).
- **MIT, Explingo:** one language model turns SHAP values into sentences and another grades them ([Zytek 2024](https://arxiv.org/abs/2412.05145)) (not read in full).
- **Two 2026 medical projects:** both turn SHAP into notes for clinicians. One had [100 notes checked by hand](https://doi.org/10.1093/jamiaopen/ooag065) by two trainees. The other was [scored by another AI](https://arxiv.org/abs/2605.01189) (neither read in full).

**Where this toolkit could add something new:**

1. Turning SHAP into sentences is now common. Doing it for concept vectors, heat maps and similar patients is much less so.
2. Checking by fixed rules that every number and direction survived. Others mostly rely on people or a second AI.
3. Testing with practicing doctors whether the sentences help them catch a wrong model. I found neither of the 2026 projects doing this.

## More than one route

Translating a complex model is one option, not the only one. The toolkit should support all of these, and the decision at hand should pick the route.

| Route | Best when | Weak point |
| --- | --- | --- |
| **Readable from the start:** a weighted checklist or simple curves | The facts are few and already in the record | May miss complex patterns, especially in images |
| **Translate a complex model:** plain statements from its scores and maps | A complex model is clearly better | The explanation itself can be wrong |
| **Reason through known ideas:** the model first finds signs doctors recognize, then decides | Scans and slides | Someone must label those signs |
| **Run a guideline as rules** | Good guidance already exists | Can’t handle cases the guideline doesn’t cover |
| **Prove it works, explain little** | The result is easy to check, such as a flagged scan | Doctors can’t see why it failed |

Start with the first route and move down only for a reason. The three-layer design below works with any of them.

## The three-layer design

The model decides, the explanation layer shows why, and the language layer only translates. The language model never produces the risk number.

1. **Statistics.** Start with models people can read, such as logistic regression (a weighted checklist) or an explainable boosting machine (a curve for each factor, added up). Move to a black box only if it is clearly better on patients from another hospital.
   - *Calibration:* when it says 20%, about 20 in 100 such patients should have the problem.
   - *Conformal prediction:* gives a range or a short list of answers with a known error rate, and can say “not sure”.
2. **Explanation.** Show which facts pushed this patient’s risk up or down, how sure the model is, and whether the patient resembles those it learned from.
   - *SHAP:* splits a prediction into a share for each factor.
   - *Counterfactual:* the smallest change that would alter the answer.
3. **Plain language.** A language model turns layer 2 into two or three sentences for a doctor. An automatic check confirms that every number and direction matches layer 2. If the check fails, show the plain table instead.

## What the evidence says

Plain words persuade doctors more than charts do in the best study so far, which helps only when the model is right. Not every study agrees: 15 heart specialists in Germany [preferred the SHAP chart](https://doi.org/10.3389/frai.2026.1830201) to two other kinds of explanation (not read in full). So show both, and test.

- **Plain words work.** In a study of 63 doctors, the average weight they gave the advice was 0.73 when a clinician-written explanation was added to a SHAP chart, 0.61 with the chart alone and 0.50 with the result alone ([Hur 2025](https://doi.org/10.1038/s41746-025-01958-8)). That measures acceptance, not correctness.
- **Explanations don’t catch errors.** In a US randomized study of 457 clinicians, a good model with explanations raised accuracy by 4.4 points. A biased model cut it by 11.3 points, and by 9.1 with explanations, a difference that was not statistically significant ([Jabbour 2023](https://doi.org/10.1001/jama.2023.22295)) (not read in full).
- **Experts disagree on the remedy.** [Rudin 2019](https://doi.org/10.1038/s42256-019-0048-x) (not read in full) argues for models that are readable from the start. [Ghassemi 2021](https://doi.org/10.1016/S2589-7500%2821%2900208-9) (not read in full) argues that thorough validation matters more. This design does both.

So the measure of success is whether doctors catch the model’s mistakes, not whether they like the explanation.

## Datasets and tools

Build with Synthea, which carries no privacy risk, and test with MIMIC-IV.

| Dataset | What it holds | Access |
| --- | --- | --- |
| [Synthea](https://github.com/synthetichealth/synthea) | Made-up patients in realistic record formats | Fully open |
| [MIMIC-IV](https://doi.org/10.1038/s41597-022-01899-x) (not read in full) | Hospital and intensive care records from one Boston hospital | Free after training and a data agreement |
| [eICU](https://doi.org/10.1038/sdata.2018.178) (not read in full) | Intensive care stays from many US hospitals | Free after training and a data agreement |
| [EHRSHOT](https://github.com/som-shahlab/ehrshot-benchmark) | Long-term patient records from Stanford | Free after a data agreement |
| [CheXpert](https://stanfordmlgroup.github.io/competitions/chexpert/) | 224,316 chest X-rays from 65,240 patients | Free after registration |
| The Cancer Genome Atlas | Tumour genetics with clinical data | Open, with some controlled parts |

| Job | Open-source tool |
| --- | --- |
| Work with health records | [PyHealth](https://github.com/sunlabuiuc/PyHealth), [MIMIC code](https://github.com/MIT-LCP/mimic-code), [OHDSI patient-level prediction](https://github.com/OHDSI/PatientLevelPrediction) |
| Outline organs and lesions | [MONAI](https://github.com/Project-MONAI/MONAI), [nnU-Net](https://github.com/MIC-DKFZ/nnUNet), [TotalSegmentator](https://github.com/wasserth/TotalSegmentator) |
| Explain a model | [InterpretML](https://github.com/interpretml/interpret), [SHAP](https://github.com/shap/shap), [Captum](https://github.com/pytorch/captum) |
| Give honest error ranges | [MAPIE](https://github.com/scikit-learn-contrib/MAPIE) |
| Check fairness | [Aequitas](https://github.com/dssg/aequitas) |
| Write rules computers can run | [Clinical Quality Language](https://github.com/cqframework/clinical_quality_language), [CDS Hooks](https://github.com/cds-hooks/docs) |

Each linked GitHub repository was reachable on 30 December 2026. I have not run the code or checked each licence.

## US rules

Software can fall outside FDA medical device rules if a health professional can independently check the basis for its advice. The FDA revised this guidance in January 2026. It said it would generally not enforce device rules on tools that give a single recommendation, where only one is clinically appropriate and the other criteria are met ([Covington summary](https://www.cov.com/news-and-insights/insights/2026/01/5-key-takeaways-from-fdas-revised-clinical-decision-support-cds-software-guidance)).

Software that analyzes images or signals is treated as a device, so imaging tools face a higher bar than tools that read records. This is a working reading, not legal advice.

## What to build first

Build the general method first, on made-up patients, and choose a real product later. Version 0.1 is built and its tests pass. It proves that the parts fit together, not that it works on real people.

| Part | State | What it does |
| --- | --- | --- |
| Statistics | Built | Gives a risk, and answers yes, no or “not sure” |
| Translator | Built | Turns five kinds of engineer output into plain statements |
| Plain-language note | Built, tested with a stand-in | Accepts any language model. None is connected yet |
| Safety check | Built | Rejects a note that doesn’t match the numbers, and shows a plain list instead |
| Clinician test | Next | Shows doctors wrong predictions and counts how many they catch |

The safety check was tested on 300 made-up patients with six kinds of false note, such as a flipped direction or an invented number. It rejected every one. It works by fixed wording rules, so notes from a real language model are the next test.

A translation is only as good as the explanation underneath. If a SHAP value or heat map is misleading, a smooth sentence can mislead even more.

**Next steps**

1. Connect a real language model and have clinicians read its notes.
2. Run the method on MIMIC-IV, a free hospital dataset, once you have completed its training and data agreement.
3. Pick the first real decision from the Clinical Decision Atlas.

One question for you: should this be open source while the products built on it are not?

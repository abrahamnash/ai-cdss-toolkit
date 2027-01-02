# What already exists

**Who is working on AI for clinical decisions, what code and data they share, and what is still missing.**

<!-- auto:numbers -->
| **1,311** | **1,294** | **484** | **80** |
| :---: | :---: | :---: | :---: |
| studies running now | open code projects | open datasets | countries |
<!-- /auto:numbers -->

A first pass, made on 31 December 2026 by computer search and keyword sorting. It is a map of where to look, not a judgment of quality.

**[See the hospitals on a map](map.html)**: download the file and open it in a browser. GitHub can't run it here.

## What we learned

1. **The work and the need don't match.** About 86% of decisions in the [Atlas](https://github.com/abrahamnash/clinical-decision-atlas) are about *choosing* a test or treatment. Only 22 of the 1,294 open code projects we found come from a paper with a title about that. Most are about *seeing* something, such as a tumor on a scan.
2. **Most shared code can't legally be reused.** We found no licence for 754 of the 1,294 (58%). With no licence, the author keeps all rights. An email to the author may be enough to fix it.
3. **Most open datasets are small.** Of the 239 that state a number of people, half have about 150 or fewer.
4. **Almost nobody joins all three layers.** Details are next.

## Testing the three-layer idea

The idea: to help with a decision, AI needs three layers. It must **predict**, then **explain**, then **say it in words** a clinician can use.

<!-- auto:layers -->
| What the paper's summary mentions | Code projects | Share |
| :--- | ---: | ---: |
| Layer 1, a prediction or detection | 1,229 | 95% |
| Layers 1 and 2, plus an explanation | 225 | 17% |
| Layers 1 and 3, plus language | 131 | 10% |
| **All three** | 27 | 2% |
<!-- /auto:layers -->

So the gap is real. But these are words in a paper's summary, not proof of a working system. We read the summaries of the 13 most likely. Only SurvXAI clearly runs all three in order *and* shares its code.

These are the closest works we found, with and without code:

<!-- auto:three -->
| Work | Decision area | How it joins the layers | Tested on | Open code? | Watch for |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [SurvXAI](https://doi.org/10.1093/bioinformatics/btag806) | Cancer survival | Survival model → SHAP → local language model | Six datasets; seven experts rated the notes blind | [Yes](https://github.com/AI-for-Genome-Interpretation-lab/SurvXAI_stories), no licence found | Its authors show the language model inventing a reason for one factor |
| [Falls in older adults](https://doi.org/10.1145/3761712.3761774) | Fall risk | Risk model → SHAP → written report | One dataset; right 71% of the time | No link found | Modest accuracy |
| [Heart disease, Ethiopia](https://doi.org/10.1371/journal.pone.0342256) | Heart disease | Risk model → SHAP → Gemini | 20,960 records; no outside test | No link found | 99% accuracy, but the care plan and diagnosis were among its strongest inputs. The answer may have been in the question |
| [TRIAGE](https://doi.org/10.1016/j.artmed.2026.103606) | Five disease datasets | Model → explanation → language model with sources, plus a step that can refuse to answer | Compared on five datasets | Not checked | Language model versions predicted worse than plain models |
| [Blood cell reader](https://doi.org/10.1016/j.artmed.2026.103560) | White blood cells | Image model → feature scores → language model | 12 clinicians tried it | Not checked | Images only |
| [Schizophrenia scans](https://doi.org/10.3389/fnins.2025.1732013) | Schizophrenia | Scan model → "what would change it" → language model | Five datasets | No link found | Hard to act on at the bedside |
| [ALEX](https://doi.org/10.64898/2026.04.23.26351510) | Who benefits from a treatment | Treatment-effect model → explanation → language model agents | Five trials; blinded doctors. Preprint, not peer reviewed | Not checked | Closest to a treatment choice, so worth reading first |
| [CardioTrust](https://doi.org/10.21203/rs.3.rs-10613529/v1) | Heart disease | Risk model → SHAP → language model with sources and a checker | Public datasets. Preprint, not peer reviewed | Not checked | Very high scores on old public data; treat with care |
<!-- /auto:three -->

*SHAP* scores how much each fact moved a prediction. We read the summaries, and searched the full text of five for code, testing and warning signs.

**Our verdict: right direction, but not enough on its own.** These works point to two more parts:

- **A checker.** SurvXAI's authors show their language model inventing a reason. TRIAGE and CardioTrust both added a checking step. This toolkit already has one, in [`cdss/check.py`](../../cdss/check.py).
- **Evidence about what happens after each choice.** Predicting risk doesn't tell you which treatment is better. ALEX is the only one here that starts from treatment trials.

A clear explanation can also make a bad model look good, as the Ethiopian study may show. None of these works proves that patients do better.

## What today's open data can do

| Kind of decision | In the Atlas | Open data | Could build now | Still missing |
| :--- | ---: | :--- | :--- | :--- |
| **See:** is something there? | 142 (1%) | Strong | Image and ECG readers, tested across countries | Everyday cases, and what happened later |
| **Judge:** how likely, how severe? | 1,077 (11%) | Good for intensive care and emergency, thin elsewhere | Early warnings, trained in one hospital and tested in another | Clinic records over many years |
| **Choose:** which test or treatment? | 8,599 (86%) | Weak | Checks against guidelines, and maps of what doctors do now | What happened after each option, trial data, and what patients wanted |
| **Find:** what is already known? | 127 (1%) | Good | Search and summary with sources | Free-to-use guideline text |

The ratings are our judgment. The counts come from the Atlas, which grew from 2,758 to 9,945 decisions on 31 December 2026. The "Choose" share rose from 70% to 86%. Part of that is a stricter rule: a decision now counts as "Judge" only when a tested score or model exists for it.

**What we'd need most:** records that follow patients for years, link each choice to its result, cover ordinary clinics, and allow use with language models.

### The main datasets

We checked sizes against each dataset's paper or page. We confirmed access rules only for MIMIC-IV, EHRSHOT and All of Us, so check the others before you apply.

<!-- auto:data -->
<details>
<summary><b>Hospital records</b></summary>

| Dataset | Size | Where from | Access | Good for | Limit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [MIMIC-IV](https://physionet.org/content/mimiciv/) | 364,627 patients, 94,458 intensive care stays | One Boston hospital, 2008–2022 | Training and signed agreement | Predicting who gets worse; testing the whole toolkit | One hospital, mostly emergency and intensive care |
| [eICU](https://doi.org/10.1038/sdata.2018.178) | Over 200,000 intensive care admissions | Many US hospitals | Training and signed agreement | Checking whether a MIMIC model works elsewhere | Intensive care only |
| [AmsterdamUMCdb](https://doi.org/10.1097/ccm.0000000000004916) | 20,109 patients, 23,106 admissions | One Dutch hospital | Request and agreement | Checking a model in Europe | Intensive care only |
| [MC-MED](https://arxiv.org/abs/2510.14286) | About 118,000 visits, 70,000 patients | One US emergency department, 2020–2022 | Training and signed agreement | Emergency triage and early warning | One department |
| [EHRSHOT](https://github.com/som-shahlab/ehrshot-benchmark) | 6,739 patients, 921,499 visits | Stanford | Signed agreement | Following patients over years, outside intensive care | Small |
| [All of Us](https://www.nih.gov/news-events/news-releases/nihs-all-us-research-program-now-largest-integrated-genomics-health-database-world) | More than 747,000 people, about 482,000 with health records | Across the US | Free, but your institution must sign; computing may cost | Prevention, long-term disease, genetics | Records have gaps; volunteers, not all patients |
| [CardioEHR](https://doi.org/10.1038/s41597-026-06855-7) | Two sets: 35,243 and 37,975 patients | One hospital in Wuhan, 2010–2024 | See paper | Heart disease over time | One hospital |
| [ISARIC COVID-19](https://doi.org/10.1038/s41597-022-01534-9) | More than 705,000 patients | Over 60 countries | See paper | Infection outcomes across countries | One disease |
| [Brazil tuberculosis](https://doi.org/10.1038/s41597-022-01892-4) | 964,099 records | Brazil, 2001–2020 | See paper | Tuberculosis outcomes | Notification forms, not full records |

</details>

<details>
<summary><b>Surgery</b></summary>

| Dataset | Size | Where from | Access | Good for | Limit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [INSPIRE](https://doi.org/10.1038/s41597-024-03517-4) | About 130,000 operations | One hospital in South Korea, 2011–2020 | See paper | Risk before and after surgery | One hospital |
| [VitalDB](https://doi.org/10.1038/s41597-022-01411-5) | 6,388 operations with second-by-second monitoring | South Korea | See paper | Low blood pressure and other alarms in surgery | One hospital |
| [Jiangsu orthopedics](https://doi.org/10.1038/s41597-026-08153-8) | 55,791 hospital stays | One county hospital in China, 2014–2025 | See paper | Which operation was done, and length of stay | No long-term results |

</details>

<details>
<summary><b>Children</b></summary>

| Dataset | Size | Where from | Access | Good for | Limit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [PIC](https://doi.org/10.1038/s41597-020-0355-4) | Intensive care admissions (size in paper) | One children's hospital in China | Training and signed agreement | Predicting who gets worse, in children | One hospital |
| [NCH Sleep DataBank](https://doi.org/10.1038/s41597-022-01545-6) | 3,984 sleep studies, 3,673 patients | One US children's hospital | See paper | Sleep apnea in children | Sleep only |

</details>

<details>
<summary><b>Heart signals</b></summary>

| Dataset | Size | Where from | Access | Good for | Limit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [Harvard-Emory ECG](https://doi.org/10.1038/s41597-026-06861-9) | 11.6 million ECGs, about 2.2 million patients | Two US hospital systems, 1980–2022 | See paper | Detecting heart disease from an ECG | Few linked outcomes beyond death |
| [PTB-XL](https://doi.org/10.1038/s41597-020-0495-6) | 21,837 ECGs, 18,885 patients | Germany | Open download | A fair common test for ECG models | Short recordings only |

</details>

<details>
<summary><b>Chest X-ray</b></summary>

| Dataset | Size | Where from | Access | Good for | Limit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [MIMIC-CXR](https://doi.org/10.1038/s41597-019-0322-0) | 377,110 images, 65,379 patients | One Boston hospital, 2011–2016 | Training and signed agreement | Reading X-rays, and writing the report | One hospital |
| [PadChest](https://doi.org/10.1016/j.media.2020.101797) | Over 160,000 images, 67,000 patients | One Spanish hospital, 2009–2017 | Request form | Checking a US model in Europe | Most labels made by computer |
| [TAIX-Ray](https://doi.org/10.1038/s41597-026-07271-7) | 215,381 images, 47,724 patients | One German hospital, 2010–2023 | See paper | Severity in intensive care | Intensive care only |

</details>

<details>
<summary><b>Brain</b></summary>

| Dataset | Size | Where from | Access | Good for | Limit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [BIND](https://doi.org/10.1038/s41597-026-07421-x) | 1.8 million scans, 38,942 patients | Three US centers | See paper | Brain scans linked to their reports | Specialist centers only |
| [ISLES 2022](https://doi.org/10.1038/s41597-022-01875-5) | 400 MRI cases | Several centers | Open download | Outlining stroke damage | Small |

</details>

<details>
<summary><b>Cancer</b></summary>

| Dataset | Size | Where from | Access | Good for | Limit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [VinDr-Mammo](https://doi.org/10.1038/s41597-023-02100-7) | 5,000 mammogram exams | Vietnam | Signed agreement | Breast screening | No long-term results |
| [Whole-body PET/CT](https://doi.org/10.1038/s41597-022-01718-3) | 1,014 scans | One German center | Open download | Finding and measuring tumors | One scanner |

</details>

<details>
<summary><b>Skin</b></summary>

| Dataset | Size | Where from | Access | Good for | Limit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [HAM10000](https://doi.org/10.1038/sdata.2018.161) | 10,015 images | Several sources | Open download | Pigmented skin lesions | Specialist camera images |
| [SLICE-3D](https://doi.org/10.1038/s41597-024-03743-w) | Over 400,000 skin lesions | Seven centers | Open download | Skin cancer from phone-like images | Few cancers among many harmless spots |

</details>

<details>
<summary><b>Gut</b></summary>

| Dataset | Size | Where from | Access | Good for | Limit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [HyperKvasir](https://doi.org/10.1038/s41597-020-00622-y) | 110,079 images, 374 videos | One Norwegian hospital | Open download | Finding polyps and other lesions | One hospital |

</details>

<details>
<summary><b>Eye</b></summary>

| Dataset | Size | Where from | Access | Good for | Limit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [BRSET](https://doi.org/10.1371/journal.pdig.0000454) | 16,266 photos, 8,524 patients | Three Brazilian centers | Signed agreement | Diabetic eye disease | Photos only |

</details>

<details>
<summary><b>Bones</b></summary>

| Dataset | Size | Where from | Access | Good for | Limit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [GRAZPEDWRI-DX](https://doi.org/10.1038/s41597-022-01328-z) | 20,327 images, 6,091 children | One Austrian hospital, 2008–2018 | Open download | Wrist fractures in children | One bone area |

</details>

<details>
<summary><b>Text</b></summary>

| Dataset | Size | Where from | Access | Good for | Limit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [PMC-Patients](https://doi.org/10.1038/s41597-023-02814-8) | About 167,000 patient summaries | Published case reports | Open download | Finding similar patients and papers | Unusual cases, not everyday ones |

</details>

<details>
<summary><b>Made-up</b></summary>

| Dataset | Size | Where from | Access | Good for | Limit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [Synthea](https://github.com/synthetichealth/synthea) | As many as you generate | Made-up patients | Open source | Building and testing software safely | Proves nothing about real patients |

</details>
<!-- /auto:data -->

> [!IMPORTANT]
> MIMIC data can't be sent to an ordinary online AI service. [PhysioNet's rule](https://physionet.org/news/post/llm-responsible-use/) is that no outside service may keep it, and it strongly recommends a language model run on your own computer.

## The main open code

Every link was live on 31 December 2026. We list code and don't copy it, because the licence decides what may be copied.

<!-- auto:foundation -->
<details>
<summary><b>Layer 1: predict or detect</b> (28)</summary>

| Code | What it does | Licence |
| :--- | :--- | :--- |
| [bowang-lab/MedSAM](https://github.com/bowang-lab/MedSAM) | Outlines almost anything a user points at on a medical image | Apache-2.0 |
| [echonet/dynamic](https://github.com/echonet/dynamic) | Heart ultrasound function | MIT |
| [eth-mds/ricu](https://github.com/eth-mds/ricu) | One interface to several intensive care datasets | GPL |
| [mahmoodlab/CLAM](https://github.com/mahmoodlab/CLAM) | Classifies whole pathology slides | GPL |
| [mahmoodlab/UNI](https://github.com/mahmoodlab/UNI) | General pathology-slide model | CC-NC |
| [Medical-Event-Data-Standard/meds](https://github.com/Medical-Event-Data-Standard/meds) | Simple shared format for hospital events | Apache-2.0 |
| [MIC-DKFZ/nnUNet](https://github.com/MIC-DKFZ/nnUNet) | Self-configuring outlining of organs and lesions on scans | Apache-2.0 |
| [MIT-LCP/eicu-code](https://github.com/MIT-LCP/eicu-code) | Community code for the eICU data | MIT |
| [MIT-LCP/mimic-code](https://github.com/MIT-LCP/mimic-code) | Community code for the MIMIC data | MIT |
| [mlmed/torchxrayvision](https://github.com/mlmed/torchxrayvision) | Ready-trained chest X-ray models | Other |
| [OHDSI/Atlas](https://github.com/OHDSI/Atlas) | Design studies on OMOP records | Apache-2.0 |
| [OHDSI/CommonDataModel](https://github.com/OHDSI/CommonDataModel) | Shared hospital-record format (OMOP) | None found |
| [OHDSI/PatientLevelPrediction](https://github.com/OHDSI/PatientLevelPrediction) | Risk models on a shared hospital-record format | None found |
| [Project-MONAI/MONAI](https://github.com/Project-MONAI/MONAI) | Medical imaging deep learning toolkit | Apache-2.0 |
| [rajpurkarlab/CheXzero](https://github.com/rajpurkarlab/CheXzero) | Chest X-ray reading learned from reports | MIT |
| [rmaphoh/RETFound](https://github.com/rmaphoh/RETFound) | General eye-image model to adapt to new tasks | CC-NC |
| [rvandewater/YAIB](https://github.com/rvandewater/YAIB) | Benchmark for intensive care prediction | MIT |
| [Slicer/Slicer](https://github.com/Slicer/Slicer) | Free medical image viewer and add-on platform | None found |
| [som-shahlab/ehrshot-benchmark](https://github.com/som-shahlab/ehrshot-benchmark) | Tests general models on hospital records | Apache-2.0 |
| [som-shahlab/femr](https://github.com/som-shahlab/femr) | Builds general models from hospital records | Apache-2.0 |
| [sunlabuiuc/PyHealth](https://github.com/sunlabuiuc/PyHealth) | Prediction models on hospital records | MIT |
| [synthetichealth/synthea](https://github.com/synthetichealth/synthea) | Makes synthetic patients with full histories | Apache-2.0 |
| [theislab/ehrapy](https://github.com/theislab/ehrapy) | Explore and model hospital records | Apache-2.0 |
| [vanderschaarlab/AutoPrognosis](https://github.com/vanderschaarlab/AutoPrognosis) | Cambridge: builds risk models automatically | Apache-2.0 |
| [vanderschaarlab/synthcity](https://github.com/vanderschaarlab/synthcity) | Cambridge: makes synthetic patient data | Apache-2.0 |
| [vanderschaarlab/temporai](https://github.com/vanderschaarlab/temporai) | Cambridge: models of patients over time | Apache-2.0 |
| [wasserth/TotalSegmentator](https://github.com/wasserth/TotalSegmentator) | Outlines over 100 structures on CT and MRI | Apache-2.0 |
| [YerevaNN/mimic3-benchmarks](https://github.com/YerevaNN/mimic3-benchmarks) | Classic intensive care benchmark | MIT |

</details>

<details>
<summary><b>Layer 2: explain</b> (19)</summary>

| Code | What it does | Licence |
| :--- | :--- | :--- |
| [csinva/imodels](https://github.com/csinva/imodels) | Collection of readable models | None found |
| [fairlearn/fairlearn](https://github.com/fairlearn/fairlearn) | Checks for unfair differences between groups | MIT |
| [henrikbostrom/crepes](https://github.com/henrikbostrom/crepes) | Adds honest uncertainty to any model | BSD |
| [interpretml/DiCE](https://github.com/interpretml/DiCE) | "What would have to change" explanations | MIT |
| [interpretml/interpret](https://github.com/interpretml/interpret) | Models that are readable by design (EBM) | MIT |
| [jacobgil/pytorch-grad-cam](https://github.com/jacobgil/pytorch-grad-cam) | Heat maps of where an image model looked | MIT |
| [marcotcr/lime](https://github.com/marcotcr/lime) | Explains one prediction with a simple local model | BSD |
| [mateoespinosa/cem](https://github.com/mateoespinosa/cem) | Cambridge: predicts through human concepts | MIT |
| [meta-pytorch/captum](https://github.com/meta-pytorch/captum) | Explains neural networks | BSD |
| [pietrobarbiero/pytorch_explain](https://github.com/pietrobarbiero/pytorch_explain) | Cambridge: turns concept networks into logic rules | Apache-2.0 |
| [scikit-learn-contrib/MAPIE](https://github.com/scikit-learn-contrib/MAPIE) | Adds honest uncertainty to any model | BSD |
| [SeldonIO/alibi](https://github.com/SeldonIO/alibi) | Several explanation methods in one library | Apache-2.0 |
| [shap/shap](https://github.com/shap/shap) | Scores how much each input moved a prediction | MIT |
| [tensorflow/tcav](https://github.com/tensorflow/tcav) | Tests whether a network uses a human concept | Apache-2.0 |
| [understandable-machine-intelligence-lab/Quantus](https://github.com/understandable-machine-intelligence-lab/Quantus) | Checks how good an explanation is | LGPL |
| [ustunb/actionable-recourse](https://github.com/ustunb/actionable-recourse) | Finds changes a person could act on | BSD |
| [ustunb/risk-slim](https://github.com/ustunb/risk-slim) | Learns simple point scores, like a bedside score | BSD |
| [vanderschaarlab/interpretability](https://github.com/vanderschaarlab/interpretability) | Cambridge: explanation methods for medicine | MIT |
| [yewsiang/ConceptBottleneck](https://github.com/yewsiang/ConceptBottleneck) | Predicts through human concepts | MIT |

</details>

<details>
<summary><b>Layer 3: put it into words</b> (15)</summary>

| Code | What it does | Licence |
| :--- | :--- | :--- |
| [allenai/scispacy](https://github.com/allenai/scispacy) | Finds medical terms in text | Apache-2.0 |
| [apache/ctakes](https://github.com/apache/ctakes) | Reads clinical notes | Apache-2.0 |
| [chaoyi-wu/PMC-LLaMA](https://github.com/chaoyi-wu/PMC-LLaMA) | Language model trained on medical papers | None found |
| [CogStack/MedCAT](https://github.com/CogStack/MedCAT) | Turns clinical notes into coded facts | Apache-2.0 |
| [epfLLM/meditron](https://github.com/epfLLM/meditron) | Open medical language model | Apache-2.0 |
| [FreedomIntelligence/HuatuoGPT-II](https://github.com/FreedomIntelligence/HuatuoGPT-II) | Medical language model, mainly Chinese | None found |
| [jind11/MedQA](https://github.com/jind11/MedQA) | Medical exam questions | MIT |
| [kbressem/medAlpaca](https://github.com/kbressem/medAlpaca) | Open medical language models | GPL |
| [medspacy/medspacy](https://github.com/medspacy/medspacy) | Reads clinical notes, including "no sign of" | MIT |
| [microsoft/BioGPT](https://github.com/microsoft/BioGPT) | Language model trained on PubMed | MIT |
| [microsoft/LLaVA-Med](https://github.com/microsoft/LLaVA-Med) | Answers questions about medical images | Other |
| [mitmedialab/MDAgents](https://github.com/mitmedialab/MDAgents) | Several language models discuss a case | None found |
| [openai/simple-evals](https://github.com/openai/simple-evals) | Includes HealthBench, which tests health answers | MIT |
| [SamuelSchmidgall/AgentClinic](https://github.com/SamuelSchmidgall/AgentClinic) | Tests language models in simulated consultations | MIT |
| [Teddy-XiongGZ/MedRAG](https://github.com/Teddy-XiongGZ/MedRAG) | Language model that looks up sources before answering | Other |

</details>

<details>
<summary><b>Joining it to a hospital: guidelines and records as computer logic</b> (12)</summary>

| Code | What it does | Licence |
| :--- | :--- | :--- |
| [cds-hooks/docs](https://github.com/cds-hooks/docs) | Standard for showing advice inside a hospital record | Apache-2.0 |
| [cqframework/clinical_quality_language](https://github.com/cqframework/clinical_quality_language) | Language for writing guidelines as computer logic | Apache-2.0 |
| [cqframework/opioid-cds-r4](https://github.com/cqframework/opioid-cds-r4) | US opioid prescribing guideline as computer logic | CC |
| [DBCG/cql_execution_service](https://github.com/DBCG/cql_execution_service) | Runs guideline logic | None found |
| [gdl-lang/common-clinical-models](https://github.com/gdl-lang/common-clinical-models) | Hundreds of bedside scores as open rules | Apache-2.0 |
| [hapifhir/hapi-fhir](https://github.com/hapifhir/hapi-fhir) | Software for exchanging health records (FHIR) | Apache-2.0 |
| [openemr/openemr](https://github.com/openemr/openemr) | Open hospital record | GPL |
| [openmrs/openmrs-core](https://github.com/openmrs/openmrs-core) | Open hospital record used in low-income countries | AGPL |
| [smart-on-fhir/client-js](https://github.com/smart-on-fhir/client-js) | Runs an app inside a hospital record | Apache-2.0 |
| [WorldHealthOrganization/smart-anc](https://github.com/WorldHealthOrganization/smart-anc) | WHO pregnancy care guideline as computer logic | CC |
| [WorldHealthOrganization/smart-hiv](https://github.com/WorldHealthOrganization/smart-hiv) | WHO HIV guideline as computer logic | CC-NC |
| [WorldHealthOrganization/smart-immunizations](https://github.com/WorldHealthOrganization/smart-immunizations) | WHO vaccine schedules as computer logic | CC-NC |

</details>
<!-- /auto:foundation -->

## By specialty

Each page lists the hospitals, running studies, code and datasets.

<!-- auto:gaps -->
| Specialty | Decisions | Studies running | Open code | With a licence | Open datasets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| [Oncology](specialties/oncology.md) | 293 | 234 | 148 | 52 | 44 |
| [Cardiology](specialties/cardiology.md) | 375 | 198 | 75 | 27 | 44 |
| [Gastroenterology and liver](specialties/gastroenterology-and-liver.md) | 307 | 141 | 65 | 19 | 32 |
| [Neurology and stroke](specialties/neurology-and-stroke.md) | 307 | 71 | 93 | 31 | 73 |
| [Endocrinology and diabetes](specialties/endocrinology-and-diabetes.md) | 243 | 65 | 11 | 3 | 13 |
| [Radiology](specialties/radiology.md) | 237 | 65 | 359 | 131 | 119 |
| [Obstetrics and gynecology](specialties/obstetrics-and-gynecology.md) | 313 | 63 | 25 | 8 | 13 |
| [Pulmonology and sleep](specialties/pulmonology-and-sleep.md) | 249 | 58 | 36 | 12 | 19 |
| [Psychiatry and addiction](specialties/psychiatry-and-addiction.md) | 249 | 57 | 27 | 9 | 17 |
| [Ophthalmology](specialties/ophthalmology.md) | 260 | 53 | 51 | 19 | 36 |
| [Anesthesia and pain](specialties/anesthesia-and-pain.md) | 250 | 52 | 6 | 2 | 5 |
| [Urology](specialties/urology.md) | 256 | 48 | 23 | 9 | 12 |
| [Neurosurgery and spine](specialties/neurosurgery-and-spine.md) | 256 | 44 | 35 | 10 | 22 |
| [Dental and oral health](specialties/dental-and-oral-health.md) | 251 | 37 | 3 | 1 | 16 |
| [Nephrology](specialties/nephrology.md) | 250 | 35 | 9 | 4 | 2 |
| [Geriatrics and palliative care](specialties/geriatrics-and-palliative-care.md) | 255 | 34 | 6 | 5 | 9 |
| [General surgery and trauma](specialties/general-surgery-and-trauma.md) | 253 | 33 | 15 | 1 | 13 |
| [Emergency medicine](specialties/emergency-medicine.md) | 377 | 31 | 7 | 3 | 3 |
| [Rehabilitation medicine](specialties/rehabilitation-medicine.md) | 246 | 31 | 6 | 2 | 23 |
| [Pediatrics and newborn care](specialties/pediatrics-and-newborn-care.md) | 301 | 29 | 8 | 6 | 10 |
| [Infectious disease](specialties/infectious-disease.md) | 303 | 28 | 79 | 29 | 11 |
| [Orthopedics and sports medicine](specialties/orthopedics-and-sports-medicine.md) | 248 | 28 | 16 | 4 | 17 |
| [Hematology and transfusion](specialties/hematology-and-transfusion.md) | 253 | 20 | 10 | 3 | 3 |
| [Critical care](specialties/critical-care.md) | 240 | 19 | 19 | 11 | 16 |
| [Dermatology](specialties/dermatology.md) | 248 | 19 | 13 | 4 | 5 |
| [Medication safety and care transitions](specialties/medication-safety-and-care-transitions.md) | 239 | 19 | 29 | 10 | 5 |
| [Nutrition and obesity medicine](specialties/nutrition-and-obesity-medicine.md) | 250 | 17 | 2 | 1 | 0 |
| [Primary care and prevention](specialties/primary-care-and-prevention.md) | 308 | 16 | 0 | 0 | 0 |
| [Plastic surgery and burns](specialties/plastic-surgery-and-burns.md) | 249 | 14 | 5 | 1 | 1 |
| [Genetics and rare disease](specialties/genetics-and-rare-disease.md) | 327 | 13 | 125 | 61 | 9 |
| [Ear, nose and throat](specialties/ear-nose-and-throat.md) | 251 | 12 | 6 | 4 | 4 |
| [Heart, chest and vascular surgery](specialties/heart-chest-and-vascular-surgery.md) | 251 | 8 | 1 | 0 | 1 |
| [Pathology and laboratory](specialties/pathology-and-laboratory.md) | 250 | 8 | 46 | 17 | 21 |
| [Rheumatology](specialties/rheumatology.md) | 252 | 8 | 4 | 2 | 1 |
| [Toxicology and poisoning](specialties/toxicology-and-poisoning.md) | 249 | 3 | 2 | 1 | 1 |
| [Public health, travel and occupational medicine](specialties/public-health-travel-and-occupational-medicine.md) | 251 | 2 | 0 | 0 | 3 |
| [Allergy and immunology](specialties/allergy-and-immunology.md) | 248 | 0 | 1 | 0 | 0 |
<!-- /auto:gaps -->

A study can count in two specialties. A zero means our search found none.

## What this misses

- **Code** that is only linked inside a paper, on arXiv, or never published as a paper. One review found that [12% of 3,967 prediction-model papers](https://doi.org/10.1038/s41591-026-04691-1) mentioned sharing code.
- **Datasets** outside the journal *Scientific Data* and our hand-picked list.
- **Hospitals** using AI without a registered study. Company products are mostly missing too.
- **Sorting errors.** In a sample of 50 studies, about 9 in 10 were sorted sensibly, and about 1 in 15 weren't really AI.

## Next

The plan is in [`PLAN.md`](PLAN.md). The raw lists are in [`data/`](data/). To rebuild the pages, run `python library/landscape/scripts/build.py`.

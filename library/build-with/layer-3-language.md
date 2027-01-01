# Layer 3: language

**Fixed sentences by default. A language model may do very little: change the order, and join sentences.** Anything freer needs a second check, and none we found is safe alone.

| Job | Use | Licence | Its limit |
| --- | --- | --- | --- |
| Say it | Fixed sentences: `translate.py`, or the kit's `layer3_words.py` | Ours | Plain |
| Check by rule | The kit's `strict_check`. It catches swapped numbers, which the engine's checker misses | Ours | Rejects nearly every rewording, on purpose. A looser version let 27 of 34 dishonest notes through |
| Check by model | [MedVAL](https://doi.org/10.1038/s41746-026-03084-5), small enough to run on your own computer | MIT | Let about a quarter of unsafe texts through |
| The rival checker | [MiniCheck](https://github.com/Liyan06/MiniCheck) | Apache-2.0. To sell with its best version, you must ask the company | No medical test in its readme |
| Show which part of the record each claim came from | [OpenMRS Chart Search AI](https://github.com/openmrs/openmrs-module-chartsearchai) | MPL-2.0 in its readme | No clinic study |
| Write on the hospital's own computer | gpt-oss-20b or [Qwen3](https://github.com/QwenLM/Qwen3) | Apache-2.0 in their readmes | We didn't open the model pages |

## How often AI medical text is wrong

| Text | Errors |
| --- | --- |
| [Scan reports made simple](https://doi.org/10.1016/j.landig.2025.100960) | 7.2% had an error (13 studies), 0.9% a serious one (2 studies) |
| [Real clinic notes](https://doi.org/10.2196/86474), 356 notes | 11.5% had something invented, 18% left something out |
| [Discharge summaries](https://doi.org/10.1001/jamainternmed.2025.0821), 100 stays | 2.9 errors each, against 1.8 from doctors |

## Has anyone tested worded explanations with clinicians?

**A little. No study separates the explanation from the advice and shows better decisions.** This corrects our earlier note that none existed.

- [GutGPT](https://doi.org/10.1038/s41746-025-01896-5), 106 residents and medical students: decisions were 91.7% right with the chatbot and 92.1% without.
- [Seoul](https://doi.org/10.1186/s12911-025-03239-6): GPT-4 named all three top reasons correctly in only 42.5% of tries. Three of 40 cases had a direction reversed.

- [Drug checks with GPT-4o](https://doi.org/10.1093/ajhp/zxag259), 77 pharmacists, students and residents, randomized: accuracy rose overall, because the advice was usually right. But they accepted 74% of the **wrong** advice. Advice and reasons always came together, so nobody can say which did it.
- [Another Seoul study](https://doi.org/10.1038/s41746-025-01958-8), 63 doctors: plain words made them follow the advice more. It didn't measure whether they were right.

**And give the number.** "Low risk" meant [10% to patients and 1% to clinicians](https://doi.org/10.1111/anae.14871), in one English hospital trust.

**Still missing:** a trial with practising doctors that compares the same advice with and without its reasons, and is sometimes wrong.

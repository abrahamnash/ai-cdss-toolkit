# Layer 2: interpretability and XAI

**Use our own `xai.py` for up to 10 facts. Before showing a reason, rebuild the model many times on slightly different groups of people, and see if the top reason stays the same.**

| You want to | Use | Licence | Its limit |
| --- | --- | --- | --- |
| Share the answer out between facts (SHAP) | Ours. Over 10 facts, or for pairs: [shapiq](https://github.com/mmschlk/shapiq) | MIT | Treats linked blood tests as unrelated by default |
| The same, when facts are linked | [shapr](https://github.com/NorskRegnesentral/shapr) | MIT | Needs R |
| Show how one fact moves the answer | [effector](https://github.com/givasile/effector) | MIT | Will draw a pattern from as few as 10 people. Raise that |
| Put a range on each reason | [Calibrated Explanations](https://github.com/Moffran/calibrated_explanations) | BSD-3-Clause | Not a tested 95% range |
| Build a small readable tree | [pystreed](https://github.com/AlgTUDelft/pystreed) | MIT | You must first split each number, such as "over 65", and that limits what it can find |
| Build a readable model for time to event | [DNAMite](https://github.com/udellgroup/dnamite) | Apache-2.0 | Curves can wiggle where few people are |
| See if equally good trees agree | [PRAXIS](https://github.com/zakk-h/PRAXIS) | MIT | Every fact must be yes or no first |
| Explain a treatment effect | See [Which treatment?](../../examples/teaching-kit/which-treatment/build_with.md) | | |
| Give engineers a page of charts | [explainerdashboard](https://github.com/oegedijk/explainerdashboard) | MIT | No test of whether the reasons hold |

## What people do with explanations

- **They follow wrong advice.** Lung cancer specialists took up [72% of an AI's wrong suggestions](https://doi.org/10.1038/s41591-026-04488-2). Overall accuracy still rose, from 57% to 65%, because it was right more often than wrong.
- **Readable doesn't protect them.** In a [Duke study](https://doi.org/10.1148/rycan.250736) of eight readers, the explanation moved how both groups read the edge of a breast lump. Trainees were also pulled towards a falsely low cancer score. Accuracy didn't improve.
- **Charts get misread.** Students often took [a long SHAP bar to mean severe disease](https://doi.org/10.1016/j.csl.2026.101997). Say it in words.
- **Reasons shift.** In [one project](https://github.com/Tejo0507/tfm-xai-stability), two fair draws of the data named the same top reason only 63 to 65% of the time.

**For programmers:** the package named `interpretability` on Python's public store isn't the Cambridge one. A stranger owns that name.

**Still missing:** a tool that tests whether a benefit differs, explains it with a range, checks the reasons, and says it in words. We found nobody who has built one. The [first kit](../../examples/teaching-kit/which-treatment/README.md) is a small try, on invented people.

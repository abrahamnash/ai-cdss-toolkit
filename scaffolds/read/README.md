# Diagnosis

The `read` scaffold

[← All scaffolds](../README.md)

**What does this scan, trace or note show?** It fits 675 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#read).

[**Try it: Read this adult chest X-ray ahead of the queue for a possible collapsed lung or free air?**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/read/example/) Made-up people.

```bash
python -m cdss new --scaffold read --question "Read this adult chest X-ray ahead of the queue for a possible collapsed lung or free air?" --facts "first fact; second fact; third fact" --options "first option / second option" --folder my-tool
```

## How it works

Table: one row per picture or trace. `file` (a .npy, .png or .jpg), `label` (1 the finding is there, 0 it isn't). Optional: id, when, group,
and `box` (top, left, bottom, right of the finding, split by spaces) so it can be checked that the tool looks in the right place.
The small built-in eye measures texture and edges in a grid. It shows every step on a laptop. For real images, set `eye` to a function that
turns a picture into numbers, such as a MONAI, DINOv2 or UNI model. Everything after that stays the same.

**It has to beat:** the brightest point alone.

Code: [`scaffold.py`](scaffold.py), about 73 lines. Example: [`example/config.json`](example/config.json), [report](example/report.md).

## Stronger engines to put inside

| Project | What it adds | Licence |
| :--- | :--- | :--- |
| [MONAI](https://github.com/Project-MONAI/MONAI) | The standard toolkit for medical images | Any use, with credit |
| [nnUNet](https://github.com/MIC-DKFZ/nnUNet) | Outlines almost anything in a scan, and tunes itself | Any use, with credit |
| [torchxrayvision](https://github.com/mlmed/torchxrayvision) | Ready-trained chest X-ray models | Read the licence |
| [UNI](https://github.com/mahmoodlab/UNI) | Reads tissue slides. Check its licence before any product | Read the licence |
| [pytorch_concepts](https://github.com/pyc-team/pytorch_concepts) | From Liò's circle: reasons through ideas a doctor can name and correct | Any use, with credit |
| [cem](https://github.com/mateoespinosa/cem) | From Cambridge: change a concept, and the answer follows | Any use, with credit |

We haven't run these. Keep the same `fit`, `test` and `decide`, and the screen and report follow.

# Diagnosis

[All eleven](../README.md) · **The code: `read`** · [What it is built from](../../library/by-task/read.md)

**What does this scan, trace or note show?** It fits 675 of the 12,810 decisions in the [Atlas](https://abrahamnash.github.io/clinical-decision-atlas/map/#read).

## In the clinic

Radiology reading room. 7:15 am, 23 chest X-rays waiting. The radiologist on duty. The reading list is open. Read this adult chest X-ray ahead of the queue for a possible collapsed lung or free air?

[**Try it**](https://abrahamnash.github.io/ai-cdss-toolkit/scaffolds/read/example/). Made-up people, never for patient care. Or make your own copy:

```bash
python -m cdss new radiol-044
```

## How it works

Table: one row per picture or trace. `file` (a .npy, .png or .jpg), `label` (1 the finding is there, 0 it isn't). Optional: id, when, group,
and `box` (top, left, bottom, right of the finding, split by spaces) so it can be checked that the tool looks in the right place.
The small built-in eye measures texture and edges in a grid. It shows every step on a laptop. For real images, set `eye` to a function that
turns a picture into numbers, such as a MONAI, DINOv2 or UNI model. Everything after that stays the same.

**It has to beat:** the brightest point alone.

Code: [`scaffold.py`](scaffold.py), about 73 lines. Example: [settings](example/config.json), [report](example/report.md).

## The code, research and data behind it

[**Everything for this task**](../../library/by-task/read.md): what runs in our code today, what shaped it, open data to train on, and what is missing.

**Worth adding.** We found these and haven't run them. Each could go inside this tool:

| Project | What it adds | Can I build on it? |
| :--- | :--- | :--- |
| [MONAI](https://github.com/Project-MONAI/MONAI) | The standard toolkit for medical images | Any use, with credit |
| [nnUNet](https://github.com/MIC-DKFZ/nnUNet) | Outlines almost anything in a scan, and tunes itself | Any use, with credit |
| [torchxrayvision](https://github.com/mlmed/torchxrayvision) | Ready-trained chest X-ray models | Read the licence |

Keep the same `fit`, `test` and `decide`, and the screen and report follow.

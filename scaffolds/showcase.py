"""Rebuild the example in each scaffold's folder: one real decision from the Atlas, on made-up people.

Everything you can change is in showcase.json: the clinical moment, the facts with their units and usual ranges, the safety rules, and three made-up people.

    python -m scaffolds.showcase            all of them
    python -m scaffolds.showcase choose     one
"""
import json, pathlib, shutil, sys, tempfile
from cdss.starter import atlas
from . import NAMES, project

HERE = pathlib.Path(__file__).parent


def build(name):
    s = json.loads((HERE / "showcase.json").read_text(encoding="utf-8"))[name]; i, q = s.pop("id"), s.pop("question", None); d = next((r for r in atlas() if r["id"] == i), None) if i else {"id": "", "question": q, "facts": "", "options": "", "specialty": "", "problem": ""}
    with tempfile.TemporaryDirectory() as t:
        to = project.make(d, pathlib.Path(t) / "x", name, {"example": "Real units, made-up limits and made-up people.", **s}); r = project.run(to); out = HERE / name / "example"; shutil.rmtree(out, ignore_errors=True); out.mkdir()
        for a in ("config.json", "results/report.md", "results/screen.html"): shutil.copy(to / a, out / pathlib.Path(a).name.replace("screen", "index"))
    sys.path.insert(0, str(HERE.parent / "scripts")); import brand; p = out / "index.html"; p.write_text(brand.put(p.read_text(encoding="utf-8"), "Tools"), encoding="utf-8"); return r


if __name__ == "__main__":
    for n in sys.argv[1:] or NAMES: r = build(n); print(n, "|", r["question"], "|", sum(g["passed"] for g in r["gates"]), "of", len(r["gates"]), "tests passed")

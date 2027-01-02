"""Make index.html from the CSV files here. `python library/labs/build.py`"""
import csv, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2])); from scaffolds import CLINICAL, JOURNEY
H = pathlib.Path(__file__).parent; L = lambda f: list(csv.DictReader(open(H/f, encoding="utf-8"))); S = JOURNEY
P, A = L("projects.csv"), L("labs.csv"); at = {a["lab"]: i for i, a in enumerate(A)}; use = {"Any use, with credit": 0, "Any use, but share your changes": 1, "Read the licence": 2, "No licence: ask first": 3}; te = sorted({p["technique"] for p in P})
D = {"s": S, "c": CLINICAL, "t": te, "u": list(use), "l": [[a["lab"], a["place"], a["country"], a["led_by"]] + [int(a[s]) for s in S] for a in A], "p": [[p["project"], at[p["lab"]], te.index(p["technique"]), [S.index(x) for x in p["scaffolds"].split("; ")], p["what_the_authors_say"][:150], use[p["can_i_build_on_it"]], p["last_change"][:7], int(p["stars"])] for p in sorted(P, key=lambda p: -int(p["stars"]))],
     "k": [[k["scaffold"], k["project"], k["why"], k["can_i_build_on_it"]] for k in L("picks.csv")], "o": [[k["scaffold"], k["borrowed_from"], k["what_it_gives"], k["project"]] for k in L("other_fields.csv")]}
t = (H/"template.html").read_text(encoding="utf-8"); f = lambda n: f"{n:,}"
for a, b in (("N", f(len(P))), ("L", str(len(A))), ("F", f(sum(p["can_i_build_on_it"].startswith("Any use, with") for p in P)))): t = t.replace(f"<!--{a}-->", b)
(H/"index.html").write_text(t.replace("/*D*/null", json.dumps(D, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")), encoding="utf-8"); print(len(P), "projects,", len(A), "labs")

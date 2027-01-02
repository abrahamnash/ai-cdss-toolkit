"""Refresh cdss/starter/atlas.csv.gz from the Clinical Decision Atlas. Run after its decisions change:

    python scripts/update_starter.py ../clinical-decision-atlas
"""
import csv, gzip, io, pathlib, sys
ROOT = pathlib.Path(__file__).parents[1]; src = pathlib.Path(sys.argv[1]) / "data/decision_points.csv"
kind = {r["id"]: r["action"] for r in csv.DictReader(open(ROOT / "explore/actions.csv", encoding="utf-8"))}
f = io.StringIO(); w = csv.writer(f, lineterminator="\n"); w.writerow("id specialty problem stage question facts options kind scaffold clinical_task".split()); n = missing = 0
for r in csv.DictReader(open(src, encoding="utf-8")):
    k = kind.get(r["id"], ""); missing += not k; n += 1
    w.writerow([r["id"], r["specialty"], r["problem"], r["stage_name"], r["question"], r["inputs"], r["options"], k, r["scaffold"], r["clinical_task"]])
new = f.getvalue(); out = ROOT / "cdss/starter/atlas.csv.gz"; same = out.exists() and gzip.decompress(out.read_bytes()).decode() == new
if not same: out.write_bytes(gzip.compress(new.encode(), 9, mtime=0))
print(n, "decisions,", missing, "without a kind.", "No change." if same else "Updated.")

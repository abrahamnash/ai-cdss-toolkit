"""Turn the sorted JSON into the CSV files in library/landscape/data/."""
import csv, html, json, pathlib
OUT = pathlib.Path(__file__).resolve().parents[2]/"data"
T, K, D = (json.load(open(f)) for f in ("trials.json", "code.json", "datasets_auto.json"))
h = lambda s: html.unescape(str(s))
def w(n, head, rows):
    with open(OUT/n, "w", newline="", encoding="utf-8") as f: c = csv.writer(f, lineterminator="\n"); c.writerow(head.split()); c.writerows(rows)
T.sort(key=lambda t: t["id"]); K.sort(key=lambda e: e["repo"].lower()); D.sort(key=lambda d: d["doi"])
w("trials.csv", "nct_id title status start study_type randomized enrollment sponsor sponsor_class specialties conditions", [[t["id"], h(t["title"]), t["status"], t["start"], t["type"], int(t["rand"]), t["n"] or "", h(t["sponsor"]), t["cls"], "; ".join(t["spec"]), h("; ".join(t["cond"][:4]))] for t in T])
w("sites.csv", "nct_id facility city country lat lon", [[t["id"], h(l[0]), l[1], l[2], l[3] or "", l[4] or ""] for t in T for l in t["loc"]])
w("code.csv", "repo kind layers what paper_title doi year cited licence specialties says_tool says_outside_test", [[e["repo"], e["kind"], "".join(map(str, e["layers"])), e["what"], h(e["title"]), e["doi"], e["year"], e["cited"], e["licence"], "; ".join(e["spec"]), int(e.get("tool", 0)), int(e.get("tested", 0))] for e in K])
w("datasets.csv", "title doi year cited people people_word specialties", [[h(d["title"]), d["doi"], d["year"], d["cited"], d["n"] or "", d["unit"], "; ".join(d["spec"])] for d in D])

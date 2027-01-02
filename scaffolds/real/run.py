"""Test the scaffolds on real patients, from public tables anyone can download.

    python -m scaffolds.real.run

It fetches each table from Rdatasets (github.com/vincentarelbundock/Rdatasets), a collection of teaching datasets, and keeps it in memory.
No patient rows are saved here: only the totals in results.json and README.md. Old and small datasets, so this shows whether the code finds
what is already known. It is not a test of any tool for use today.
"""
import csv, io, json, pathlib, urllib.request
from scaffolds import load
from scaffolds.core import split

HERE = pathlib.Path(__file__).parent; SRC = "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/"; num = lambda v: None if v in ("", "NA") else float(v)


def get(name):
    with urllib.request.urlopen(SRC + f"csv/{name}.csv", timeout=60) as f: return list(csv.DictReader(io.StringIO(f.read().decode())))

def conf(name, question, facts, options=(), **own): return {**json.loads(json.dumps(load(name).extra)), "decision": {"id": "", "question": question}, "facts": [{"name": f, "unit": u, "possible": r} for f, u, r in facts], "options": list(options), **own}


def breast():
    """Learn in Rotterdam, test in Germany: different hospitals, different years."""
    Y = 3 * 365.25; F = [("age", "years", [18, 100]), ("nodes with cancer", "", [0, 60]), ("grade", "", [1, 3]), ("progesterone receptor", "fmol/L", [0, 6000]), ("estrogen receptor", "fmol/L", [0, 6000])]
    def row(i, r, t, e): return None if not e and t < Y else {"id": i, **{f[0]: num(r[k]) for f, k in zip(F, ("age", "nodes", "grade", "pgr", "er"))}, "outcome": int(e and t <= Y)}
    A = [row(r["pid"], r, min(num(r["rtime"]), num(r["dtime"])), r["recur"] == "1" or r["death"] == "1") for r in get("survival/rotterdam")]; B = [row(r["pid"], r, num(r["rfstime"]), r["status"] == "1") for r in get("survival/gbsg")]; A, B = [r for r in A if r and r["nodes with cancer"] > 0], [r for r in B if r]
    a, b, c = split(A); return conf("estimate", "Is breast cancer likely enough to return within three years to add more treatment?", F, outcome="cancer returning or death within three years", act_above=.3), a + c, b, B, "2,982 women in Rotterdam, tested on 686 in Germany", "Royston and Altman 2013", "survival/rotterdam"


def colon():
    """A randomized trial whose answer is known: fluorouracil with levamisole won."""
    Y = 5 * 365.25; P = {}
    for r in get("survival/colon"): p = P.setdefault(r["id"], {**r, "t": 1e9, "e": 0, "last": 0}); t = num(r["time"]); p["last"] = max(p["last"], t); p["t"], p["e"] = (min(p["t"], t), 1) if r["status"] == "1" else (p["t"], p["e"])
    F = [("age", "years", [18, 100]), ("nodes with cancer", "", [0, 60]), ("depth of spread", "", [1, 4]), ("bowel blocked", "yes/no", [0, 1]), ("stuck to nearby organs", "yes/no", [0, 1])]; O = {"Obs": "Watch", "Lev": "Levamisole", "Lev+5FU": "Levamisole with fluorouracil"}
    R = [{"id": i, **{f[0]: num(r[k]) for f, k in zip(F, ("age", "nodes", "extent", "obstruct", "adhere"))}, "action": O[r["rx"]], "outcome": int(r["e"] and r["t"] <= Y)} for i, r in P.items() if (r["e"] and r["t"] <= Y) or r["last"] >= Y]
    a, b, c = split(R, parts=(.5, .2, .3)); return conf("choose", "Which treatment after surgery for stage II or III colon cancer?", F, O.values(), outcome="cancer returning or death within five years", randomized=True), a, b, c, f"{len(R)} people in a randomized trial", "Moertel and colleagues 1990", "survival/colon"


def heart():
    F = [("age", "years", [18, 100]), ("male", "yes/no", [0, 1]), ("blood pressure", "mmHg", [60, 260]), ("high fasting sugar", "yes/no", [0, 1])]; R = []
    for i, r in enumerate(get("MLDataR/heartdisease")): R.append({"id": f"h{i}", "age": num(r["Age"]), "male": float(r["Sex"] == "M"), "blood pressure": num(r["RestingBP"]) or None, "high fasting sugar": num(r["FastingBS"]), "resting ECG": float(r["RestingECG"] != "Normal"), "exercise ECG": num(r["HeartPeakReading"]), "outcome": int(num(r["HeartDisease"]))})
    a, b, c = split(R, parts=(.5, .1, .4)); return conf("test", "Is an exercise test worth doing for chest pain?", F, outcome="narrowed heart arteries", tests={"resting ECG": .005, "exercise ECG": .03}, good_of_treating=1., harm_of_treating_for_nothing=.6), a, b, c, "918 people from five older datasets", "Detrano and colleagues 1989, and others", "MLDataR/heartdisease"


def liver():
    F = [("bilirubin", "mg/dL", [.1, 60]), ("albumin", "g/dL", [1, 6]), ("clotting time", "seconds", [8, 40]), ("platelets", "", [10, 900]), ("age", "years", [18, 100])]; R, seen = [], {}
    for r in get("survival/pbcseq"): R.append({"id": r["id"], "when": num(r["day"]), **{f[0]: num(r[k]) for f, k in zip(F, ("bili", "albumin", "protime", "platelet", "age"))}, "event": 0}); seen[r["id"]] = (num(r["futime"]), r["status"] != "0")
    R += [{"id": i, "when": t + .5, **{f[0]: None for f in F}, "event": 1} for i, (t, e) in seen.items() if e]; a, b, c = split(R, when="none"); return conf("watch", "Is it time to refer this person with liver disease for a transplant?", F, outcome="death or transplant", ahead=730, quiet=730, unit="day", day=365, day_name="year", false_alarms_per_person_day=.1, ladder_unit="day", ladder=[["the liver clinic", 7], ["the transplant center", 0]], urgent_above=None), a, b, c, "312 people over up to 14 years", "Murtaugh and colleagues 1994", "survival/pbcseq"


def newborn():
    F = [("weight", "kg", [.3, 6]), ("five-minute Apgar", "", [0, 10])]; R, now = [], {}
    for r in get("nlme/Phenobarb"):
        s = now.setdefault(r["Subject"], [0., num(r["Wt"])])
        if num(r["dose"]): s[0] += num(r["dose"]) / s[1]
        if num(r["conc"]): R.append({"id": r["Subject"], "when": num(r["time"]), "weight": s[1], "five-minute Apgar": num(r["Apgar"]), "setting": round(s[0], 1), "reading": num(r["conc"])})
    a, b, c = split(R, when="none", parts=(.5, 0, .5)); return conf("dose", "Is this newborn's seizure drug level in range, or does the plan need to change?", F, reading="phenobarbital level", reading_unit="mg/L", target=[15, 40], danger_below=10, settings=[20, 25, 30, 35, 40], biggest_step=5), a, b, c, "59 newborns", "Grasela and Donn 1985", "nlme/Phenobarb"


def main():
    OUT = {}
    for f in (breast, colon, heart, liver, newborn):
        c, a, b, t, who, source, data = f(); tool = load(next(n for n in ("estimate", "choose", "test", "watch", "dose") if f is dict(estimate=breast, choose=colon, test=heart, watch=liver, dose=newborn)[n]))(c); tool.fit(a, b or None); R = tool.test(t); OUT[tool.name] = {"question": c["decision"]["question"], "who": who, "source": source, "data": data, **R.to_dict()}; print(f"\n{tool.name}: {c['decision']['question']}"); [print("  ", s["name"], s["tool"], "|", s["rival"], s["rival_name"]) for s in R.scores]; [print("  ", "pass" if g.passed else "FAIL", g.asks, g.found) for g in R.gates]
    (HERE / "results.json").write_text(json.dumps(OUT, indent=1) + "\n", encoding="utf-8"); return OUT


if __name__ == "__main__": main()

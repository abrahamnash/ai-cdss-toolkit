"""Build the hospital map, the specialty pages and the tables in library/landscape/README.md from data/*.csv."""
import collections, csv, json, pathlib, re, statistics, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
rd = lambda n: list(csv.DictReader(open(ROOT/"data"/n, encoding="utf-8")))
T, S, K, D, CORE, THREE, A = (rd(n+".csv") for n in ("trials", "sites", "code", "datasets", "datasets_core", "three_layers", "atlas_counts"))
RUN = {"RECRUITING", "ACTIVE_NOT_RECRUITING", "ENROLLING_BY_INVITATION"}
sp = lambda r: [x for x in r["specialties"].split("; ") if x]
esc = lambda s: str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("|", "\\|").replace("*", "\\*").replace("_", "\\_").replace("[", "\\[").replace("]", "\\]")
slug = lambda s: re.sub(r"[^a-z]+", "-", s.lower()).strip("-")
names = [a["specialty"] for a in A]; ix = {n: i for i, n in enumerate(names)}
P = [k for k in K if k["kind"] == "paper"]; ok = lambda k: k["licence"] in ("MIT", "Apache-2.0", "BSD", "GPL", "AGPL", "LGPL", "MPL-2.0", "CC0", "Unlicense", "CC")
running = [t for t in T if t["status"] in RUN]
cnt = {a["specialty"]: [int(a["decisions"]), sum(a["specialty"] in sp(t) for t in running), sum(a["specialty"] in sp(k) for k in P), sum(a["specialty"] in sp(k) and ok(k) for k in P), sum(a["specialty"] in sp(d) for d in D)] for a in A}
# ---- map
def fac(f):
    f = re.sub(r"\s*\((?:site|investigational)[^)]*\)", "", f, flags=re.I).strip(" .,")
    if not f or re.search(r"research site|investigative site|clinical site|study site|site \d|^\d+$|synergy-ai|local institution|for additional information", f, re.I): return "Unnamed site"
    return f[:90]
tid = {t["nct_id"]: i for i, t in enumerate(T)}
city = {}
for s in S:
    if not s["lat"]: continue
    c = city.setdefault((s["city"], s["country"]), [float(s["lat"]), float(s["lon"]), s["city"], s["country"].replace(" (Türkiye)", ""), {}])
    f = fac(s["facility"]); k = re.sub(r"^the|[^a-z0-9]", "", f.lower())
    h = c[4].setdefault(k, [f, set()]); h[1].add(tid[s["nct_id"]])
C = [[round(c[0], 2), round(c[1], 2), c[2], c[3], [[h[0], sorted(h[1])] for h in c[4].values()]] for c in city.values()]
rs = {tid[t["nct_id"]] for t in running}
rc = [c for c in C if any(set(h[1]) & rs for h in c[4])]
nat = len({c[3] for c in rc}); nosite = len(rs) - len({x for c in rc for h in c[4] for x in h[1] if x in rs})
choose, total = sum(int(a["choose"]) for a in A), sum(int(a["decisions"]) for a in A)
rank = sorted(names, key=lambda n: cnt[n][1]/cnt[n][0])
# the map counts decisions in the newest Atlas, through matches/matches.csv. A specialty the studies were never sorted into is left out of the table
now = collections.Counter()
for m in csv.DictReader(open(ROOT.parent.parent/"matches/matches.csv", encoding="utf-8")): now[m["specialty"]] += int(m["decisions"])
ncnt = {n: [now[n] or cnt[n][0]] + cnt[n][1:] for n in names}; few = sorted(names, key=lambda n: ncnt[n][1]/ncnt[n][0]); late = sorted(set(now) - set(names))
data = dict(nosite=nosite, t=[[t["nct_id"], t["title"], int(t["status"] in RUN), int(t["randomized"]), [ix[x] for x in sp(t)], t["start"], t["enrollment"]] for t in T], c=C, s=[[n]+ncnt[n] for n in names], land=json.load(open(ROOT/"data/land.json")),
 lead=f"Registered studies of clinical AI, all run by other people. {len(running):,} are running now. The map shows the {len(running)-nosite:,} that give a place.",
 gap=f"The fewest studies for their number of decisions are in {few[0].lower()}; {few[1].lower()}; and {few[2].lower()}. A low number can mean an opening, or a hard problem." + (f" The {len(late)} newest specialties aren't in this table yet." if late else ""),
 src=["Studies and sites: ClinicalTrials.gov, downloaded 31 December 2026. Search words were matched in study titles and treatments.", "Decisions: the Clinical Decision Atlas.", "Open code: GitHub projects linked in the summary of a paper in Europe PMC. Open datasets: papers in the journal Scientific Data.", "A computer sorted everything into specialties by keyword. In a sample of 50 studies, about 9 in 10 were sorted sensibly, and about 1 in 15 weren't really AI. Some fit two specialties and count in both.", "Land outline: Natural Earth, public domain."])
tpl = (ROOT/"map_template.html").read_text(encoding="utf-8")
(ROOT/"map.html").write_text(tpl.replace("/*DATA*/null", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")), encoding="utf-8")
# ---- specialty pages
ATLAS = "https://github.com/abrahamnash/clinical-decision-atlas/blob/main/specialties/"
site = collections.defaultdict(list)
for s in S: site[s["nct_id"]].append((fac(s["facility"]), s["city"], s["country"].replace(" (Türkiye)", "")))
out = ROOT/"specialties"; out.mkdir(exist_ok=True)
for f in out.glob("*.md"): f.unlink()
for n in names:
    c = ncnt[n]; tr = [t for t in running if n in sp(t)]; kk = [k for k in P if n in sp(k)]; dd = [d for d in D if n in sp(d)]
    L = [f"# {n}: who is working on it", "", f"[← All specialties](../README.md#by-specialty) · [The decisions]({ATLAS}{slug(n)}.md)", "", f"**{c[0]} decisions in the Atlas · {c[1]} studies running · {c[2]} open code projects ({c[3]} with a licence) · {c[4]} open datasets**", "", "> Sorted by keyword, so expect a few strays. Being listed doesn't mean a tool works.", ""]
    h = sorted(collections.Counter(x for t in tr for x in set(site[t["nct_id"]]) if x[0] != "Unnamed site").items(), key=lambda z: (-z[1], z[0]))[:12]
    if h: L += ["## Hospitals with running studies", "", "| Hospital | Where | Studies |", "| :--- | :--- | ---: |"] + [f"| {esc(a)} | {esc(b)}, {esc(d)} | {m} |" for (a, b, d), m in h] + [""]
    if tr:
        tr.sort(key=lambda t: (t["randomized"] != "1", "".join(chr(255-ord(x)) for x in t["start"])))
        L += ["## Studies running now", "", "Randomized studies first: they give the strongest proof."] + [""] + [f"- [{esc(t['title'])}](https://clinicaltrials.gov/study/{t['nct_id']}), {esc(t['sponsor'])}{', randomized' if t['randomized'] == '1' else ''}" for t in tr[:20]] + ([f"- and {len(tr)-20} more on the [map](../map.html)"] if len(tr) > 20 else []) + [""]
    if kk:
        kk.sort(key=lambda k: (not ok(k), -int(k["cited"] or 0)))
        L += ["## Open code", "", "Code with a licence first, because only that can be reused freely.", "", "| Code | Paper | Year | Licence |", "| :--- | :--- | ---: | :--- |"] + [f"| [{esc(k['repo'])}](https://github.com/{k['repo']}) | {'['+esc(k['paper_title'])+'](https://doi.org/'+k['doi'].replace('(', '%28').replace(')', '%29')+')' if k['doi'] else esc(k['paper_title'])} | {k['year']} | {k['licence']} |" for k in kk[:25]] + ([f"\n{len(kk)-25} more in [`code.csv`](../data/code.csv)."] if len(kk) > 25 else []) + [""]
    if dd:
        dd.sort(key=lambda d: -int(d["cited"] or 0))
        L += ["## Open datasets", ""] + [f"- [{esc(d['title'])}](https://doi.org/{d['doi']}), {d['year']}" + (f", {int(d['people']):,} {d['people_word']}" if d["people"] else "") for d in dd[:20]] + ([f"- and {len(dd)-20} more in [`datasets.csv`](../data/datasets.csv)"] if len(dd) > 20 else []) + [""]
    else: L += ["## Open datasets", "", "None found. That is a gap worth filling.", ""]
    (out/f"{slug(n)}.md").write_text("\n".join(L), encoding="utf-8")
# ---- README blocks
lay = lambda k, s: all(x in k["layers"] for x in s)
n3 = sum(lay(k, "123") for k in P); lic = sum(k["licence"] == "None found" for k in P); ppl = [int(d["people"]) for d in D if d["people"]]
B = {"numbers": f"**{len(running):,} studies running now. {len(P):,} open projects, each from a published paper. {len(D)} open datasets. {nat} countries.**",
 "gaps": "| Specialty | Studies running | Open projects | Open datasets |\n| :--- | ---: | ---: | ---: |\n" + "\n".join(f"| [{n}](specialties/{slug(n)}.md) | {cnt[n][1]} | {cnt[n][2]} | {cnt[n][4]} |" for n in sorted(names, key=lambda n: -cnt[n][1])),
 "layers": f"Of the {len(P):,} projects, {100*sum(lay(k, '12') for k in P)/len(P):.0f}% mention a prediction and the reasons for it. Only **{n3}** ({100*n3/len(P):.0f}%) also put the answer into words. And **{lic}** ({100*lic/len(P):.0f}%) have no licence we could find, so nobody may build on them without asking."}
R = (ROOT/"README.md").read_text(encoding="utf-8")
for k, v in B.items():
    a, b = f"<!-- auto:{k} -->", f"<!-- /auto:{k} -->"
    if R.count(a) != 1 or R.count(b) != 1: sys.exit(f"README.md needs one {a} … {b}")
    R = R[:R.index(a)+len(a)]+"\n"+v+"\n"+R[R.index(b):]
(ROOT/"README.md").write_text(R, encoding="utf-8")
print(f"{len(T)} studies, {len(running)} running, {len(C)} cities, {nat} countries; {len(P)} papers with code, {lic} no licence, {n3} all layers; {len(D)} datasets, median people {statistics.median(ppl):.0f} of {len(ppl)}; choose {choose}/{total}; fewest {rank[:6]}; most {rank[-5:]}")

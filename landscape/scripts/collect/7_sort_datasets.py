import json,re,collections
from classify import classify
C=collections.Counter
D=json.load(open("ds.json"))
c=lambda s:re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',s or '')).strip()
BAD=re.compile(r"single.cell|transcriptom|proteom|genom|RNA|lipidom|metabolom|microbio|mice|mouse|\brat\b|SARS-ANI|cytopath|antibiotic resistance genes|sequenc|healthy volunteer|molecul|methylation|protein|animal|zebrafish|macaque|porcine|bacteria|in vitro|cell line|ligand|plasmid|wastewater|mosquito|synthetic, maturation|correction",re.I)
OPEN=re.compile(r"publicly|freely|open.access|open dataset|available|we present|we introduce|released|repository|dataset|data set|database",re.I)
MIM=re.compile(r"association|mortality|nomogram|predict(?:ion|ing|ive|or)|retrospective|relationship|effect of|analysis|risk of|risk factor|impact|prognos",re.I)
out=[]
for i,d in enumerate(D):
    t=c(d["title"]);a=c(d["abstractText"])
    if BAD.search(t) or not re.search(r"dataset|data set|database|cohort|benchmark|collection|databank|registry",t,re.I): continue
    if not (d["doi"] or "").lower().startswith(("10.1038/s41597","10.1038/sdata")): continue
    n=[(int(x.replace(",","")),u) for x,u in re.findall(r"(\d[\d,]*)\s+(?:[a-z\-]+\s){0,3}?(patients|participants|subjects|individuals|children|women|men|infants|neonates|people|volunteers|adults|admissions)",a) if x.replace(",","").isdigit()]
    n=[z for z in n if not(1990<=z[0]<=2027) and z[0]>4]
    out.append(dict(title=t.rstrip("."),doi=d["doi"],year=d["pubYear"],cited=d["citedByCount"] or 0,n=max(n)[0] if n else None,unit=max(n)[1] if n else "",spec=classify(t,a[:700]),abs=a))
json.dump(out,open("datasets_auto.json","w"))
print(len(out),sum(o["n"] is not None for o in out),"unsorted",sum(not o["spec"] for o in out)); print(C(s for o in out for s in o["spec"]).most_common())
import random; random.seed(5)
for o in random.sample(out,30): print(o["n"],o["unit"],"|",o["title"][:105],o["spec"])

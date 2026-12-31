import json,re,collections
from classify import classify
C=collections.Counter
R=json.load(open("repos.json"));P=json.load(open("epmc.json"))
clean=lambda s:re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',s or '')).strip()
L1=re.compile(r"predict|classif|detect|segment|risk score|risk strat|prognos|machine.learning|deep.learning|neural net|diagnos|foundation model",re.I)
L2=re.compile(r"explainab|explanation|interpretab|\bSHAP\b|\bLIME\b|saliency|grad-?cam|counterfactual|attribution|uncertainty|conformal|calibrat|concept bottleneck|transparen|nomogram|attention map|rationale",re.I)
X2=re.compile(r"explainab|\bSHAP\b|\bLIME\b|saliency|grad-?cam|counterfactual|feature attribution|conformal|uncertainty (?:quant|estim)|concept bottleneck|interpretab",re.I)
L3=re.compile(r"language model|\bLLMs?\b|chat-?gpt|gpt-?[345]|\bllama|natural language (?:generat|explan)|report generation|clinical notes|natural language process|retrieval.augmented|chatbot|free.text",re.I)
CL=re.compile(r"patient|clinic|hospital|diagnos|disease|cancer|medical",re.I)
GUI=re.compile(r"decision support|web (?:app|tool|server|calculator)|online calculator|point.of.care|bedside|graphical user interface|user.friendly",re.I)
VAL=re.compile(r"external(?:ly)? validat|prospective|multi-?cent(?:er|re)|independent (?:cohort|test|valid)|external (?:cohort|test)",re.I)
BIO=re.compile(r"\bcell[- ]type|single-cell|protein (?:struct|interact|language)|drug (?:discovery|repurpos|respon|target)|gene expression|transcriptom|\bpeptide|molecul|metabolom|microbiom|mutation effect|binding|proteom",re.I)
out=[]
for k,d in R.items():
    if not d.get("alive"): continue
    ps=[P[i] for i in d["papers"]]
    core=d.get("core")
    if not ps and not core: continue
    p=max(ps,key=lambda p:p.get("citedByCount") or 0) if ps else None
    ti=clean(p["title"]) if p else ""; ab=clean(p.get("abstractText")) if p else ""
    e=dict(repo=d["repo"],url="https://github.com/"+d["repo"],licence=d["license"] or "None found",title=ti,doi=(p or {}).get("doi") or "",year=(p or {}).get("pubYear") or "",cited=(p or {}).get("citedByCount") or 0,papers=len(ps),core=bool(core))
    if core:
        _,l,desc=core.split("|"); e["layers"]=[int(l)] if l.isdigit() else []; e["what"]=desc; e["kind"]="guideline" if l=="G" else "foundation"; e["spec"]=[];
        if not ti: pass
    else:
        x=ti+". "+ab
        if BIO.search(ti) or (len(BIO.findall(x))>=3): continue
        e["layers"]=[n for n,r in((1,L1),(2,X2),(3,L3)) if r.search(x)]; e["what"]=""; e["kind"]="paper"; e["spec"]=classify(ti,ab[:900])
        e["tool"]=bool(GUI.search(x)); e["tested"]=bool(VAL.search(x))
    out.append(e)
json.dump(out,open("code.json","w"))
pp=[e for e in out if e["kind"]=="paper"]
print("checked",len(R),"alive",sum(d.get("alive",False) for d in R.values()),"kept",len(out),"papers",len(pp),"core",len(out)-len(pp), "core missing",[d["repo"] for d in R.values() if d.get("core") and not d.get("alive")])
print("layers",C(tuple(e["layers"]) for e in pp).most_common()); print("licence",C(e["licence"] for e in pp).most_common())
print("tool",sum(e["tool"] for e in pp),"tested",sum(e["tested"] for e in pp))
print(C(s for e in pp for s in e["spec"]).most_common()); print("years",sorted(C(e["year"] for e in pp).items())[-8:])
t=[e for e in pp if e["layers"]==[1,2,3]]; print("ALL THREE",len(t))
for e in sorted(t,key=lambda e:-e["cited"]): print(e["year"],e["cited"],e["licence"],e["repo"],"|",e["title"][:110],e["spec"])

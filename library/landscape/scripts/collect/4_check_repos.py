import json,re,subprocess,concurrent.futures as cf,os
repos={}
P=json.load(open("epmc.json"))
for i,p in enumerate(P):
    a=re.sub(r'<[^>]+>','',p.get("abstractText",""))
    for o,r in re.findall(r'github\.com/\s?([A-Za-z0-9][A-Za-z0-9-]*)/([A-Za-z0-9_.-]+)',a):
        r=re.sub(r'(\.git)?\.*$','',r); repos.setdefault((o+"/"+r).lower(),{"repo":o+"/"+r,"papers":[]})["papers"].append(i)
for l in open("core.txt"):
    n=l.split("|")[0]; repos.setdefault(n.lower(),{"repo":n,"papers":[]})["core"]=l.strip()
def lic(t):
    h=t[:3000].lower()
    for k,v in [("gnu affero","AGPL"),("gnu lesser","LGPL"),("gnu general public","GPL"),("apache license","Apache-2.0"),("mozilla public","MPL-2.0"),("creative commons","CC"),("attribution-noncommercial","CC-NC"),("permission is hereby granted, free of charge","MIT"),("redistribution and use in source and binary","BSD"),("cc0","CC0"),("the unlicense","Unlicense")]:
        if k in h: return "CC-NC" if v=="CC" and "noncommercial" in h.replace("-","") else v
    return "Other"
def get(u):
    r=subprocess.run(["curl","-sS","-m","25","-w","\n%{http_code}",u],capture_output=True,text=True,errors="replace").stdout
    b,_,c=r.rpartition("\n"); return c,b
def one(k):
    d=repos[k]; base=f"https://raw.githubusercontent.com/{d['repo']}/HEAD/"
    d["alive"]=False;d["license"]="";d["readme"]=""
    for f in("README.md","readme.md","README.rst","README"):
        c,b=get(base+f)
        if c=="200": d["alive"]=True; d["readme"]=b[:6000]; break
    for f in("LICENSE","LICENSE.md","LICENSE.txt","LICENCE","COPYING","license","License","LICENSE-CODE.md","LICENSE.rst"):
        c,b=get(base+f)
        if c=="200": d["alive"]=True; d["license"]=lic(b); break
    if not d["alive"]:
        r=subprocess.run(["git","ls-remote",f"https://github.com/{d['repo']}","HEAD"],capture_output=True,text=True,timeout=60,env={**os.environ,"GIT_TERMINAL_PROMPT":"0"}); d["alive"]="HEAD" in r.stdout; d["note"]=(r.stderr or "")[-120:]
    return k
with cf.ThreadPoolExecutor(8) as ex:
    for n,f in enumerate(cf.as_completed([ex.submit(one,k) for k in repos])):
        try: f.result()
        except Exception as e: print(e)
        if n%300==0: print(n,flush=True)
json.dump(repos,open("repos.json","w")); print(len(repos),sum(d.get("alive",False) for d in repos.values()))

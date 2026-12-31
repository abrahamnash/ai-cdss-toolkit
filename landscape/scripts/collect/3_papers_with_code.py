import json,re,subprocess,time,sys
q='ABSTRACT:"github.com" AND (ABSTRACT:"deep learning" OR ABSTRACT:"machine learning" OR ABSTRACT:"language model" OR ABSTRACT:"language models" OR ABSTRACT:"artificial intelligence" OR ABSTRACT:"neural network" OR ABSTRACT:"decision support" OR ABSTRACT:"prediction model" OR ABSTRACT:"risk score" OR ABSTRACT:"explainable") AND (ABSTRACT:"patients" OR ABSTRACT:"clinical" OR ABSTRACT:"clinicians" OR ABSTRACT:"hospital")'
cur="*";R=[]
while 1:
    r=subprocess.run(["curl","-sS","-m","120","-G","https://www.ebi.ac.uk/europepmc/webservices/rest/search","--data-urlencode","query="+q,"-d","format=json","-d","resultType=core","-d","pageSize=500","--data-urlencode","cursorMark="+cur],capture_output=True,text=True).stdout
    if not r.startswith("{"): print(r[:300]); break
    d=json.loads(r); x=d["resultList"]["result"]; R+=x
    if not x or d.get("nextCursorMark") in (None,cur): break
    cur=d["nextCursorMark"]; time.sleep(1)
json.dump(R,open("epmc.json","w")); print(d["hitCount"],len(R))
repos={}
for p in R:
    for m in re.findall(r'github\.com/\s?([A-Za-z0-9_-]+)/([A-Za-z0-9_.-]+)',p.get("abstractText","")): repos.setdefault((m[0]+"/"+m[1].rstrip(".").removesuffix(".git")).lower(),[]).append(p["title"][:80])
print(len(repos))

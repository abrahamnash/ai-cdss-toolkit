import json,subprocess,time
qs={"scidata":'JOURNAL:"Sci Data" AND (TITLE:"dataset" OR TITLE:"database" OR TITLE:"data set" OR TITLE:"cohort" OR TITLE:"benchmark" OR TITLE:"collection") AND (ABSTRACT:"patients" OR ABSTRACT:"clinical" OR ABSTRACT:"hospital")',
"named":'TITLE:("MIMIC-IV" OR "MIMIC-CXR" OR "eICU Collaborative" OR "HiRID" OR "AmsterdamUMCdb" OR "PTB-XL" OR "CheXpert" OR "UK Biobank" OR "EHRSHOT" OR "INSPIRE, a publicly" OR "MIMIC-III" OR "VitalDB" OR "PadChest" OR "HAM10000" OR "BRSET" OR "Zigong" OR "MC-MED" OR "MIMIC-IV-ED") AND (TITLE:"dataset" OR TITLE:"database" OR TITLE:"freely" OR TITLE:"publicly")'}
R={}
for k,q in qs.items():
    cur="*"
    while 1:
        r=subprocess.run(["curl","-sS","-m","120","-G","https://www.ebi.ac.uk/europepmc/webservices/rest/search","--data-urlencode","query="+q,"-d","format=json","-d","resultType=core","-d","pageSize=500","--data-urlencode","cursorMark="+cur],capture_output=True,text=True).stdout
        d=json.loads(r); x=d["resultList"]["result"]
        for p in x: R[p["id"]]={a:p.get(a) for a in("id","doi","title","pubYear","abstractText","journalTitle","citedByCount","isOpenAccess")}
        if not x or d.get("nextCursorMark") in (None,cur): break
        cur=d["nextCursorMark"]; time.sleep(1)
    print(k,d["hitCount"],len(R))
json.dump(list(R.values()),open("ds.json","w"))

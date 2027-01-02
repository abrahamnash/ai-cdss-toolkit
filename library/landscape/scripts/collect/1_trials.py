"""Download registered trials of clinical AI, with their sites, from ClinicalTrials.gov."""
import json,subprocess,time,urllib.parse
T='"artificial intelligence" OR "machine learning" OR "deep learning" OR "language model" OR "neural network" OR "decision support" OR ChatGPT OR "AI-assisted" OR "AI-based" OR "AI-powered" OR "AI-enabled"'
F="NCTId|BriefTitle|OverallStatus|StartDate|StudyType|EnrollmentCount|LeadSponsorName|LeadSponsorClass|Condition|InterventionName|InterventionType|LocationFacility|LocationCity|LocationState|LocationCountry|LocationGeoPoint|HasResults|DesignAllocation|BriefSummary"
out={}
for k in("query.titles","query.intr"):
    tok=None
    while 1:
        p={k:T,"pageSize":1000,"fields":F,"countTotal":"true"}
        if tok:p["pageToken"]=tok
        r=subprocess.run(["curl","-sS","-m","180","https://clinicaltrials.gov/api/v2/studies?"+urllib.parse.urlencode(p)],capture_output=True,text=True).stdout
        if not r.startswith("{"): raise SystemExit(r[:300])
        d=json.loads(r); time.sleep(1)
        if not tok: print(k,d.get("totalCount"))
        for s in d["studies"]: out[s["protocolSection"]["identificationModule"]["nctId"]]=s
        tok=d.get("nextPageToken")
        if not tok: break
json.dump(list(out.values()),open("trials_raw.json","w")); print(len(out))

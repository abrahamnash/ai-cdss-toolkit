import json,re,collections,random
from classify import classify
D=json.load(open('trials_raw.json'));C=collections.Counter
def g(s,*k):
    for x in k: s=(s or {}).get(x)
    return s
AI=re.compile(r"artificial intellig|artifical intell|machine.learn|deep.learn|language model|neural net|\bLLMs?\b|chat-?gpt|gpt-?4|\bAI\b|\bAI-|\bCADe\b|computer.aided|computer vision|decision support|predictive (?:model|algor)|prediction (?:model|algor|tool)|risk prediction|algorithm|chatbot|natural language|automated (?:detect|diagn|analy|segment|read)|intelligent",re.I)
NOT=re.compile(r"\b(?:students?|curricul|knowledge,? attitude|attitudes?|perceptions?|flipped|systematic review|meta-analys|delphi|survey|questionnaire|teaching|patient decision aid|decision aid\b|SYNERGY-AI|education of)\b",re.I)
T=[]
for s in D:
    p=s["protocolSection"]; ti=g(p,"identificationModule","briefTitle") or ""; iv=[i.get("name","") for i in g(p,"armsInterventionsModule","interventions") or []]
    x=ti+" ; "+" ; ".join(iv)
    if not AI.search(x) or NOT.search(ti) or re.search(r"education|animated art|virtual patient|learning point|resoning training",ti+" ; ".join(g(p,"conditionsModule","conditions") or []),re.I): continue
    st=g(p,"statusModule","overallStatus")
    if st in("WITHDRAWN","NO_LONGER_AVAILABLE"): continue
    L=[l for l in g(p,"contactsLocationsModule","locations") or []]
    T.append(dict(id=g(p,"identificationModule","nctId"),title=ti,iv=iv[:4],status=st,start=(g(p,"statusModule","startDateStruct","date") or "")[:7],type=g(p,"designModule","studyType"),rand=g(p,"designModule","designInfo","allocation")=="RANDOMIZED",n=g(p,"designModule","enrollmentInfo","count"),sponsor=g(p,"sponsorCollaboratorsModule","leadSponsor","name"),cls=g(p,"sponsorCollaboratorsModule","leadSponsor","class"),cond=g(p,"conditionsModule","conditions") or [],res=s.get("hasResults"),spec=classify(ti," ; ".join((g(p,"conditionsModule","conditions") or [])[:6]),w=2),
      loc=[[l.get("facility") or "",l.get("city") or "",l.get("country") or "",*( [round(l["geoPoint"]["lat"],3),round(l["geoPoint"]["lon"],3)] if l.get("geoPoint") else [None,None])] for l in L]))
json.dump(T,open("trials.json","w"))
print(len(T),"kept",sum(not t["spec"] for t in T),"unsorted")
print(C(x for t in T for x in t["spec"]).most_common())
run=[t for t in T if t["status"] in("RECRUITING","ACTIVE_NOT_RECRUITING","ENROLLING_BY_INVITATION")]
print("running",len(run),"rand",sum(t["rand"] for t in T),"rand running",sum(t["rand"] for t in run))
random.seed(3)
for t in random.sample(T,40): print(t["title"][:95],"|",t["cond"][:2],"->",t["spec"])
print("--unsorted"); 
for t in random.sample([t for t in T if not t["spec"]],20): print(t["title"][:100],t["cond"][:3])

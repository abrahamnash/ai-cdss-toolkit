import json,re,html
H=json.load(open('hits.json')); OPEN=['Dryad','Zenodo','Dataverse','Mendeley Data','Figshare','LSHTM Data Compass','openICPSR','OSF']
AN=re.compile(r'\b(piglets?|pigs?|broilers?|hens?|chickens?|cattle|cows?|calves|sheep|goats?|lambs?|dogs?|cats?|horses?|mice|mouse|rats?|fish|rabbits?|dairy|livestock|poultry|laying|ewes?|canine|feline|bovine|equine|plants?|crops?)\b',re.I)
def ok(v):
    t=set(v['tags']); link='+doi' in t or '+osf' in t or 'Dryad' in t or 'LSHTM Data Compass' in t
    return link and any(x in t for x in OPEN) and not t&{'-promise','-noconsent','-protocol','_request','_restricted'} and not re.search(r'protocol|systematic review|meta-analy',v['title'],re.I) and not (AN.search(v['title']) and 'Humans' not in v['mesh'])
K={k:v for k,v in H.items() if ok(v)}
TR=[k for k in K if 'trial' in K[k]['sets']]; HO=[k for k in K if 'trial' not in K[k]['sets']]
if __name__=='__main__':
    import random,collections as C; print(len(K),'trials',len(TR),'hospital',len(HO)); print(C.Counter(next(x for x in OPEN if x in K[k]['tags']) for k in TR),C.Counter(next(x for x in OPEN if x in K[k]['tags']) for k in HO))
    random.seed(99); old=set(json.load(open('sample.json'))); s=random.sample([k for k in TR if K[k]['oa']=='Y' and k not in old],9)+random.sample([k for k in HO if K[k]['oa']=='Y' and k not in old],6); json.dump(s,open('sample2.json','w'))
    for k in random.sample(TR,25): print(k,K[k]['title'][:130])
    print('--'); 
    for k in random.sample(HO,20): print(k,K[k]['title'][:130])

exec(open('epmc_search.py').read().split("if __name__")[0])
H=json.load(open('hits.json')); byid={v['pmid']:v for v in H.values() if v['pmid']}; byp={v['pmcid']:v for v in H.values() if v['pmcid']}
R='(PUB_TYPE:"Randomized Controlled Trial" OR PUB_TYPE:"Pragmatic Clinical Trial" OR PUB_TYPE:"Equivalence Trial")'; HO='(ABSTRACT:("electronic health records" OR "electronic medical records" OR "hospital records" OR "medical records" OR "intensive care unit" OR "emergency department" OR "hospitalized patients" OR "hospitalised patients" OR "perioperative" OR "retrospective cohort")) AND HAS_FT:y'
RE='DATA_AVAILABILITY:(dryad OR zenodo OR osf.io OR figshare OR "mendeley data" OR dataverse OR datashare OR "data compass" OR "data.mendeley.com" OR openicpsr)'
T={'+doi':'("10.5061" OR "10.5281" OR "10.17605" OR "10.6084" OR "10.17632" OR "10.7910" OR "10.17037" OR "10.5061/dryad" OR "10.5281/zenodo" OR "zenodo.org/record" OR "zenodo.org/records")',
 '+osf':'("https://osf.io" OR "osf.io")','-promise':'("will be" OR "after publication" OR "upon publication" OR "upon acceptance")','-noconsent':'("consent was not" OR "did not consent" OR "not obtained" OR "aggregate data" OR "aggregated data")',
 '+indiv':'("deidentified" OR "de-identified" OR "anonymised" OR "anonymized" OR "individual participant" OR "individual patient" OR "participant level" OR "patient level" OR "raw data" OR "underlying data" OR "minimal data set" OR "minimal dataset" OR dataset OR datasets)','-supponly':'("supplementary material" OR "supplemental material" OR "supplementary figures")'}
for v in H.values(): v['tags']=[t for t in v['tags'] if t[0] not in '+-']
def run(t,full):
    cur='*'; n=0
    while 1:
        r=find(full,pageSize=1000,resultType='lite',cursorMark=cur); L=r['resultList']['result']
        for a in L:
            v=byp.get(a.get('pmcid')) or byid.get(a.get('pmid'))
            if v is not None and t not in v['tags']: v['tags'].append(t); n+=1
        nx=r.get('nextCursorMark')
        if not L or nx==cur: return n
        cur=nx
for t,q in T.items():
    for b in (R,HO): print(t,b[:10],run(t,f'{b} AND {RE} AND DATA_AVAILABILITY:{q}'),flush=True)
for b in (R,HO): print('-animal',run('-animal',f'{b} AND {RE} AND (MESH:Animals NOT MESH:Humans)'),'| protocol',run('-protocol',f'{b} AND {RE} AND (TITLE:protocol OR PUB_TYPE:"clinical trial protocol")'))
json.dump(H,open('hits.json','w'))
S=json.load(open('sample.json'))
for k in S[:17]: print(k,H[k]['tags'])

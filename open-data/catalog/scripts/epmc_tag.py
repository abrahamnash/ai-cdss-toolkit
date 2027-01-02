exec(open('epmc_search.py').read().split("if __name__")[0])
H=json.load(open('hits.json'))
R='(PUB_TYPE:"Randomized Controlled Trial" OR PUB_TYPE:"Pragmatic Clinical Trial" OR PUB_TYPE:"Equivalence Trial")'; HO='(ABSTRACT:("electronic health records" OR "electronic medical records" OR "hospital records" OR "medical records" OR "intensive care unit" OR "emergency department" OR "hospitalized patients" OR "hospitalised patients" OR "perioperative" OR "retrospective cohort")) AND HAS_FT:y'
T={'Dryad':'dryad','Zenodo':'zenodo','OSF':'osf.io','Figshare':'figshare','Mendeley Data':'("mendeley data" OR "data.mendeley.com" OR "10.17632")','Dataverse':'dataverse','Edinburgh DataShare':'"datashare.ed.ac.uk"','LSHTM Data Compass':'("data compass" OR "datacompass")','openICPSR':'openicpsr','Vivli':'vivli','YODA':'yoda','BioLINCC':'biolincc','ClinicalStudyDataRequest':'clinicalstudydatarequest','Project Data Sphere':'("project data sphere" OR projectdatasphere)','NIDDK repository':'(niddk AND repository)',
 '_request':'("upon request" OR "on request" OR "reasonable request" OR "contact the corresponding author")','_code':'("analysis code" OR "source code" OR "code is available" OR "statistical code")','_restricted':'("cannot be shared" OR "not publicly available" OR "ethical restrictions" OR "data use agreement" OR "data sharing agreement")','_open':'("publicly available" OR "openly available" OR "freely available" OR "are available at" OR "are available from" OR "can be found at" OR "deposited" OR "are available in")','_supp':'"supporting information files"'}
for v in H.values(): v['tags']=[]
byid={v['pmid']:v for v in H.values() if v['pmid']}; byp={v['pmcid']:v for v in H.values() if v['pmcid']}
for t,q in T.items():
    for base in (R,HO):
        if base==HO and t in('Vivli','YODA','BioLINCC','ClinicalStudyDataRequest','Project Data Sphere','NIDDK repository'): continue
        full=f'{base} AND DATA_AVAILABILITY:{q}'+('' if t[0]!='_' else ' AND DATA_AVAILABILITY:(dryad OR zenodo OR osf.io OR figshare OR "mendeley data" OR dataverse OR datashare OR "data compass" OR "data.mendeley.com" OR openicpsr OR "data.bris" OR researchdata OR vivli OR yoda OR biolincc OR clinicalstudydatarequest OR "project data sphere" OR niddk)')
        cur='*'; n=0
        while 1:
            r=find(full,pageSize=1000,resultType='lite',cursorMark=cur); L=r['resultList']['result']
            for a in L:
                v=byp.get(a.get('pmcid')) or byid.get(a.get('pmid'))
                if v is not None and t not in v['tags']: v['tags'].append(t); n+=1
            nx=r.get('nextCursorMark')
            if not L or nx==cur: break
            cur=nx
        print(t,'trials' if base==R else 'hospital',n,flush=True)
json.dump(H,open('hits.json','w'))

exec(open('epmc_search.py').read().split("if __name__")[0])
import re,os,html,time
R='(PUB_TYPE:"Randomized Controlled Trial" OR PUB_TYPE:"Pragmatic Clinical Trial" OR PUB_TYPE:"Equivalence Trial")'
REPO='(dryad OR zenodo OR osf.io OR figshare OR "mendeley data" OR dataverse OR datashare OR "data compass" OR "data.mendeley.com" OR "openicpsr" OR "data.bris" OR "researchdata")'
Q={'trial':f'{R} AND DATA_AVAILABILITY:{REPO}',
 'request':f'{R} AND DATA_AVAILABILITY:(vivli OR yoda OR biolincc OR clinicalstudydatarequest OR "project data sphere" OR niddk)',
 'hospital':f'DATA_AVAILABILITY:{REPO} AND (ABSTRACT:("electronic health records" OR "electronic medical records" OR "hospital records" OR "medical records" OR "intensive care unit" OR "emergency department" OR "hospitalized patients" OR "hospitalised patients" OR "perioperative" OR "retrospective cohort")) AND HAS_FT:y NOT PUB_TYPE:"Randomized Controlled Trial" NOT PUB_TYPE:"systematic review" NOT TITLE:(protocol OR meta-analysis OR review)'}
out=json.load(open('hits.json')) if os.path.exists('hits.json') else {}
for s,q in Q.items():
    cur='*'; n=0
    while 1:
        r=find(q,pageSize=500,resultType='core',cursorMark=cur); L=r['resultList']['result']
        for a in L:
            k=a.get('pmcid') or a['id']; d=out.setdefault(k,dict(pmid=a.get('pmid'),pmcid=a.get('pmcid'),doi=a.get('doi'),title=a.get('title'),year=a.get('pubYear'),journal=(a.get('journalInfo') or {}).get('journal',{}).get('title'),abs=a.get('abstractText','')[:2500],oa=a.get('isOpenAccess'),types=(a.get('pubTypeList') or {}).get('pubType'),mesh=[m['descriptorName'] for m in (a.get('meshHeadingList') or {}).get('meshHeading',[])],cited=a.get('citedByCount'),sets=[])); 
            if s not in d['sets']: d['sets'].append(s)
        n+=len(L); nx=r.get('nextCursorMark')
        if not L or nx==cur: break
        cur=nx
    print(s,r['hitCount'],n,flush=True)
json.dump(out,open('hits.json','w'))
print(len(out),'papers; with full text id',sum(bool(v['pmcid']) for v in out.values()),'open',sum(v['oa']=='Y' for v in out.values()))

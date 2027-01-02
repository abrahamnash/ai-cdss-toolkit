# Europe PMC client: the folder of the gene and protein lookup skill that supplies kernel.py
import os; SKILL_DIR=os.environ['SKILL_DIR']
exec(open(SKILL_DIR+"/kernel.py").read())
import json,science_skill_client as ssc
cj=json.load(open(SKILL_DIR+"/client.json")); title=next(k for k,v in cj['sites'].items() if 'europe' in k.lower()); C=ssc.Client(title,decompress=False)
def find(q,**k): return C.get_json("/europepmc/webservices/rest/search",query=dict(query=q,format="json",**k))
if __name__=='__main__':
    R='PUB_TYPE:"Randomized Controlled Trial"'
    for n,q in {'rct dryad':R+' AND DATA_AVAILABILITY:dryad','rct zenodo':R+' AND DATA_AVAILABILITY:zenodo','rct osf':R+' AND DATA_AVAILABILITY:osf.io','rct figshare':R+' AND DATA_AVAILABILITY:figshare','rct mendeley':R+' AND DATA_AVAILABILITY:"mendeley data"','rct dataverse':R+' AND DATA_AVAILABILITY:dataverse','rct github':R+' AND DATA_AVAILABILITY:github','rct vivli':R+' AND DATA_AVAILABILITY:vivli','rct yoda':R+' AND DATA_AVAILABILITY:yoda','rct SI':R+' AND DATA_AVAILABILITY:"supporting information files"','rct datashare':R+' AND DATA_AVAILABILITY:(datashare OR "data compass")',
      'rct dryad anywhere':R+' AND "datadryad.org"','rct zenodo anywhere':R+' AND "10.5281/zenodo"','ehr':'DATA_AVAILABILITY:(zenodo OR dryad OR figshare OR "mendeley data" OR dataverse) AND ABSTRACT:("electronic health records" OR "medical records" OR "hospital records")'}.items():
        try: print(n,find(q,pageSize=1,resultType='idlist')['hitCount'])
        except Exception as e: print(n,type(e).__name__,str(e)[:300]); break

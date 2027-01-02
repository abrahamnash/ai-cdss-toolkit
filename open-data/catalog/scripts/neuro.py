import json,subprocess,concurrent.futures as F
# dataset numbers run ds000001..ds007xxx; the description file is public
ids=set()
import urllib.request
def names():
    for p in range(1,11):
        o=subprocess.run(['gh','api',f'search/repositories?q=org:OpenNeuroDatasets+fork:true&per_page=100&page={p}&sort=updated'],capture_output=True,text=True)
        try: ids.update(i['name'] for i in json.loads(o.stdout)['items'])
        except Exception: pass
names(); print('from search',len(ids)); ids|={f'ds{n:06d}' for n in range(1,500)}|{f'ds{n:06d}' for n in range(1000,7600)}
out={}
def g(i):
    for b in ('main','master'):
        r=subprocess.run(['curl','-s','-f','-m','15',f'https://raw.githubusercontent.com/OpenNeuroDatasets/{i}/{b}/dataset_description.json'],capture_output=True)
        if r.returncode==0:
            try: d=json.loads(r.stdout.decode('utf-8','ignore').lstrip('\ufeff')); return i,(str(d.get('Name') or '')[:200],str(d.get('License') or ''),str(d.get('DatasetType') or ''))
            except Exception: return i,('','','')
        if r.returncode!=22: return i,None
    return i,None
with F.ThreadPoolExecutor(40) as e:
    for i,v in e.map(g,sorted(ids)):
        if v: out[i]=v
json.dump(out,open('openneuro.json','w'),ensure_ascii=False); import collections as C; print(len(out),C.Counter(v[1] for v in out.values()).most_common(6))

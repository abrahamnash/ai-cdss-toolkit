import json,csv,collections,re,sys,pathlib,subprocess,time
OUT=pathlib.Path('..'); (OUT/'scripts').mkdir(parents=True,exist_ok=True)
P,T=json.load(open('sorted.json')); R=json.load(open('repos.json')); W=json.load(open('tools.json')); H=json.load(open('hunt.json'))
LABS=[l.rstrip('\n').split('|') for l in open('labs.txt')]; TI={a:(b,c) for a,b,c in T}
low={k.lower():dict(name=k,lic=v['lic'],up=v['up'],stars=v['stars'],d=v['d'],lab=v['lab']) for k,v in R.items()}; low.update({k:dict(name=v['name'],lic=v['lic'],up=v['up'],stars=v['stars'],d=v['d'],lab='') for k,v in W.items() if k not in low}); low.update({k.lower():dict(name=k,lic=v['lic'],up=v['up'],stars=v['stars'],d=v['d'],lab='') for k,v in H.items() if k.lower() not in low}); low['mapie']=low['scikit-learn-contrib/mapie']
use=lambda l: 'Any use, with credit' if l in('MIT','Apache-2.0','BSD-3-Clause','BSD-2-Clause','ISC','Unlicense','CC0-1.0','CC-BY-4.0','BSL-1.0') else 'Any use, but share your changes' if re.match('A?L?GPL|MPL|EPL|CECILL',l or '') else 'No licence: ask first' if not l else 'Read the licence'
with open(OUT/'projects.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n'); w.writerow('project lab technique scaffolds what_the_authors_say licence can_i_build_on_it last_change stars language archived link'.split())
    for o in sorted(P,key=lambda o:(o['lab'],-o['stars'])): w.writerow([o['repo'],o['lab'],o['tech'],'; '.join(o['scaf'].split()),re.sub(r'\s+',' ',o['d'])[:200],o['lic'],use(o['lic']),o['up'],o['stars'],o['lang'] or '','yes' if o['arch'] else '',f"https://github.com/{o['repo']}"])
by=collections.defaultdict(list); [by[o['lab']].append(o) for o in P]
S='estimate choose time dose test read allocate check watch chase agree'.split()
rows=[]
for lab,place,country,lead,us in LABS:
    v=by.get(lab,[]); 
    if not v: continue
    sc=collections.Counter(x for o in v for x in o['scaf'].split()); top=[o['repo'] for o in sorted(v,key=lambda o:-o['stars'])[:3]]; rows.append([lab,place,country,lead,len(v),sum(use(o['lic']).startswith('Any use, with') for o in v),max(o['up'] for o in v),'; '.join(top)]+[sc[s] for s in S])
rows.sort(key=lambda r:-r[4])
with open(OUT/'labs.csv','w',newline='') as f: w=csv.writer(f,lineterminator='\n'); w.writerow('lab place country led_by projects free_to_build_on last_change best_known'.split()+S); w.writerows(rows)
pk=[]
for l in open('picks.txt'):
    s,r,why=l.rstrip('\n').split('|'); x=low.get(r.lower())
    if not x:
        d=json.loads(subprocess.run(['gh','api',f'search/repositories?q=repo:{r}'],capture_output=True,text=True).stdout or '{}').get('items') or []; time.sleep(2)
        if not d: print('MISSING',r); continue
        d=d[0]; x=dict(name=d['full_name'],lic=(d['license'] or {}).get('spdx_id') or '',up=d['pushed_at'][:10],stars=d['stargazers_count'],lab='')
    pk.append([s,x['name'],x['lab'],why,x['lic'],use(x['lic']),x['up'],x['stars'],f"https://github.com/{x['name']}"])
with open(OUT/'picks.csv','w',newline='') as f: w=csv.writer(f,lineterminator='\n'); w.writerow('scaffold project lab why licence can_i_build_on_it last_change stars link'.split()); w.writerows(pk)
tt=[]
for l in open('tools.txt'):
    s,n,rs,why=l.rstrip('\n').split('|')
    for r in rs.split():
        x=low.get(r.lower())
        if x and why: tt.append([s,n,why,x['name'],x['lic'],use(x['lic']),x['up'],f"https://github.com/{x['name']}"])
with open(OUT/'other_fields.csv','w',newline='') as f: w=csv.writer(f,lineterminator='\n'); w.writerow('scaffold borrowed_from what_it_gives project licence can_i_build_on_it last_change link'.split()); w.writerows(tt)
print(len(P),len(rows),len(pk),len(tt),collections.Counter(use(o['lic']) for o in P)); print([ (s,sum(s in o['scaf'].split() for o in P)) for s in S])
[print(r[0],r[4],r[7]) for r in rows[:70]]

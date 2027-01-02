import subprocess,json,time,re,os
R=json.load(open('repos.json')) if os.path.exists('repos.json') else {}
done=set(json.load(open('done.json'))) if os.path.exists('done.json') else set(); bad=[]
def s(u):
    for k in range(4):
        r=subprocess.run(['gh','api',u],capture_output=True,text=True)
        try: d=json.loads(r.stdout)
        except Exception: d={}
        if 'items' in d: return d
        if 'rate limit' in (r.stdout+r.stderr).lower() or 'secondary' in (r.stdout+r.stderr).lower(): time.sleep(25); continue
        return {'err':(d.get('message') or r.stderr)[:90]}
    return {'err':'rate'}
for l in open('labs.txt'):
    lab,place,country,lead,us=l.rstrip('\n').split('|')
    for u in re.split(r'[ !]',us):
        if not u or u in done: continue
        for pg in (1,2,3):
            d=s(f'search/repositories?q=user:{u}+fork:false&per_page=100&sort=stars&page={pg}'); time.sleep(2.1)
            if 'err' in d: bad.append((lab,u,d['err'])); break
            for r in d['items']:
                R[r['full_name']]=dict(lab=lab,owner=u,stars=r['stargazers_count'],d=r['description'] or '',lic=(r['license'] or {}).get('spdx_id'),up=(r['pushed_at'] or '')[:10],made=r['created_at'][:10],topics=r.get('topics') or [],arch=r['archived'],lang=r['language'],br=r['default_branch'],size=r['size'])
            if len(d['items'])<100: break
        else: pass
        done.add(u); json.dump(R,open('repos.json','w')); json.dump(sorted(done),open('done.json','w'))
import collections
c=collections.Counter(v['lab'] for v in R.values()); print(len(R)); [print(n,k) for k,n in c.most_common()]; print('BAD',bad)

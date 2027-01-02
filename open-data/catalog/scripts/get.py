import json,subprocess,concurrent.futures as F,re,os
R=json.load(open('repos.json'))
def g(n):
    p='readme/'+n.replace('/','__')+'.md'
    if os.path.exists(p): return
    for f in ('README.md','readme.md','Readme.md','README.rst','README.MD'):
        r=subprocess.run(['curl','-s','-m','25','-f',f'https://raw.githubusercontent.com/{n}/{R[n]["br"]}/{f}'],capture_output=True)
        if r.returncode==0: open(p,'wb').write(r.stdout); return
with F.ThreadPoolExecutor(16) as e: list(e.map(g,R))
H=re.compile(r'physionet|kaggle\.com/(data|comp|c/)|zenodo|figshare|cancerimagingarchive|grand-challenge|openneuro|synapse\.org|huggingface\.co/datasets|dataverse|mendeley|dryad|archive\.ics\.uci|ieee-dataport|osf\.io|nih\.gov|cdc\.gov|who\.int|data\.gov|stanford|drive\.google|ncbi|sleepdata|adni|ukbiobank|aihub|tianchi|codalab|kaggle',re.I)
out=[]
for n in R:
    p='readme/'+n.replace('/','__')+'.md'
    if not os.path.exists(p): continue
    t=open(p,errors='ignore').read(); L=set(re.findall(r'https?://[^\s\)\]>"\'|<]+',t)); h=[l for l in L if H.search(l)]
    out.append((len(h),len(L),n,R[n]['stars'],R[n]['lic'],R[n]['up'],R[n]['d'][:90]))
out.sort(reverse=True); json.dump(out,open('lists.json','w')); print(len(out),sum(o[0]>=8 for o in out),sum(o[0]>=15 for o in out),sum(o[0]>=30 for o in out))
for o in out[:150]: print(*o)

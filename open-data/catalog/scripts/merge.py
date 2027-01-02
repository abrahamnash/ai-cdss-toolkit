import csv,json,re,glob,os,collections as C,urllib.parse as U
csv.field_size_limit(10**8)
TK=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','')
def key(u):
    """one id per dataset for the big hosts, so the same set under many links is counted once"""
    u=u.strip().rstrip(').,;]}>*`'); u=re.sub(r'^http:','https:',u); l=U.unquote(u)
    for p,f in ((r'physionet\.org/(?:content|physiobank/database|pn\d|works)/([a-z0-9-]+)','physionet:%s'),(r'kaggle\.com/(?:c|competitions)/([\w-]+)','kagglec:%s'),(r'kaggle\.com/(?!code|discussions|docs|models)(?:datasets/)?([\w.-]+/[\w.-]+)','kaggle:%s'),
      (r'zenodo\.org/(?:record|records|deposit)/(\d+)','zenodo:%s'),(r'zenodo\.(\d+)','zenodo:%s'),(r'figshare\.[a-z.]*?(\d{5,9})','figshare:%s'),(r'figshare\.com/.*?/(\d{5,9})','figshare:%s'),
      (r'cancerimagingarchive\.net/(?:collection|analysis-result)/([\w-]+)','tcia:%s'),(r'10\.7937/([\w.-]+)','tcia-doi:%s'),(r'huggingface\.co/datasets/([\w.-]+/[\w.-]+)','hf:%s'),(r'([\w-]+)\.grand-challenge\.org','gc:%s'),(r'grand-challenge\.org/challenges/([\w-]+)','gc:%s'),
      (r'openneuro\.org/(?:datasets|crn/datasets)/(ds\d{6})','openneuro:%s'),(r'(syn\d{6,9})','synapse:%s'),(r'data\.mendeley\.com/datasets/([a-z0-9]+)','mendeley:%s'),(r'10\.17632/([a-z0-9]+)','mendeley:%s'),(r'ieee-dataport\.org/(?:[\w-]+/)?([\w-]+)','ieee:%s'),
      (r'10\.21227/([\w-]+)','ieee-doi:%s'),(r'osf\.io/([a-z0-9]{5})','osf:%s'),(r'archive\.ics\.uci\.edu/(?:ml/)?dataset[s]?/(\d+)','uci:%s'),(r'archive\.ics\.uci\.edu/ml/datasets/([\w+%().-]+)','uci:%s'),(r'10\.7910/DVN/(\w+)','dataverse:%s'),(r'10\.5061/dryad\.([\w.]+)','dryad:%s'),
      (r'sleepdata\.org/datasets/(\w+)','sleepdata:%s'),(r'stanfordaimi\.azurewebsites\.net/datasets/([\w-]+)','aimi:%s'),(r'github\.com/([\w.-]+/[\w.-]+)','gh:%s'),(r'doi\.org/(10\.\S+)','doi:%s')):
        m=re.search(p,l,re.I)
        if m: return f%m.group(1).lower().rstrip('/.')
    m=re.match(r'https?://(?:www\.)?([^/]+)(/[^?#]*)?',l)
    return ('web:'+m[1].lower()+(m[2] or '').rstrip('/').lower()) if m else None
HOST=re.compile(r'^(physionet|kaggle|kagglec|zenodo|figshare|tcia|tcia-doi|hf|gc|openneuro|synapse|mendeley|ieee|ieee-doi|osf|uci|dataverse|dryad|sleepdata|aimi):')
D={}
def add(k,name,url,src,**x):
    if not k: return
    r=D.setdefault(k,{'name':C.Counter(),'url':url,'src':set(),'about':'','lic':'','com':'','acc':'','n':'','w':0})
    if name: r['name'][name]+=x.pop('w',1)
    r['src'].add(src)
    for a,v in x.items():
        if v and not r.get(a): r[a]=v
clean=lambda s:re.sub(r'\s+',' ',re.sub(r'<[^>]+>|[*`#]|!\[[^\]]*\]\([^)]*\)|\[([^\]]*)\]\([^)]*\)',lambda m:m.group(1) or ' ',s or '')).strip(' |:-–—').strip()
# 1 radiology hub (CC BY 4.0)
s='JungOhLee/radiology-dataset-hub'
for r in json.load(open('src/JungOhLee__radiology-dataset-hub/data/datasets.json')):
    if r['type']=='repository' or 'human' not in str(r.get('subjects')): continue
    add(key(r['url']),r['name'],r['url'],s,w=5,about=', '.join(x for x in [' + '.join(r.get('modality') or []),', '.join(r.get('organs') or []) or r.get('anatomy') or '',', '.join(r.get('conditions') or [])] if x),lic=r.get('license') or '',com={'allowed':'yes','prohibited':'no','unclear':''}.get(r.get('commercial_use'),''),acc=r.get('access') or '',n=r.get('size') or '',kind='Pictures')
# 2 Imaging-X (MIT)
s='uni-medical/Project-Imaging-X'
for r in json.load(open('src/uni-medical__Project-Imaging-X/skills/project-imaging-x-discovery/datasets.json')):
    if r['url']: add(key(r['url']),r['name'],r['url'],s,w=3,about=', '.join(x for x in (r['modality'],r['structure'],r['diseases']) if x and x!='NA'),acc={'open':'open','registration':'registration','application':'request'}.get(r['access'],''),n=(r['samples'] or '')+' images or scans' if r['samples'] else '',kind='Pictures')
# 3 health data catalogue (MIT)
s='adnanmasood/awesome-healthcare-data'
for r in json.load(open('src/adnanmasood__awesome-healthcare-data/exports/all-datasets.json')):
    if r['category']=='terminologies': continue
    add(key(r['official_page']),r['name'],r['official_page'],s,w=3,about=r['category'].replace('-',' '),acc={'open':'open','registration':'registration','dua':'dua','irb':'request','purchase':'paid'}.get(r['tier'],''),kind='Claims and public health')
# 4 ultrasound atlas (MIT)
s='TIanCat/open-medical-ultrasound-datasets'
for r in csv.DictReader(open('src/TIanCat__open-medical-ultrasound-datasets/datasets.csv',encoding='utf-8')):
    u=r['data_url'] or ('https://doi.org/'+r['data_doi'] if r['data_doi'] else '')
    if u: add(key(u),r['name'],u,s,w=3,about=f"Ultrasound, {r['anatomy_target']}",lic=r['license'],acc={'open':'open','application':'request','registration':'registration'}.get(r['access_level'],''),n=r['scale'],kind='Pictures')
# 5 Amazon open data
s='awslabs/open-data-registry'; MED=re.compile(r'\b(health|medicine|cancer|medical imaging|medical image computing|neuroimaging|brain images|COVID-19|breast cancer|neurophysiology|magnetic resonance imaging)\b',re.I)
for f in glob.glob('src/awslabs__open-data-registry/datasets/*.yaml'):
    t=open(f,errors='ignore').read(); m=re.search(r'^Tags:\n((?:\s*- .*\n?)+)',t,re.M)
    if not m or not MED.search(m[1]): continue
    nm=re.search(r'^Name:\s*(.+)$',t,re.M); li=re.search(r'^License:\s*(.+)$',t,re.M); b=os.path.basename(f)[:-5]; u='https://registry.opendata.aws/'+b+'/'
    add('physionet:'+b if re.search(r'physionet',t,re.I) and b!='physionet' else 'aws:'+b,clean(nm[1].strip('"\'')) if nm else b,u,s,w=3,about=', '.join(re.findall(r'- (.+)',m[1])[:5]),lic=clean(li[1])[:160] if li else '',acc='open',kind='')
# 6 UK health data
s='HDRUK/datasets'; seen=set()
for r in csv.DictReader(open('src/HDRUK__datasets/datasets.v2.csv',encoding='utf-8',errors='ignore')):
    if (r['title'],r['publisher']) in seen: continue
    seen.add((r['title'],r['publisher'])); add('hdruk:'+(r['pid'] or r['id']),r['title'],'https://healthdatagateway.org/',s,w=3,about='UK, '+r['publisher'].split('>')[-1].strip().title(),acc='request',kind='UK health records')
# 7 PhysioNet, 8 OpenNeuro
for k,(n,a) in json.load(open('physionet.json')).items(): add('physionet:'+k,n,f'https://physionet.org/content/{k}/','PhysioNet',w=9,acc={'O':'open','R':'dua','C':'training','V':'training'}[a],lic={'O':'','R':'PhysioNet restricted','C':'PhysioNet credentialed','V':'PhysioNet contributor review'}[a],com='' if a=='O' else 'no')
for k,(n,l,t) in json.load(open('openneuro.json')).items():
    if n and t.lower()!='derivative': add('openneuro:'+k,clean(n),f'https://openneuro.org/datasets/{k}','OpenNeuro',w=9,acc='open',lic='CC0' if re.match(r'CC.?0|CCO|cc0|PDDL|This dataset is made',l) else l[:60],com='yes' if re.match(r'CC.?0|CCO|PDDL|This dataset is made|CC.?BY',l,re.I) and 'NC' not in l else '',kind='Brain scans and signals')
# 9 what we already had
for r in csv.DictReader(open(TK+'open-data/datasets.csv',encoding='utf-8')): add(key(r['link']),r['name'],r['link'],'our own table',w=20,about=r['what_it_holds'],mine=r['id'],kind=r['kind'],lic='' if r['licence'].startswith('not') else r['licence'])
for r in csv.DictReader(open(TK+'library/landscape/data/datasets.csv',encoding='utf-8')): add('doi:'+r['doi'].lower(),r['title'],'https://doi.org/'+r['doi'],'our paper search',w=2,acc='see paper',kind='')
# 10 everybody's markdown lists
GEN=re.compile(r'^(link|links|here|url|data|dataset|download|homepage|website|web|page|site|paper|access|official|source|repo|github|kaggle|zenodo|figshare|physionet|huggingface|hf|hugging face|tcia|doi|\d+|🔗|visit|view|click here|code|project|data link|dataset link|📥|🤗|mendeley data|mendeley|info|more|challenge|images?|http\S*|\W*)$',re.I)
BAD=re.compile(r'europepmc|openmmlab|huggingface|patents\.google|clinicaltrials\.gov|drive\.google|docs\.google|ncbi\.nlm\.nih\.gov|aclweb|pan\.baidu|heywhale|aistudio|proceedings\.mlr|paperswithcode|papers\.miccai|jmir|iso\.org|openmm|hal\.science|link\.|/blog|/news|cell\.com|elsevier|dropbox|onedrive|1drv|forms\.gle|bit\.ly|discord|slack|arxiv|pubmed|scholar|ieeexplore|springer|sciencedirect|nature\.com|wiley|acm\.org|openaccess\.thecvf|mdpi|frontiersin|biorxiv|medrxiv|shields\.io|youtube|twitter|x\.com|wikipedia|researchgate|ncbi\.nlm\.nih\.gov/(pmc|pubmed)|openreview|aclanthology|semanticscholar|colab|medium\.com|img\.|\.(png|jpg|svg|gif|pdf)$|plos|oup\.com|bmj|jamanetwork|tandfonline|iopscience|papers\.nips|neurips|mirror|badge|linkedin|star-history|creativecommons|awesome\.re',re.I)
MW=re.compile(r'health|medic|clinic|patient|hospital|disease|cancer|tumou?r|lesion|ct\b|mri|x-?ray|ecg|eeg|emg|ehr|icu|retina|fundus|skin|brain|heart|lung|liver|kidney|breast|covid|diabet|glucose|sleep|histo|patho|radiolog|ultrasound|endosc|surg|dental|tooth|drug|bio|cell|physiol|gait|mortality|epidem|nurs|pharma|genom|anatom|blood|bone|spine|stroke|alzheimer|parkinson|cardi|pneumon|tubercul',re.I)
GENERAL={'awesomedata/awesome-public-datasets','obrunet/awesome-public-datasets','MattTriano/Public_Dataset_Sources','ahammadmejbah/Awesome-Datasets-Hub','Ralpberry-Labs/awesome-ai-datasets','connu/awesome-datasets','RahulArora0603/100-Real-World-Datasets-','shaungt1/-open-source-datasets-for-data-science','jasonniebauer/awesome-public-data-sources','dsfsi/dsfsi-datasets','awelist/awesome-public-policy','asoplata/open-science-resources'}
DONE={'tyang816__Awesome-TCM-LLM','ahuteam__FUSEP','project-monai__monai','modenaxe__awesome-biomechanics','martinholub__awesome-biosecurity-datasets','JungOhLee__radiology-dataset-hub','uni-medical__Project-Imaging-X','adnanmasood__awesome-healthcare-data','TIanCat__open-medical-ultrasound-datasets','awslabs__open-data-registry','HDRUK__datasets','abdullahdmc__open-health-databases'}
per=C.Counter()
for d in sorted(os.listdir('src')):
    if d in DONE: continue
    s=d.replace('__','/',1)
    for f in glob.glob(f'src/{d}/**/*.md',recursive=True)+glob.glob(f'src/{d}/**/*.rst',recursive=True):
        if re.search(r'contribut|code.of|changelog|licen|issue_template|node_modules',f,re.I): continue
        try: t=open(f,errors='ignore').read()
        except Exception: continue
        head=''
        for ln in t.split('\n'):
            if ln.startswith('#'): head=clean(ln)
            if 'http' not in ln or len(ln)>6000: continue
            links=re.findall(r'\[((?:[^\[\]]|\[[^\]]*\])*)\]\((https?://[^)\s]+)',ln); got={u for _,u in links}
            links+=[('',u) for u in re.findall(r'(?<![("])https?://[^\s)|\]<>"\']+',ln) if u not in got]+[(clean(b),a) for a,b in re.findall(r'href=["\'](https?://[^"\']+)["\'][^>]*>(.*?)</a>',ln)]
            cells=[clean(c) for c in ln.strip().strip('|').split('|')] if ln.lstrip().startswith('|') else []
            first=next((c for c in cells if c and not GEN.match(c) and not re.fullmatch(r'[\d.,\s/-]+',c)),''); bold=re.search(r'\*\*(.+?)\*\*',ln); used=0
            for tx,u in links:
                k=key(u)
                if not k: continue
                own=k.startswith('web:') and s!='XuZikang/Awesome-MedIA-Fairness' and cells and not used and not BAD.search(u) and s not in GENERAL and '/' in k[4:]
                if not (HOST.match(k) or own): continue
                if s in GENERAL or k.split(':')[0] in('kaggle','hf','zenodo','figshare','mendeley','uci','osf','synapse','dataverse','dryad','ieee','kagglec') and s in GENERAL:
                    if not MW.search(ln+' '+head): continue
                tx=clean(tx); nm=tx if tx and not GEN.match(tx) and len(tx)<140 and not tx.startswith('http') else first or (clean(bold[1]) if bold else '')
                if not nm: nm=re.split(r'\s[:–—-]\s|: ',clean(re.sub(r'https?://\S+','',ln)))[0][:110]
                add(k,nm[:140],u,s,ctx=head[:60]); used=1; per[s]+=1

# same set on two hosts: join when the full name is the same
def nn(n): 
    n=re.sub(r'\b(dataset|data set|database|challenge|data|the)\b','',n.lower()); return re.sub(r'[^a-z0-9]','',n)
badname=re.compile(r'[\u4e00-\u9fff]|\]\(|^\W*$|^(v?\d+(\.\d+)?|version doi|address|ieee dataport|train/dev|part \d+|synapse|amazon.*|aws.*|imaging|public|open|free|none|n/?a|request|registration|google drive|official.*|zip|csv|link.*|dataset.*|data.*|download.*|access.*|here.*|website.*|paper.*|github.*|kaggle.*|zenodo.*|figshare.*|hugging.*|tcia.*|source.*|see .*|\[.*|📀.*)$',re.I)
for k,v in D.items():
    ok=[(n,c) for n,c in v['name'].most_common() if not badname.search(n) and 2<len(n)]
    v['best']=clean(ok[0][0]) if ok else ''
groups=C.defaultdict(list)
for k,v in D.items():
    if k.split(':')[0] in('openneuro','hdruk') or not v['best']: continue
    a=nn(v['best'])
    if len(a)>=5 and not re.fullmatch(r'[a-z]*(ct|mri|eeg|ecg|xray|ultrasound|images?|segmentation|classification)',a) or re.search(r'\d',a) and len(a)>=4: groups[a].append(k)
rank=['physionet','tcia','zenodo','synapse','figshare','gc','aimi','mendeley','dataverse','dryad','osf','aws','uci','hf','kagglec','ieee','tcia-doi','doi','web','gh','kaggle']
joined=0
for a,ks in groups.items():
    if len(ks)<2: continue
    ks.sort(key=lambda k:('our own table' not in D[k]['src'],rank.index(k.split(':')[0]) if k.split(':')[0] in rank else 50)); h=D[ks[0]]
    for k in ks[1:]:
        v=D.pop(k); joined+=1; h['src']|=v['src']; h.setdefault('also',[]).append(v['url'])
        for f in('about','lic','com','acc','n','kind','mine','ctx'):
            if v.get(f) and not h.get(f): h[f]=v[f]
drop=[k for k,v in D.items() if not v['best']]
for k in drop: D.pop(k)
print('joined by name',joined,'dropped no name',len(drop),'lists used',len(per),per.most_common(12)); print('unique',len(D),C.Counter(k.split(':')[0] for k in D).most_common(40))
json.dump({k:{**v,'src':sorted(v['src']),'name':v['best']} for k,v in D.items()},open('merged.json','w'),ensure_ascii=False)
print('own table kept',sum(bool(v.get('mine')) for v in D.values()))

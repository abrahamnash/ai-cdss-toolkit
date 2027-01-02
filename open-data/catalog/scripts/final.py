import json,csv,re,collections as C,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'hand.py')).read()); csv.field_size_limit(10**8)
TK=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..',''); D=json.load(open('merged.json'))
own={r['id']:r for r in csv.DictReader(open(TK+'datasets.csv',encoding='utf-8'))}
uk={('hdruk:'+(r['pid'] or r['id'])):r for r in csv.DictReader(open('src/HDRUK__datasets/datasets.v2.csv',encoding='utf-8',errors='ignore'))}
for l in ADD.split('\n'):
    n,u,k,a,ac=l.split('|'); D['hand:'+n]={'name':n,'url':u,'src':['added by hand'],'about':a,'lic':'','com':'','acc':ac,'n':'','kind':k,'ctx':''}
ANY=re.compile(r'\bCC0\b|CCO\b|public domain|PDDL|CC[ -]?BY[ -]?(SA)?([ -]?[1-4]\.?\d?)?\b(?![ -]?N)|creative commons attribution( share ?alike)?( [1-4]\.0)?( international)?( license)?$|ODC-?BY|open data commons attribution|open database license|ODbL|\bMIT\b|apache|\bBSD\b',re.I)
NO=re.compile(r'non[- ]?commercial|\bNC\b|-NC|research (use )?only|academic use|PhysioNet (restricted|credentialed|contributor)|no commercial|only for (scientific|research)|educational',re.I)
KW=[('Surgery and endoscopy video',r'cholec|surgical|endovis|surgery video|phase recognition|instrument|laparoscop|m2cai|cataract.*video|arthroscop|\bcolonoscopy video'),
('Notes, reports and questions',r'\bqa\b|question|notes?\b|corpus|text|dialog|reports?\b|nlp|language|instruct|case reports|entity|\bvqa\b|caption|pubmed|literature|i2b2|n2c2|meddialog|conversation|summar'),
('Body signals',r'\becg\b|\bekg\b|eeg|\bemg\b|ppg|waveform|wearable|heart sound|accelerom|polysomn|sleep|gait|monitor|glucose|holter|arrhythm|\bsignals?\b|voice|cough|respirat|pulse|imu\b|electro|seizure|motor imagery|emotion|bci\b'),
('Scans and pictures',r'\bct\b|mri|\bmr\b|x-?ray|radiograph|ultraso|\bus\b|echo|fundus|retin|\boct\b|octa|\bpet\b|spect|patholog|histo|slide|wsi|microscop|dermosc|skin|mammo|endoscop|polyp|colonosc|imag|segment|lesion|tomograph|angiogra|photo|dental|tooth|teeth|brats|scan|nuclei|cell|tumou?r|nodule|challenge|camelyon|vessel|organ'),
('Genes, cells and lab',r'genom|gene\b|genes|rna|protein|sequenc|omics|variant|dna|cancer cell|immune|organoid|drug'),
('Hospital records',r'\behr\b|\bemr\b|electronic health|hospital|intensive care|\bicu\b|critical care|admission|mimic|emergency'),
('Surveys, claims and registries',r'survey|claims|registry|census|medicare|public health|mortality|surveillance|statistics|cohort|covid')]
MAP={'Pictures':'Scans and pictures','Hospital records':'Hospital records','Body signals':'Body signals','Long follow-up of the same people':'Long follow-up of the same people','Treatment trials':'Treatment trials','Surveys and population files':'Surveys, claims and registries','Drug doses and levels':'Drugs, doses and harms','Drug harm reports':'Drugs, doses and harms','Made-up patients':'Made-up patients','Notes and case reports':'Notes, reports and questions','Reference numbers':'Surveys, claims and registries','Brain scans and signals':'Brain research studies','UK health records':'UK records by request','Claims and public health':'Surveys, claims and registries'}
SP=[('allergy-and-immunology',r'allerg|asthma|immunodef|anaphyl|eczema'),('anesthesia-and-pain',r'anesthes|anaesthes|\bpain\b|sedation|propofol|intraoperative|vitaldb|inspire'),
('cardiology',r'cardi|heart|\becg\b|\bekg\b|arrhythm|atrial|echo(?!endo)|coronary|myocard|ventric(?!ular system)|blood pressure|hypertens|ptb|valve|aort|holter'),('critical-care',r'\bicu\b|intensive care|critical care|sepsis|mimic|eicu|hirid|ventilat|septic|shock\b'),
('dental-and-oral-health',r'dental|tooth|teeth|panoramic|oral\b|periodont|cbct|intraoral|caries'),('dermatology',r'skin|dermat|melanom|dermosc|isic|ham10000|acne|psoria|wound|mpox|monkeypox'),
('ear-nose-and-throat',r'\bear\b|otosc|laryn|sinus|nasal|nasophar|hearing|audio|voice|vocal|throat|head.?(and|&|-).?neck|hecktor|thyroid nod|temporal bone|cochlea'),('emergency-medicine',r'emergency|trauma|triage|\bed\b|injur|fracture'),
('endocrinology-and-diabetes',r'diabet|glucose|insulin|thyroid|endocrin|cgm|pituit|adrenal'),('gastroenterology-and-liver',r'liver|hepat|colon|polyp|gastr|endoscop|bowel|pancrea|kvasir|\bhcc\b|colorectal|cirrho|biliary|stomach|intestin|crohn|colitis|lits\b|esophag'),
('general-surgery-and-trauma',r'surg|cholec|appendic|laparoscop|hernia|trauma|abdom'),('genetics-and-rare-disease',r'genom|\bgene|variant|rare disease|exome|inherit|sequenc|\brna\b'),('geriatrics-and-palliative-care',r'aging|ageing|older|elder|dementia|frail|\bfalls?\b|alzheimer'),
('heart-chest-and-vascular-surgery',r'aort|vascular|carotid|aneurysm|coronary|congenital heart|cardiac surg|vessel tree'),('hematology-and-transfusion',r'blood cell|leuk|lymphom|myeloma|anemi|anaemi|sickle|bone marrow|haemat|hemat|white blood|transfus|thalass'),
('infectious-disease',r'covid|tubercul|\btb\b|\bhiv\b|malaria|infect|sepsis|influenza|antibiotic|antimicrob|pneumonia|virus|dengue|ebola|parasit'),('medication-safety-and-care-transitions',r'\bdrug|medicat|prescri|adverse event|pharmac|readmis|discharge|faers|dose'),
('nephrology',r'kidney|renal|dialys|nephro|\bkits\b'),('neurology-and-stroke',r'brain|stroke|neuro|seizure|epilep|parkinson|alzheimer|multiple sclerosis|\beeg\b|dementia|isles|hemorrhage|haemorrhage|\bals\b|migraine|white matter|cognit'),
('neurosurgery-and-spine',r'spine|spinal|verteb|glioma|glioblast|brain tum|brats|intracranial|mening|neurosurg|deep brain|\bgbm\b|lumbar|craniot'),('nutrition-and-obesity-medicine',r'nutrit|obes|diet|food|\bfat\b|body composition|weight'),
('obstetrics-and-gynecology',r'pregnan|fetal|foetal|fetus|ovar|cervi(?!cal (spine|verteb))|uter|obstet|gyn|matern|placent|endometr|labor|preterm|fetal head'),('oncology',r'cancer|tumou?r|carcin|oncolog|metast|lesion|\btcga|glioma|melanoma|lymphom|sarcoma|radiother|cptac|nodule'),
('ophthalmology',r'retin|fundus|\beye|ophthal|glaucom|\boct\b|octa|cataract|macula|cornea|myopi|uveit'),('orthopedics-and-sports-medicine',r'bone|knee|\bhip\b|fracture|osteo|musculoskel|joint|shoulder|ankle|wrist|cartilage|\bacl\b|mura|limb|femur|pelvi'),
('pathology-and-laboratory',r'patholog|histo|slide|wsi|nuclei|cytolog|camelyon|h&e|stain|microscop|mitosis|blood test|laborator'),('pediatrics-and-newborn-care',r'pediatr|paediatr|child|infant|neonat|newborn|preterm|baby|babies|adolesc'),('plastic-surgery-and-burns',r'burn|scar\b|plastic surg|wound'),
('primary-care-and-prevention',r'primary care|general practice|screening|\bgp\b|nhanes|risk factor|cohort|smok|survey'),('psychiatry-and-addiction',r'depress|mental|psych|schizo|suicid|anxiety|bipolar|autis|adhd|\bptsd|addict|alcohol|opioid|stress|emotion'),
('public-health-travel-and-occupational-medicine',r'public health|epidem|surveil|mortality|global health|population|census|vaccin'),('pulmonology-and-sleep',r'lung|chest|pulmon|sleep|copd|apnea|apnoea|respirat|pneumo|cough|\bcxr\b|luna16|lidc|airway|asthma|breath'),
('radiology',r'\bct\b|\bmri?\b|x-?ray|radiolog|radiograph|ultraso|\bpet\b|mammo|cxr|tomograph'),('rehabilitation-medicine',r'rehab|gait|walking|\bemg\b|prosthe|movement|motor imagery|balance|stairs|cerebral palsy|exercise'),('rheumatology',r'rheum|lupus|gout|arthritis|spondyl|synov|vasculit'),
('toxicology-and-poisoning',r'toxic|poison|overdose|venom'),('urology',r'prostat|bladder|urolog|\burin|testic|ureter|kidney stone|picai')]
out=[]; PN=json.load(open('physionet.json'))
ACC={'open':'Open now','registration':'Free account','dua':'Sign an agreement','training':'Training and an agreement','request':'Ask the owner','paid':'Paid','members':'Members only','see paper':'See the paper'}
for k,v in D.items():
    if v.get('ctx') and re.search(r'[^\x00-\x7f]|^(the |all |medical |biomedical |public |open |imaging |multi-modal |multimodal )*(datasets?|data|databases?|others?|misc\w*|general|table.*|imaging datasets|table of contents|resources|list.*|overview|challenges|image datasets|imaging|images?)$|awesome|for llm',v['ctx'],re.I): v['ctx']=''
    v['about']=', '.join(x for x in (v.get('about') or '').split(', ') if x not in('aws-pds','life sciences','health','medicine','biology'))
    h=k.split(':')[0]; o=own.get(v.get('mine') or ''); n=v['name'].strip(' "').replace('FIXME_ICON|','').replace('OK_ICON|','').strip()
    n=re.sub(r'^\(?\d{1,3}[.)]\s+','',n); n=re.sub(r'\s*@ [0-9a-f]{6,}$','',n).strip(' .[')
    n=re.sub(r'\s*\(first ask:.*\)$','',n)
    if re.search(r'^(article address|other|ssrn|single-modality|opportunity|model|code|license|citation|dataset|uta4.*|10\.\d{4}/.*|[\da-z]{10}-\d|oopi|basic eda.*|5g network.*|.*readme.*|.*\.(csv|zip|py|ipynb)|appointment|contact|home|docs?|leaderboard)$',n,re.I) or len(n)<3: continue
    if re.fullmatch(r'[A-Z][\w\'-]+,( and)? [A-Z]\..*',n): n='Muscle signals, '+n
    t=' '.join((n,v.get('about') or '',v.get('ctx') or '',' '.join(v['src'])if h!='physionet' else '',k)).lower()
    t2=' '.join((n,v.get('about') or '',v.get('ctx') or '',k if h not in('doi','osf','zenodo','figshare','synapse') else '')).lower()
    if re.search(r'\b(mouse|mice|murine|rats?|rodents?|macaques?|monkeys?|marmosets?|zebrafish|porcine|swine|pigs?|canine|dogs?|ovine|sheep|primates?|songbirds?|drosophila|c\. elegans)\b',re.sub(r'monkey ?pox|rats-|rat spn|mouse[- ]track\w*|(mouse|directional mouse) cursor|gc:monkey|^monkey\b','',t2)) and not o: continue
    if re.search(r'simulator|toolbox|\btool\b|software|blast databases|brainglobe|^openneuro|american community survey|handwritten|digits|stack overflow|farmland|snp 500|smartphone-usage|blast\)|cell phone',t2): continue
    kind=MAP.get(v.get('kind'),v.get('kind') or '')
    if o: kind=MAP.get(o['kind'],kind)
    if h=='physionet' and not o: kind=''
    if h=='openneuro' and not o: kind='Brain research studies'
    if 'mednli' in k or 'radqa' in k: kind='Notes, reports and questions'
    if not kind: kind=next((a for a,b in KW if re.search(b,t2)),None) or next((a for a,b in KW if re.search(b,t)),'Other')
    if h=='physionet' and kind=='Other': kind='Body signals'
    lic=(o['licence'] if o and not o['licence'].startswith('not') else v.get('lic') or '').strip()
    com='research only' if v.get('com')=='no' or NO.search(lic) or re.search(r'research use',lic,re.I) else 'any use with credit' if ANY.search(lic) and len(lic)<160 else 'check the terms'
    if h=='physionet' and 'PhysioNet ' in (v.get('lic') or ''): com='research only'; lic=v['lic']
    acc=ACC.get(v.get('acc'),'')
    if com.startswith('any') and (re.search(r'restrict|controlled|limited|agreement|task-dependent|partly|mixed|varies|unclear|some |;|DUA|\bND\b|no ?deriv',lic,re.I) or acc not in('Open now','Free account','') and not o): com='check the terms'
    if o: acc=acc or {'open now':'Open now'}.get(o['access'].lower(),o['access'][:60])
    sp=[a for a,b in SP if re.search(b,t2)]
    if kind=='Other' and not sp and not o and 'our paper search' not in v['src'] and h!='hand': continue
    if kind=='Other': kind='Other health research'
    acc={'training and agreement':'Training and an agreement','free account':'Free account','signed agreement':'Sign an agreement','proposal reviewed':'Ask the owner'}.get(re.split(r' \(|, but',acc)[0],acc)
    m=re.match(r'the list says: (\w+)',acc); acc={'open':'Open now','registration':'Free account','application':'Ask the owner','credentialed':'Training and an agreement'}.get(m[1],'') if m else acc
    src=[s for s in v['src'] if s not in('our own table','our paper search')]
    out.append(dict(name=n[:160],kind=kind,about=(o['what_it_holds'] if o else v.get('about') or v.get('ctx') or '')[:160],specialties=';'.join(sp),commercial_use=com,licence=lic[:120],access=acc,link=('https://physionet.org/content/%s/'%k.split(':')[1] if h=='physionet' and k.split(':')[1] in PN else v['url'].rstrip('/').replace(' ','%20') if h!='hand' else v['url']),other_links=' '.join(dict.fromkeys(v.get('also',[])))[:400],named_in=max(1,len(v['src'])),found_in=';'.join(v['src']),looked_up='yes' if o and o['status']=='checked' or o and o['verdict'] else 'no',row_in_datasets_csv=v.get('mine') or ''))
# papers whose data statement links to a public data site, and the BioLINCC library
import sys as _s; HERE=os.path.dirname(os.path.abspath(__file__)); _s.path.insert(0,HERE); import biolincc
for p in json.load(open(os.path.join(HERE,'papers.json'))):
    t2=(p['title']+' '+p['mesh']).lower(); dry=p['site']=='Dryad' and 'source' not in p
    out.append(dict(name=p['title'][:200],kind='Treatment trials' if p['trial'] else 'Patient data from studies',about=('Randomized trial' if p['trial'] else 'Patient study')+f", {p['year']}. Files on {p['site']}; the paper's data statement has the link",specialties=';'.join(a for a,b in SP if re.search(b,t2)),commercial_use='any use with credit' if dry else 'check the terms',licence="CC0, Dryad's rule for all its data" if dry else ('Built from '+p['source']+', so its terms may apply too' if 'source' in p else ''),access='Open now',link='https://doi.org/'+p['doi'] if p['doi'] else 'https://pmc.ncbi.nlm.nih.gov/articles/'+p['pmcid'],other_links='',named_in=1,found_in='Europe PMC search',looked_up='no',row_in_datasets_csv=''))
# the two antibiotic resistance sets on Dryad are large hospital record sets, so they get their own rows
out=[r for r in out if r['link'].lower()!='https://doi.org/10.1038/s41597-025-05649-7']
ARM='Germ tests, which antibiotics would work, and earlier antibiotics, blood tests and illnesses. No drip or tablet, dose or stop date listed. '
for n,ab,u,src in (('ARMD, antibiotic resistance from Stanford hospital records',ARM+'283,715 adults, 1999 to 2024','https://datadryad.org/dataset/doi:10.5061/dryad.jq2bvq8kp','Europe PMC search'),
  ('ARMD-UTSW, antibiotic resistance from UT Southwestern hospital records','Germ tests, which antibiotics would work, and earlier antibiotics, blood tests and illnesses. Column list not read. 237,258 patients','https://datadryad.org/dataset/doi:10.5061/dryad.0rxwdbsd5','web search'),
  ('ARMD-ECUH, antibiotic resistance from East Carolina hospital records','Germ tests, which antibiotics would work, and earlier antibiotics, blood tests and illnesses. Column list not read. 261,217 patients, 2015 to 2025','https://datadryad.org/dataset/doi:10.5061/dryad.7sqv9s55x','web search')):
    out.append(dict(name=n,kind='Hospital records',about=ab,specialties='infectious-disease;medication-safety-and-care-transitions;pathology-and-laboratory',commercial_use='any use with credit',licence="CC0, Dryad's rule for all its data",access='Open now',link=u,other_links='',named_in=1,found_in=src,looked_up='no',row_in_datasets_csv=''))
# read at the source on 2 January 2027
for r in out:
    if 'eicu-crd-demo' in r['link']: r.update(name='eICU demo, intensive care records from 20 US hospitals',about='Over 2,500 intensive care stays. Drug orders with drip or tablet, start and stop times, blood tests and vital signs',kind='Hospital records',commercial_use='any use with credit',licence='Open Data Commons Open Database License v1.0',access='Open now')
for a,n,tr in biolincc.S:
    out.append(dict(name=n,kind='Treatment trials' if tr else 'Long follow-up of the same people',about='BioLINCC library, US heart, lung and blood institute. Free to request',specialties=';'.join(x for x,b in SP if re.search(b,n.lower())),commercial_use='check the terms',licence='BioLINCC agreement. The study page says if commercial use is allowed',access='Sign an agreement',link='https://biolincc.nhlbi.nih.gov/studies/'+a,other_links='',named_in=1,found_in='BioLINCC',looked_up='no',row_in_datasets_csv=''))
# two entries may share one link
seen={}; final=[]
for r in sorted(out,key=lambda r:(-int(r['looked_up']=='yes'),-r['named_in'],r['name'].lower())):
    a=r['link'].lower()
    if a in seen and 'healthdatagateway' not in a: continue
    seen[a]=1; final.append(r)
for i,r in enumerate(final,1): r['id']='C%04d'%i
os.makedirs(TK+'catalog',exist_ok=True)
w=csv.DictWriter(open(TK+'catalog/catalog.csv','w',newline='',encoding='utf-8'),['id']+[c for c in final[0] if c!='id'],lineterminator='\n'); w.writeheader(); w.writerows(final)
d=[l.split('|') for l in DOORS.split('\n')]
w=csv.writer(open(TK+'catalog/doors.csv','w',newline='',encoding='utf-8'),lineterminator='\n'); w.writerow(['name','link','what_it_holds','how_far_we_looked']); w.writerows([a,b,c,{'all':'whole list read','lists':'only what other lists name','no':'not searched yet'}[e]] for a,b,c,e in d)
import csv as _c
RJ=json.load(open('repos.json')); per=C.Counter(x for r in final for x in r['found_in'].split(';') if '/' in x and not x.startswith('added')); alone=C.Counter(r['found_in'] for r in final if ';' not in r['found_in'] and r['named_in']==1)
w=_c.writer(open(TK+'catalog/lists.csv','w',newline='',encoding='utf-8'),lineterminator='\n'); w.writerow(['list','link','datasets_here','found_only_there','licence'])
for a,n in per.most_common():
    i=RJ.get(a) or next((v for q,v in RJ.items() if q.lower()==a.lower()),{}); l=i.get('lic') or 'none stated'; w.writerow([a,'https://github.com/'+a,n,alone[a],{'NOASSERTION':'own terms, see the page'}.get(l,l)])
print('lists credited',len(per))
for f in('kind','commercial_use','access','looked_up'): print(f,C.Counter(r[f] for r in final).most_common(20))
core=[r for r in final if r['kind'] not in('Brain research studies','UK records by request')]
print('total',len(final),'core',len(core),C.Counter(r['commercial_use'] for r in core),'no specialty',sum(not r['specialties'] for r in core)); print(C.Counter(s for r in core for s in r['specialties'].split(';') if s).most_common(40))
print([r['name'] for r in final if r['kind']=='Other'][:60])

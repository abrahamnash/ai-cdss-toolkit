"""Match every clinical problem in the Atlas to the tools, studies, open data, code and hospitals in this repo.
Run: python matches/build.py [path to clinical-decision-atlas]. Writes matches.csv and matches.js. A match means the same condition is named, not that it was judged useful."""
import csv,json,re,sys,os,collections as C
H=os.path.dirname(os.path.abspath(__file__)); K=os.path.join(H,'..',''); AT=sys.argv[1] if len(sys.argv)>1 else os.path.join(K,'..','clinical-decision-atlas')
csv.field_size_limit(10**8); rd=lambda f:list(csv.DictReader(open(K+f,encoding='utf-8'))); low=lambda *a:' '.join(a).lower()
dec=json.load(open(os.path.join(AT,'data/decision_points.json'),encoding='utf-8')); P=C.OrderedDict()
for d in dec: P.setdefault((d['specialty'],d['problem']),[]).append(d)
W={(r['specialty'],r['problem']):r['search_words'] for r in csv.DictReader(open(os.path.join(H,'words.csv'),encoding='utf-8'))}
T=rd('library/landscape/data/trials.csv'); S=rd('library/systems.csv'); Z=rd('open-data/catalog/catalog.csv'); X=rd('library/landscape/data/code.csv'); F=C.defaultdict(list)
for s in rd('library/landscape/data/sites.csv'): F[s['nct_id']].append(s)
L=dict(T=[low(t['title'],t['conditions']) for t in T],S=[low(s['name'],s['what_it_does']) for s in S],Z=[low(z['name'],z['about']) if z['kind']!='UK records by request' else '' for z in Z],X=[low(x['paper_title'],x['what']) for x in X])
STOP={'screening','treatment','surgery','pain','cancer','infection','monitoring','diagnosis','discharge','referral','bleeding','fever','test','tumor'}
ARMD=[j for j,z in enumerate(Z) if z['name'].startswith('ARMD')]; GERM=re.compile(r'antibiotic|antimicrob|resistant gram|urinary (?:tract )?infection|bacter(?!icid)|bloodstream|sepsis|septic|stewardship|ICU infection|intravenous to oral|neutropeni',re.I)
IN=re.compile(r'hosp|univ|clinic|cent(er|re)|medical|infirm|institut|klinik|health|college|trust',re.I); PERSON=re.compile(r'\bM\.?D\b|^Dr\b|^Prof|[，]|research site|investigat|^site|clinic site',re.I)
def inst(f):
    p=[x.strip() for x in re.split(r',| - ',f) if x.strip()]; return next((x for x in p if re.search(r'hosp|univ|infirm|klinik|medical cent|clinic',x,re.I)),next((x for x in p if IN.search(x)),''))
ST={'COMPLETED':'finished','UNKNOWN':'no recent update','RECRUITING':'running','NOT_YET_RECRUITING':'planned','ACTIVE_NOT_RECRUITING':'running','ENROLLING_BY_INVITATION':'running','TERMINATED':'stopped','SUSPENDED':'paused'}
out=[]; rows=[]; anyu=lambda j:Z[j]['commercial_use'].startswith('any') and Z[j]['kind']!='Brain research studies'
for (sp,name),ds in sorted(P.items()):
    w=[x.strip().lower() for x in W.get((sp,name),name).split('|') if x.strip() and x.strip().lower() not in STOP]
    rx=re.compile(r'(?<![a-z0-9])(?:'+'|'.join(re.escape(x).replace(r'\ ',r'[\s-]+')+r'(?:s|es)?' for x in w)+r')(?![a-z0-9])') if w else re.compile('(?!)')
    t,s,z,x=[[j for j,v in enumerate(L[k]) if v and rx.search(v)] for k in 'TSZX']
    if GERM.search(name+' '+'|'.join(w)): z+=[j for j in ARMD if j not in z]
    t.sort(key=lambda j:(T[j]['randomized']!='1',T[j]['status'] not in('COMPLETED','RECRUITING','ACTIVE_NOT_RECRUITING'),-int(T[j]['enrollment'] or 0),T[j]['nct_id']))
    z.sort(key=lambda j:(Z[j]['kind']=='Brain research studies',Z[j]['kind']!='Treatment trials',not anyu(j),-int(Z[j]['named_in']),Z[j]['name']))
    h=C.Counter()
    for j in t:
        for q in {(inst(f['facility']),f['city'],f['country']) for f in F[T[j]['nct_id']]}:
            if q[0] and not PERSON.search(q[0]): h[q]+=1
    hs=sorted(h.items(),key=lambda a:(-a[1],a[0])); fda=sorted({d['fda_example'] for d in ds if d.get('fda_example')}); au=sum(map(anyu,z)); tr=sum(Z[j]['kind']=='Treatment trials' for j in z)
    zz=[j for j in z if Z[j]['kind']=='Treatment trials'][:4]; zz+=[j for j in z if j not in zz][:8-len(zz)]
    out.append([sp,name,[[d['id'],d['question']] for d in ds],fda+[[S[j]['name'],S[j]['link'],S[j]['status']] for j in s[:8]],len(fda)+len(s),[[T[j]['nct_id'],T[j]['title'][:140],ST.get(T[j]['status'],''),T[j]['sponsor'][:60]] for j in t[:8]],len(t),[[Z[j]['name'][:120],Z[j]['link'],Z[j]['commercial_use'],int(Z[j]['kind']=='Treatment trials')] for j in zz],len(z),au,tr,[[X[j]['repo'],X[j]['paper_title'][:100]] for j in x[:5]],len(x),[', '.join(a) for a,_ in hs[:8]],len(hs)])
    rows.append([sp,name,len(ds),len(fda)+len(s),len(t),len(z),au,tr,len(x),len(hs)])
w=csv.writer(open(os.path.join(H,'matches.csv'),'w',newline='',encoding='utf-8'),lineterminator='\n'); w.writerow('specialty,problem,decisions,tools,ai_studies,datasets,datasets_any_use,treatment_trial_datasets,open_code,hospitals'.split(',')); w.writerows(rows)
open(os.path.join(H,'matches.js'),'w',encoding='utf-8').write('const M='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n')
n=lambda f:(sum(map(f,rows)),sum(r[2] for r in rows if f(r)))
print(len(rows),'problems',sum(r[2] for r in rows),'decisions'); [print(k,n(f)) for k,f in {'tools':lambda r:r[3]>0,'studies':lambda r:r[4]>0,'data':lambda r:r[5]>0,'data any use':lambda r:r[6]>0,'trial data':lambda r:r[7]>0,'code':lambda r:r[8]>0,'hospitals':lambda r:r[9]>0,'nothing':lambda r:not any(r[3:])}.items()]

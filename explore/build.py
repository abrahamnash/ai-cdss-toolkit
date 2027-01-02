"""Sorts every Atlas decision into an action, and makes explore/data.js, which explore/index.html draws.
    python explore/build.py <atlas folder>
Nothing here is new evidence. Every line comes from a table in this repo or the Atlas."""
import csv, collections, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import actions as act
csv.field_size_limit(10 ** 9); ROOT = os.path.join(act.HERE, '..'); L = lambda f: list(csv.DictReader(open(os.path.join(ROOT, f))))
ATLAS = sys.argv[1]; J = lambda f: json.load(open(os.path.join(ATLAS, 'data', f)))
D = J('decision_points.json'); S = act.score({d['id']: d for d in D}); K = list(act.NAMES)
sp = sorted({d['specialty'] for d in D}); pr = []; pi = {}
stage = []; rows = []
for d in D:
    k = d['specialty'] + '|' + d['problem']
    if k not in pi: pi[k] = len(pr); pr.append(d['problem'])
    if d['stage_name'] not in stage: stage.append(d['stage_name'])
    rows.append([d['id'], sp.index(d['specialty']), pi[k], stage.index(d['stage_name']), K.index(act.action(d)), 'ABC'.index(d['oversight']), d['question'], ' / '.join(d['options']), '; '.join(d['inputs'])])
with open(os.path.join(act.HERE, 'actions.csv'), 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['id', 'action']); w.writerows([r[0], act.NAMES[K[r[4]]]] for r in rows)
# hospitals running registered AI or decision support studies, by specialty
run = {'RECRUITING', 'ACTIVE_NOT_RECRUITING', 'ENROLLING_BY_INVITATION'}; T = {t['nct_id']: t for t in L('library/landscape/data/trials.csv')}
H = collections.defaultdict(lambda: collections.defaultdict(lambda: [set(), None, None, None])); bad = re.compile(r'research site|investigat|^site|clinical trial|^local|unknown|^university$|recruit', re.I)
for s in L('library/landscape/data/sites.csv'):
    t = T.get(s['nct_id'])
    if not t or t['status'] not in run or bad.search(s['facility']) or not s['lat']: continue
    for q in t['specialties'].split(';'):
        q = q.strip()
        if q in sp: n = s['facility'].split(',')[0].strip(); h = H[q][(n.lower(), s['city'], s['country'])]; h[0].add(s['nct_id']); h[1] = n; h[2] = float(s['lat']); h[3] = float(s['lon'])
hosp = []
for q in sp:
    v = sorted(H[q].items(), key=lambda x: (-len(x[1][0]), x[0][0]))
    hosp.append([[h[1], k[1], k[2], round(h[2], 2), round(h[3], 2), len(h[0]), sorted(h[0])[-1], T[sorted(h[0])[-1]]['title'][:110]] for k, h in v[:12]])
geo = J('hospital_dots.json')['land']; geo = json.loads(geo) if isinstance(geo, str) else geo
mix = [[0] * len(K) for _ in sp]
for r in rows: mix[r[1]][r[4]] += 1
CT = [('estimate', 'Risk', 'estimate'), ('test', 'Investigation', 'test'), ('read', 'Diagnosis', 'read'), ('medicine', 'Which medicine', 'choose'), ('procedure', 'Surgery or procedure', 'choose'), ('time', 'Start, stop or wait', 'time'), ('dose', 'Dose', 'dose'), ('check', 'Safety', 'check'), ('agree', 'Consent and goals', 'agree'), ('place', 'Admit or discharge', 'choose'), ('allocate', 'Beds and lists', 'allocate'), ('watch', 'Getting worse', 'watch'), ('chase', 'Follow-up', 'chase')]
at = {'Choice of medicine': 3, 'Surgery, procedure or other care': 4, 'Admit, refer or discharge': 9}; one = {c[2]: i for i, c in enumerate(CT) if c[2] != 'choose'}; smix = [[0] * len(CT) for _ in sp]
for d in D: smix[sp.index(d['specialty'])][at.get(d['clinical_task'], one.get(d['scaffold']))] += 1
# open data: every dataset as one dot, coloured by how hard it is to get
ds = L('open-data/datasets.csv'); wd = {'find what is wrong': 0, 'name the problem': 0, 'choose a treatment': 1, 'how much, when, how long': 2, 'order another test': 3, 'where, how fast, by whom': 4}
def gate(x):
    a = x['access']
    return 4 if x['verdict'] == '' else 0 if a.startswith('open now') else 1 if a.startswith('free account') else 2 if a.startswith('training') else 3
data = [[x['name'], x['kind'], gate(x), [wd[y.strip()] for y in x['actions'].split(';') if y.strip() in wd], x['link'], x['people'][:80], x['known_faults'][:170], ['start here', 'useful', 'only if needed', ''].index(x['verdict'])] for x in ds]
placed = {s['nct_id'] for s in L('library/landscape/data/sites.csv') if s['lat']}; trials = [t for t in T.values() if t['status'] in run and t['nct_id'] in placed]
import library; count, fields = library.build(); print('library.js', count, fields, 'other fields')
out = dict(lib=[*count.values(), fields], data=data, trials=len(trials), made='1 January 2027', sp=sp, act=[act.NAMES[k] for k in K], mix=mix, sc=[[c[1], c[2]] for c in CT], smix=smix, hosp=hosp, land=geo)
open(os.path.join(act.HERE, 'data.js'), 'w').write('/* made by explore/build.py. Do not edit by hand. */\nconst ALL=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('data.js', os.path.getsize(os.path.join(act.HERE, 'data.js')) // 1024, 'KB;', {act.NAMES[k]: sum(r[4] == i for r in rows) for i, k in enumerate(K)}, '; checks', '%d of %d' % (sum(a == b for _, a, b in S[1]), len(S[1])))

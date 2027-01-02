"""Build the base hospital list from public study-register sites.

Inputs : library/landscape/data/sites.csv (already in the repo) and a folder of ClinicalTrials.gov
         search results saved by the connector (people's names are never read or written).
Outputs: data/base_hospitals.csv, data/excluded_summary.csv
City coordinates come from GeoNames (CC BY 4.0) through the geonamescache package.
usage: python3 -I build_base.py <repo> <register_dir> <register_map>
"""
import sys, csv, json, re, unicodedata, collections, os
import geonamescache
from rapidfuzz import fuzz
import country_converter as coco

repo, regdir, regmap = sys.argv[1:4]
out = os.path.join(repo, 'library/hospitals/data')

def fold(s):
    s = unicodedata.normalize('NFKD', s or '')
    s = ''.join(c for c in s if not unicodedata.combining(c)).replace('ı', 'i').replace('’', "'").replace('`', "'")
    s = s.replace('ø','o').replace('Ø','O').replace('ß','ss').replace('ł','l').replace('Ł','L').replace('đ','d').replace('æ','ae')
    return re.sub(r'\s+', ' ', s).strip()

STRONG = re.compile(r"(hospital|hopital|hopitaux|hospice[s]? civil|\bchu\b|\bchru\b|\bchuv\b|\bchum\b|klinikum|krankenhaus|charite|ospedal|policlinico|\birccs\b|\basst\b|infirmary|sykehus|sjukhus|sygehus|ziekenhuis|\bumc\b|szpital|nemocnic|bolnica|\bspital|hastane|rigshospital|medical cent(er|re)|centro medico|centre medical|medisch centrum|medicinsk center|health sciences cent(er|re)|cancer (center|centre|hospital)|\bnhs\b|mayo clinic|cleveland clinic|klinicki centar|clinical cent(er|re) of|university clinic|universitatsklinik|klinika|clinica universi|health system|healthcare system|health care system|langone|penn medicine|kaiser permanente|geisinger|northwell|centre hospitalier|ksatria|rumah sakit|\brsup|\brsud|\bhosp\b|gustave roussy|institut curie|royal marsden|instituto nacional de|national institute of cardio|tata memorial|sanatorio)", re.I)
WEAK_BAD = re.compile(r"(primary health|health post|dispensary|pharmacy|veterinary|animal|call cent|investigational site|research site|\bsite \d|local institution|for additional information|clinical trial site)", re.I)
DEPT = re.compile(r"^(the )?(department|dept|division|section|faculty|school|college|institute of (clinical|medical) research|unit|clinic of|service|servicio|laboratory|center for|centre for|college of|medical faculty|clinical research|recruitment|outpatient|emergency|intensive care|icu)\b", re.I)
GENERIC = re.compile(r"^(the )?(teaching|general|university|district|regional|national|central|provincial|affiliated|private|public|referral|tertiary|our|main|state|specialized|first|children'?s?|city|medical|and|of|&|\s)*(hospitals?|hopital|medical cent(er|re)s?|clinic|cancer cent(er|re)|health system)s?$", re.I)

def core(fac):
    """keep the part of the site text that names the hospital"""
    f = re.sub(r"\(.*?investigational.*?\)|- ?(investigational )?site (number|nr).*$|site ?#?\d+.*$", '', fac, flags=re.I).strip(' -,.;')
    parts = [p.strip(' .-') for p in re.split(r"[,;/|]| - | – |: ", f) if p.strip(' .-')]
    hits = [p for p in parts if STRONG.search(fold(p))]
    named = [p for p in hits if not DEPT.search(fold(p)) and not GENERIC.match(fold(p))]
    if named: return named[0]
    for p in hits:                          # "Department of X at Y Hospital"
        m = re.search(r"\b(?:at|in|of the|,)\s+((?:the )?[A-Z].*)$", p)
        if DEPT.search(fold(p)) and m and STRONG.search(fold(m.group(1))) and not GENERIC.match(fold(m.group(1))): return m.group(1)
    g = [p for p in hits if GENERIC.match(fold(p))]
    if g:                                    # "Tongji Medical College, Union Hospital" style leftovers
        i = parts.index(g[0]); other = [p for j, p in enumerate(parts) if j != i and not DEPT.search(fold(p))]
        return (other[0] + ', ' + g[0]) if other else None
    return None

STOP = {'the','of','and','at','in','for','de','la','le','du','des','el','del','di','da','do','dos','y','e','a','al','&','und','st','saint','trust','foundation','nhs','ltd','limited','pvt','inc','llc','medicine','school','college','complex','clinical','hospitals'}
SYN = {'hopital':'hospital','hospitals':'hospital','hosp':'hospital','ospedale':'hospital','ospedaliera':'hospital','hospitalier':'hospital','hospitalar':'hospital','sygehus':'hospital','sykehus':'hospital','sjukhus':'hospital','ziekenhuis':'hospital','hastanesi':'hospital','univ':'university','universitaire':'university','universitario':'university','universitaria':'university','universitat':'university','universidad':'university','universidade':'university','universite':'university','universitatsklinikum':'university hospital','univeristy':'university','univerisity':'university','unversity':'university','centre':'center','centro':'center','childrens':'children','ctr':'center','1st':'first','2nd':'second','3rd':'third','memorial':'memorial','healthcare':'health','shahbag':'','affliated':'affiliated','universty':'university','womans':'women','woman':'women','wan':'','aini':'ainy','al':'','msc':''}
DIFF = {'first','second','third','fourth','fifth','sixth','seventh','eighth','ninth','tenth','children','women','eye','ophthalmology','ophthalmic','cancer','oncology','dental','stomatology','stomatological','north','south','east','west','northern','southern','eastern','western','maternity','heart','cardiac','psychiatric','mental','orthopedic','orthopaedic','military','veterans','people','central','provincial','municipal','district','chest','kidney','fever','pediatric','rehabilitation','infectious','traditional','chinese','new','midtown','state'}

def key(name):
    t = re.sub(r"\(.*?\)", ' ', fold(name).lower()).replace("'s", '').replace("'", '')
    t = re.sub(r"[^a-z0-9 ]", ' ', t)
    w = ' '.join(SYN.get(x, x) for x in t.split()).split()
    return ' '.join(x for x in w if x not in STOP)

GEN = set("""hospital university center medical health general teaching system referral national specialist specialized education research training tertiary affiliated care institute institution institutional clinic clinical clinica klinik klinika department dept division unit emergency surgery surgical room ward icu investigation office services service academic public government governmental budgetary budget healthcare city town regional region municipality ministry directorate named after dr prof no nr n multispeciality multispecialty hopital fondazione irccs azienda szpital kliniczny samodzielny publiczny w im hospitais endoscopic orthopedic social work group nhs by to with from s h m k""".split()) - DIFF
BRANCH = {'branch', 'campus', 'beitou', 'songshan', 'lower', 'upper', 'site', 'annex'}

def same(a, b, place=''):
    """same hospital? a and b are cleaned names in the same city. Numbers and words such as
    children, second, cancer or north must match; the city name and general words are ignored."""
    ta, tb = set(a.split()), set(b.split())
    if (ta & (DIFF | BRANCH)) != (tb & (DIFF | BRANCH)): return False
    if {x for x in ta if x.isdigit()} != {x for x in tb if x.isdigit()}: return False
    if a.replace(' ', '') == b.replace(' ', ''): return True
    if fuzz.token_sort_ratio(a, b) >= 90: return True
    pl = set(place.split())
    da, db = ta - GEN - pl, tb - GEN - pl
    if da and da == db: return bool({x for x in da if len(x) > 3})
    small, big = sorted((da, db), key=len)
    return bool({x for x in small if len(x) >= 5} - DIFF - {'royal','queen','prince','princess','memorial','saint','santa','infirmary','johns','hopkins'}) and small < big and len(big - small) <= 2

gc = geonamescache.GeonamesCache(min_city_population=500)
cc = coco.CountryConverter()
isoname = {}
cities = collections.defaultdict(dict)
for c in gc.get_cities().values():
    names = [c['name']] + list(c.get('alternatenames') or [])
    for n in names:
        k = fold(n).lower()
        if len(k) < 3: continue
        old = cities[c['countrycode']].get(k)
        if not old or c['population'] > old[2]: cities[c['countrycode']][k] = (c['latitude'], c['longitude'], c['population'], c['name'])
rivals = collections.defaultdict(list)      # same place name in other countries
for code, d in cities.items():
    for k, v in d.items(): rivals[k].append((code, v[2]))
def iso(country): return isoname.setdefault(country, cc.convert(country, to='ISO2', not_found=None))
def find_city(country, text):
    d = cities.get(iso(country), {})
    for p in [text] + [x.strip() for x in re.split(r"[,;/()-]", text or '')]:
        hit = d.get(fold(p).lower())
        if hit:
            others = [n for code, n in rivals[fold(p).lower()] if code != iso(country)]
            return hit + (bool(others) and max(others) >= max(20000, hit[2] * .1),)
    return None

rows, drop = [], collections.Counter()
for r in csv.DictReader(open(os.path.join(repo, 'library/landscape/data/sites.csv'), encoding='utf-8')):
    rows.append((r['facility'], r['city'], r['country'], r['lat'], r['lon'], r['nct_id'], 'repo sites.csv'))
for line in open(regmap):
    tid, country = line.strip().split(' ', 1)
    d = json.load(open(os.path.join(regdir, f'toolu_{tid}.txt'), encoding='utf-8'))
    got = set()
    # a trial counts as single-country when every site it lists here is in the country searched
    single = collections.defaultdict(lambda: True)
    for x in d['investigators']:
        if x.get('facility') and x.get('location') and not find_city(country, x['location']): single[x['nct_id']] = False
    for x in d['investigators']:
        if not x.get('facility') or not x.get('location'): continue
        k = (x['facility'], x['location'], x['nct_id'])
        if k in got: continue
        got.add(k)
        c = find_city(country, x['location'])
        if not c: drop['register site whose city is not in the country searched'] += 1; continue
        named = fold(country).lower() in fold(x['facility'] + ' ' + x['location']).lower()
        if c[4] and not named and not single[x['nct_id']]: drop['register site in a city name shared by two countries'] += 1; continue
        rows.append((x['facility'], c[3], country, c[0], c[1], x['nct_id'], 'ClinicalTrials.gov connector'))

cand = collections.defaultdict(list)
seen_raw = set()
for fac, city, country, lat, lon, nct, src in rows:
    country = {'Turkey (Türkiye)': 'Turkey', 'Macau': 'Macao', 'Czech Republic': 'Czechia'}.get(country, country)
    f = fold(fac)
    raw = (f.lower(), fold(city).lower(), country)
    if WEAK_BAD.search(f): drop['not a hospital: site label, primary care post, vendor'] += (raw not in seen_raw); seen_raw.add(raw); continue
    if not STRONG.search(f): drop['not a hospital by name: university, company, clinic, community site'] += (raw not in seen_raw); seen_raw.add(raw); continue
    n = core(fac)
    if not n or len(key(n)) < 4: drop['hospital word but no usable name'] += (raw not in seen_raw); seen_raw.add(raw); continue
    n = re.sub(r"\s+", ' ', n.replace('"', '')).strip(" .'")
    n = re.sub(r"^(the study (will be|was) conducted (at|in) |(study|research) (site|setting) ?:? ?|conducted at )", '', n, flags=re.I)
    if n[:4].lower() == 'the ': n = 'The ' + n[4:]
    if re.search(r'(ethics committee|review board|internal medicine associates|primary care)', n, re.I) or len(n) > 110: drop['office or practice, not the hospital'] += 1; continue
    if re.search(r'\b(MD|PhD|Dr\.?|Prof\.?)\b', n) and not re.search(r'(Dr\.?|Prof\.?) [A-Z].*(Hospital|Hastane|Rumah|Sakit|Clinic|Medical)', n): drop['looks like a person'] += 1; continue
    cand[country].append((n, city, float(lat) if lat else None, float(lon) if lon else None, nct, src))
    seen_raw.add(raw)

final = []
for country, L in cand.items():
    groups = []
    order = collections.Counter(x[0] for x in L)
    for n, city, la, lo, nct, src in sorted(L, key=lambda x: (-order[x[0]], x[0])):
        k = key(n); ck = fold(city).lower()
        for g in groups:
            near = ck == g['ck'] or (len(ck) > 4 and (ck.startswith(g['ck']) or g['ck'].startswith(ck))) or (la is not None and g['lat'] is not None and abs(la-g['lat']) < .35 and abs(lo-g['lon']) < .35)
            if near and same(k, g['k'], key(city + ' ' + country)): break
        else:
            g = dict(k=k, ck=ck, city=city, lat=la, lon=lo, names=collections.Counter(), ncts=set(), src=set()); groups.append(g)
        g['names'][n] += 1; g['ncts'].add(nct); g['src'].add(src)
    for g in groups:
        nm = max(g['names'], key=lambda z: (g['names'][z], -len(z)))
        final.append(dict(name=nm, city=g['city'], country=country, iso2=iso(country), lat=g['lat'], lon=g['lon'], coordinate_level='city, not the building', studies_seen=len(g['ncts']), example_study=sorted(g['ncts'])[0], other_spellings=' | '.join([x for x in g['names'] if x != nm][:10]), source=' + '.join(sorted(g['src'])), source_date='2026-12-31'))

REG = {'North America': 'US CA', 'Latin America and Caribbean': 'MX BR AR CO CL PE EC BO PY UY VE GT CR SV HN NI PA DO HT CU JM TT PR BB BS GY SR BZ GP MQ GF',
 'Western Europe': 'GB IE FR DE NL BE LU CH AT ES PT IT GR DK SE NO FI IS MT CY MC AD SM LI', 'Eastern Europe and Central Asia': 'PL CZ SK HU RO BG SI HR RS BA ME MK AL XK EE LV LT UA BY MD RU GE AM AZ KZ UZ KG TJ TM',
 'Middle East and North Africa': 'EG SA IR IQ LB JO SY IL PS KW QA AE OM BH YE TR TN MA DZ LY', 'South Asia': 'IN PK BD NP LK BT MV AF',
 'East and Southeast Asia': 'CN HK MO TW JP KR KP MN TH VN ID MY PH SG KH LA MM BN TL', 'Oceania': 'AU NZ FJ PG SB VU WS TO KI NC PF'}
r2 = {c: r for r, s in REG.items() for c in s.split()}
for x in final: x['region'] = r2.get(x['iso2'], 'Sub-Saharan Africa')
final.sort(key=lambda x: (x['region'], x['country'], x['city'], x['name']))
cols = ['base_id','name','city','country','iso2','region','lat','lon','coordinate_level','studies_seen','example_study','other_spellings','source','source_date']
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, 'base_hospitals.csv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, cols); w.writeheader()
    for i, x in enumerate(final, 1): w.writerow({'base_id': f'B{i:05d}', **x})
with open(os.path.join(out, 'excluded_summary.csv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['reason', 'sites']); w.writerows(drop.most_common())
print(len(final), 'hospitals', len({x['country'] for x in final}), 'countries', drop)
print(collections.Counter(x['region'] for x in final).most_common())

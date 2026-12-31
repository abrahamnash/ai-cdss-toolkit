"""Join the facts into one row per hospital, one long fact table and readable profiles.
Also adds country-level record systems to the base list. usage: python3 assemble.py <hospitals folder>"""
import csv, os, sys, re, collections, unicodedata
import geonamescache
D = os.path.join(sys.argv[1], 'data'); rd = lambda f, **k: list(csv.DictReader(open(os.path.join(D, f), encoding='utf-8'), **k))
def wr(f, cols, rows):
    with open(os.path.join(D, f), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, cols, extrasaction='ignore'); w.writeheader(); w.writerows(rows)
NK = 'not known'
H = rd('hospitals40_list.tsv', delimiter='\t')
F = []
for r in rd('facts_papers.csv'):
    s = r['source_id'].strip()
    url = 'https://clinicaltrials.gov/study/'+s if s.startswith('NCT') else 'https://pubmed.ncbi.nlm.nih.gov/'+re.sub(r'\D', '', s)+'/' if s.upper().startswith('PMID') else 'https://doi.org/'+s
    lvl = {'abstract': 'paper, summary only', 'full text': 'paper, full text', 'trial record': 'trial record'}[r['read_level']]
    F.append(dict(hospital_id=r['hospital_id'], field=r['field'], value=r['value'], quote=r['quote'], url=url, source_year=r['year'], read_level=lvl))
for r in rd('facts_web.csv'): F.append(dict(hospital_id=r['hospital_id'], field=r['field'], value=r['value'], quote=r['quote'], url=r['url'], source_year=r['year'], read_level=r['read_level']))
web = {(r['hospital_id'], r['field']) for r in F if r['read_level'].startswith('hospital website')}
for r in F:
    y = int(r['source_year']) if r['source_year'].isdigit() else 0
    r['use'] = 'current'
    if r['field'] == 'beds' and not r['read_level'].startswith('hospital') and y and y < 2010: r['use'] = 'too old, not used'
    elif r['read_level'].startswith('paper') and r['field'] in ('beds', 'serves') and (r['hospital_id'], r['field']) in web and r['hospital_id'] not in ('H04', 'H18', 'H20', 'H25') : r['use'] = 'replaced by the hospital website'
    r['date_checked'] = '2026-12-31'
# newest paper bed count wins when several papers disagree
for h in H:
    b = [r for r in F if r['hospital_id'] == h['id'] and r['field'] == 'beds' and r['use'] == 'current' and r['read_level'].startswith('paper')]
    for r in sorted(b, key=lambda r: -int(r['source_year']))[1:]: r['use'] = 'older figure, not used'
F.sort(key=lambda r: (r['hospital_id'], r['field'], r['use'] != 'current'))
wr('hospital_facts.csv', ['hospital_id', 'field', 'value', 'quote', 'url', 'source_year', 'read_level', 'use', 'date_checked'], F)

fold = lambda s: unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
city = {}
for c in geonamescache.GeonamesCache(min_city_population=500).get_cities().values():
    for n in [c['name']] + list(c.get('alternatenames') or []):
        k = (fold(n), c['countrycode'])
        if k not in city or c['population'] > city[k][2]: city[k] = (c['latitude'], c['longitude'], c['population'])
ISO = {'United States':'US','Canada':'CA','Brazil':'BR','Argentina':'AR','Mexico':'MX','Colombia':'CO','Haiti':'HT','United Kingdom':'GB','Netherlands':'NL','Spain':'ES','Poland':'PL','Czechia':'CZ','Kazakhstan':'KZ','Israel':'IL','Egypt':'EG','Saudi Arabia':'SA','Turkey':'TR','Tunisia':'TN','South Africa':'ZA','Kenya':'KE','Nigeria':'NG','Tanzania':'TZ','Rwanda':'RW','India':'IN','Pakistan':'PK','Nepal':'NP','China':'CN','Taiwan':'TW','South Korea':'KR','Thailand':'TH','Indonesia':'ID','Australia':'AU','New Zealand':'NZ','Fiji':'FJ'}
FIT = [('type 3', 'geneti-045, geneti-064', 'has published on, or is testing drugs for, Gaucher that affects the brain'),
       ('gene therapy', 'geneti-051, geneti-052', 'is a site in the current gene therapy trial for type 1'),
       ('bone', 'geneti-005, geneti-067', 'has published on Gaucher bone or marrow scans')]
base = rd('base_hospitals.csv')
C = {r['hospital_id']: r['result'] for r in rd('checks20.csv')}
RS = {**{i: 'product named, whole hospital' for i in 'H02 H03 H04 H05 H07 H08 H10 H11 H13 H27 H34 H35'.split()}, **{i: 'product named, but only one unit, one task or very old' for i in 'H01 H24 H25 H38'.split()}}
rows = []
for h in H:
    get = lambda f: [r for r in F if r['hospital_id'] == h['id'] and r['field'] == f and r['use'] == 'current']
    def join(f):
        last = {}
        for r in get(f):
            if r['value'] not in last or r['source_year'] > last[r['value']]['source_year']: last[r['value']] = r
        return '; '.join(dict.fromkeys(r['value'] + ('' if r['source_year'] in r['value'] or not r['source_year'].isdigit() else f" [{r['source_year']}]") for r in last.values())) or NK
    la, lo, _ = city[(fold({'Astana': 'Astana'}.get(h['city'], h['city'])), ISO[h['country']])]
    gau = ' '.join(r['value'] for r in get('gaucher_or_rare') if 'aucher' in r['value'])
    fit = [(ids, why) for k, ids, why in FIT if k in gau.lower()]
    rows.append(dict(hospital_id=h['id'], name=h['name'], official_id=NK + ' (needs the ROR file)', health_system=NK, city=h['city'], country=h['country'], region=h['region'], lat=la, lon=lo, coordinate_level='city, not the building',
        operating_status=join('status') if get('status') else 'no closure notice seen', beds=join('beds'), type=join('type'), teaching=join('teaching'), ownership=join('ownership'), rural=NK,
        who_it_serves=join('serves'), population_and_genes='see populations.csv for the region: ' + h['region'],
        record_system=join('record_system'), record_system_status=RS.get(h['id'], NK), outside_apps_can_connect=NK, app_store=NK, strengths=join('strengths'), gaucher_or_rare=join('gaucher_or_rare'), data=join('datasets'), who_approves_data_access=NK, ai_work=join('ai_work'), ai_committee=NK,
        money=join('money'), doors=join('doors'), fit_decision_ids=', '.join(dict.fromkeys(', '.join(i for i, _ in fit).split(', '))) if fit else 'not scored yet (stage 3)', fit_reason='; '.join(w for _, w in fit) or 'not scored yet (stage 3)',
        website_check=C.get(h['id'], 'not in the 20 drawn'), proof='every field: hospital_facts.csv, same hospital_id', date_checked='2026-12-31'))
wr('hospitals40.csv', list(rows[0]), rows)
wr('doors.csv', ['hospital_id', 'hospital', 'country', 'office', 'page', 'how_it_was_seen', 'date_checked'], [dict(hospital_id=r['hospital_id'], hospital=next(h['name'] for h in H if h['id'] == r['hospital_id']), country=next(h['country'] for h in H if h['id'] == r['hospital_id']), office=r['value'], page=r['url'], how_it_was_seen=r['read_level'], date_checked=r['date_checked']) for r in F if r['field'] == 'doors' and not r['value'].startswith('No office')])

# country-level systems
S = rd('record_systems_raw.csv')
for r in S:
    r['country'] = {'England (UK)': 'United Kingdom'}.get(r['country'], r['country'])
    if r['doi'].startswith('none') or not r['doi']: r['source'] = r['doi'].replace('none (', '').replace(')', '')
    else: r['source'] = 'https://doi.org/' + r['doi']
    r['applies_to'] = 'country level, not checked for any one hospital'; r['date_checked'] = '2026-12-31'
wr('record_systems.csv', ['country', 'region', 'systems', 'share_or_scale', 'kind', 'scope', 'applies_to', 'quote', 'source_title', 'source', 'year', 'read_level', 'confidence_note', 'date_checked'], S)
by = collections.defaultdict(list)
for r in S:
    if r['kind'] == 'patient record' and not r['systems'].startswith('not known'): by[r['country']].append(f"{r['systems']} ({r['scope']})")
import re as _re
for b in base:
    b['record_system'] = NK; b['country_record_systems'] = ('country level, not checked for this hospital: ' + '; '.join(by[b['country']])) if by.get(b['country']) else 'country level: not known'
    b['full_profile'] = ''
key = lambda s: set(_re.sub(r'[^a-z ]', ' ', fold(s)).split()) - {'hospital', 'university', 'medical', 'center', 'centre', 'the', 'of', 'de', 'in', 'and'}
for h in H:
    k = key({'H30': 'AIIMS', 'H12': 'Royal Free London'}.get(h['id'], h['name'])); best = None
    for b in base:
        if b['country'] != h['country']: continue
        k2 = key(b['name']); s = len(k & k2) / max(1, len(k | k2))
        if fold(b['city'])[:5] == fold(h['city'])[:5] and (s >= .5 or (k and k <= k2 and max(map(len, k)) >= 4)) and (not best or s > best[0]): best = (s, b)
    if best and re.search('midtown|maternity', fold(best[1]['name'])): best = None
    fixed = {'H38': 'Royal Melbourne Hospital', 'H13': 'Cambridge University Hospitals NHS Foundation Trust', 'H23': 'Rabta Hospital'}.get(h['id'])   # matched by hand
    if fixed: best = next(((1, b) for b in base if b['name'] == fixed and b['country'] == h['country']), None)
    if best: best[1]['full_profile'] = h['id']
    else: base.append(dict(base_id='P-' + h['id'], name=h['name'], city=h['city'], country=h['country'], iso2=ISO[h['country']], region=h['region'], lat=next(r['lat'] for r in rows if r['hospital_id'] == h['id']), lon=next(r['lon'] for r in rows if r['hospital_id'] == h['id']), coordinate_level='city, not the building', studies_seen='', example_study='', other_spellings='', source='full profile', source_date='2026-12-31', record_system=NK, country_record_systems=('country level, not checked for this hospital: ' + '; '.join(by[h['country']])) if by.get(h['country']) else 'country level: not known', full_profile=h['id'])); print('added to base:', h['id'], h['name'])
wr('base_hospitals.csv', ['base_id', 'name', 'city', 'country', 'iso2', 'region', 'lat', 'lon', 'coordinate_level', 'studies_seen', 'example_study', 'record_system', 'country_record_systems', 'full_profile', 'other_spellings', 'source', 'source_date'], base)

# profiles
L = ['# Forty hospital profiles', '', 'Filled 31 December 2026 by AI from published papers, the public study register and hospital websites. No clinician or hospital has checked them. A year in square brackets is the year of the source. **Not known** means we did not find it, not that it does not exist.', '', 'Every fact, with its quote and link, is in [`data/hospital_facts.csv`](data/hospital_facts.csv).', '']
LAB = [('beds', 'Beds'), ('type', 'Kind'), ('teaching', 'Teaching'), ('ownership', 'Owner'), ('who_it_serves', 'Patients'), ('record_system', 'Record system'), ('strengths', 'Strengths'), ('gaucher_or_rare', 'Gaucher and rare disease'), ('data', 'Research data'), ('ai_work', 'AI work'), ('money', 'Research money'), ('doors', 'Offices to approach'), ('fit_decision_ids', 'Atlas decisions it suits')]
for reg in dict.fromkeys(h['region'] for h in H):
    L += [f'## {reg}', '']
    for r in rows:
        if r['region'] != reg: continue
        L += [f"### {r['name']}", '', f"{r['city']}, {r['country']} · {r['hospital_id']} · website check: {r['website_check']}", '']
        if r['operating_status'] != 'no closure notice seen': L += [f"> **{r['operating_status']}**", '']
        L += ['| | |', '| --- | --- |'] + [f"| {n} | {r[k].replace('|', '/')}{' because it ' + r['fit_reason'] if k == 'fit_decision_ids' and r['fit_reason'] != r[k] else ''} |" for k, n in LAB if r[k] != NK] + ['']
        miss = [n for k, n in LAB if r[k] == NK]
        L += ['Not known: ' + ', '.join(x.lower() for x in miss + ['whether outside apps can connect', 'AI committee', 'who approves data access']) + '.', '']
open(os.path.join(sys.argv[1], 'PROFILES.md'), 'w', encoding='utf-8').write('\n'.join(L))
cur = [r for r in F if r['use'] == 'current']
print(len(H), 'profiles;', len(F), 'facts,', len(cur), 'current;', len(base), 'base rows;', len({b['country'] for b in base}), 'countries')
fill = {k: sum(r[k] not in (NK, 'not scored yet (stage 3)') for r in rows) for k, _ in LAB}; print(fill); print(collections.Counter(C.values()))

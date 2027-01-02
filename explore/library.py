"""Puts every list we have into one searchable file, explore/library.js. Run by build.py. Nothing here is new evidence."""
import csv, json, os, re
csv.field_size_limit(10 ** 9); HERE = os.path.dirname(os.path.abspath(__file__)); L = lambda f: list(csv.DictReader(open(os.path.join(HERE, '..', f), encoding='utf-8')))
# kinds of decision: 0 what is wrong, 1 which treatment, 2 how much and when, 3 another test, 4 where and how fast
WORD = [(1, r'treatment (effect|respon|select|recommend)|therap\w* respon|respon\w* to|drug respon|who benefits'), (2, r'\bdos(e|ing|age)\b|pharmacokinetic|titrat|monitoring'), (4, r'triage|readmission|deteriorat|length of stay|icu|intensive care|emergency|mortality|early warning'), (0, r'diagnos|detect|classif|segment|screening|identif')]
PART = {'base_risk': (0, []), 'base_choose': (0, [1]), 'base_images': (0, [0]), 'which_test': (0, [3]), 'explain': (1, []), 'language': (2, []), 'screens': (3, []), 'teamwork': (4, [])}   # part -> layer, decisions
ACT = {'find what is wrong': 0, 'name the problem': 0, 'choose a treatment': 1, 'how much, when, how long': 2, 'order another test': 3, 'where, how fast, by whom': 4}
kinds = lambda t: sorted({k for k, r in WORD if re.search(r, t, re.I)}); cut = lambda t, n=190: t if len(t) <= n else t[:n].rsplit(' ', 1)[0].rstrip(',;') + ' …'
def build():
    G = []; out = []; add = lambda **k: out.append([k['n'], k.get('w', ''), k['u'], k['t'], k.get('l', []), k.get('d', []), k.get('s', ''), k.get('c', ''), k.get('lic', ''), k.get('v', 9), k.get('f', ''), k.get('g', -1)])
    # t: 0 research, 1 code, 2 data, 3 existing systems. l: layers. v: order, lower first. g: group inside "explain it"
    for x in L('library/explanation.csv'):
        if x['group_name'] not in G: G.append(x['group_name'])
        add(n=x['name'], w=f"{x['who']}, {x['year']}", u=x['link'], t=1 if 'github.com' in x['link'] else 0, l=[1, 2] if x['group'] == 'words' else [1], s=x['what_it_gives_us'], c=x['code'], lic=x['licence'], v=1 if x['in_our_code'] != 'no' else 2, f=x['field'], g=G.index(x['group_name']))
    links = {o[2].lower() for o in out}
    for x in L('library/works.csv'):
        if x['link'].lower() in links: continue
        a, d = PART[x['part']]; add(n=x['name'], w=f"{x['who']}, {x['year']}", u=x['link'], t=0, l=[a], d=d or kinds(x['name'] + ' ' + x['does']), s=cut(x['result'] or x['does']), c=x['code'] if x['code'].startswith('http') else '', lic=x['licence'], v={'use': 1, 'try': 2, 'watch': 4, 'avoid': 7}[x['verdict']], f='medicine')
    links = {o[2].lower() for o in out}; DEC = {k: i for i, k in enumerate(('what is wrong', 'which treatment', 'how much when', 'another test', 'where how fast'))}; split = lambda t: [k.strip() for k in t.split(';')]
    for f, kind in (('library/systems.csv', 3), ('library/papers.csv', 0), ('library/code.csv', 1)):       # the twenty searches of job D. Each row says how it was tested and how it could be wrong
        for x in L(f):
            if not x['found_by'][:2].isdigit() or x['link'].lower() in links: continue
            links.add(x['link'].lower()); add(n=x['name'], w=', '.join(k for k in (cut(x['who'], 70), x['year']) if k), u=x['link'], t=kind, l=sorted({'1': 0, '2': 1, '3': 2, 'screen': 3}[k] for k in split(x['layer'])), d=sorted(DEC[k] for k in split(x['decision']) if k in DEC), s=cut(x['what_it_does'] + ' ' + x['evidence'], 330), c=x['code'] if kind != 1 and x['code'].startswith('http') else '', lic='' if x['licence'].startswith(('No code', 'Not stated', 'No link')) else ('No licence found' if kind == 1 or x['code'].startswith('http') else '') if x['licence'].startswith('None found') else x['licence'], v={'in use': 2, 'tested outside': 2, 'stopped': 4, 'prototype': 4}.get(x['status'], 5), f='another industry' if x['found_by'].startswith('19') else 'medicine')
    TOP = {'Which treatment works for whom': 1, 'Risk and prognosis': 0, 'Dose': 2, 'Which test next': 3}; links = {o[2].lower() for o in out}; V = 'van der Schaar lab'
    for x in L('library/van-der-schaar/code.csv'):
        if x['last_change'] == 'gone' or x['link'].lower() in links: continue
        links.add(x['link'].lower()); y = [int(c) - 1 for c in re.findall(r'[123]', x['layer'])]; add(n=x['project'], w=V, u=x['link'], t=1, l=y, d=[i for i, k in enumerate(('What is wrong?', 'Which treatment?', 'How much, when, how long?', 'Is another test worth it?', 'Where, and how fast?')) if k in x['decision'] or x['decision'] == 'any'], s=x['what_it_does'] + ' ' + x['how_we_would_use_it'], lic=x['licence'], v=1 if x['kind'] == 'toolkit' else 2, f='medicine')
    for f, who in (('library/van-der-schaar/papers.csv', V), ('library/other_groups.csv', '')):
        for x in L(f):
            if x['kind'] == 'not medical' or x['link'].lower() in links: continue
            links.add(x['link'].lower()); t = [k for k in x['topic'].split('; ') if k]; add(n=x['title'], w=f"{who or x['group'] + ' and colleagues'}, {x['year']}", u=x['link'], t=0, l=sorted({1 if k.startswith('Interp') else 2 if k.startswith('Lang') else 0 for k in t}), d=sorted({TOP[k] for k in t if k in TOP}), s='; '.join(t), c=x['code'], v=5, f='medicine' if x['kind'] == 'medical' else 'computer science')
    for x in L('library/other_fields.csv'):
        if x['link'].lower() in links: continue
        add(n=x['name'], w=f"{x['who']}, {x['year']}", u=x['link'], t=0, l=[4], s=cut(x['does']), c=x['code'] if x['code'].startswith('http') else '', lic=x['licence'], v=2, f=x['field'])
    for x in L('library/landscape/data/code.csv'):
        if 'https://github.com/' + x['repo'].lower() in links: continue
        t = x['what'] or x['paper_title']; add(n=x['repo'], w=x['year'], u='https://github.com/' + x['repo'], t=1, l=[int(c) - 1 for c in x['layers']] or ([3] if x['kind'] == 'guideline' else []), d=kinds(t), s=cut(t), lic=x['licence'], v=3 if x['kind'] != 'paper' else 5 if x['says_outside_test'] == '1' else 6, f=x['specialties'].split(';')[0].lower() or 'medicine')
    for x in L('open-data/datasets.csv'):
        add(n=x['name'], w=cut(x['people'], 60), u=x['link'], t=2, d=sorted({ACT[k.strip()] for k in x['actions'].split(';') if k.strip() in ACT}), s=cut(x['what_it_holds']), lic=x['access'], v={'start here': 1, 'useful': 2, 'only if needed': 4, '': 6}[x['verdict']], f=x['kind'].lower())
    out.sort(key=lambda o: o[9]); fields = {o[10] for o in out if o[3] == 0 and o[10]} - {'medicine', 'medicine, 1983', 'another industry'}
    open(os.path.join(HERE, 'library.js'), 'w', encoding='utf-8').write('/* made by explore/build.py. Do not edit by hand. */\nconst LIB=' + json.dumps(dict(groups=G, fields=len(fields), rows=out), ensure_ascii=False, separators=(',', ':')) + ';\n')
    return {k: sum(o[3] == i for o in out) for i, k in enumerate(('research', 'code', 'data', 'systems'))}, len(fields)
if __name__ == '__main__': print(build(), os.path.getsize(os.path.join(HERE, 'library.js')) // 1024, 'KB')

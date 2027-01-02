"""Puts every list we have into one searchable file, explore/library.js. Run by build.py. Nothing here is new evidence.

Each row: [name, who and when, link, kind, clinical tasks, what it does, link to its code, licence in plain words, how we use it, order, where it sits in our code]
    kind       0 paper, 1 code, 2 data, 3 existing tool, 4 standard
    how we use 0 Used: its method or code runs in ours today. 1 Read: it shaped a choice we made. 2 Worth adding: found, not run by us. -1 not decided
"""
import csv, json, os, re
csv.field_size_limit(10 ** 9); HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..'); L = lambda f: list(csv.DictReader(open(os.path.join(ROOT, f), encoding='utf-8')))
TASKS = ['estimate', 'test', 'read', 'choose', 'time', 'dose', 'check', 'agree', 'allocate', 'watch', 'chase']      # the order a patient meets them, as in scaffolds.JOURNEY
# which clinical task a title or a summary is about. Words only, so anyone can read why a row landed where it did
WORD = {'estimate': r'\brisk|prognos|surviv|readmission|probabilit|points score|predict\w* (death|mortality|outcome)|mortality',
        'test': r'(which|next|another|unneeded|needless|order\w*) (\w+ )?(test|scan|x-ray|imaging)|rule.?out|value of information|test ordering|who needs a (scan|test|biopsy)|skip the|feature acquisition',
        'read': r'diagnos|detect|classif|segment|x-ray|\bct\b|\bmri\b|\bscans?\b|\bimag|\becg\b|patholog|retina|ultrasound|mammogra|clinical notes?|radiolog',
        'choose': r'treatment (effect|respon|select|recommend|choice)|therap\w* (respon|select|choice)|who benefits|which (treatment|drug|medicine)|antibiotic choice|drug (respon|recommend|select)',
        'time': r'\bwhen to|\bstop(ping)? (antibiotic|treatment|drug|medic|ventil|a )|\bwean|extubat|time to treat|timing of|duration of|dynamic treatment|reinforcement learning|deprescrib|switch\w* (from|to)|de-?escalat',
        'dose': r'\bdos(e|es|ing|age)\b|pharmacokinetic|titrat|insulin|drug level',
        'check': r'interaction|contraindicat|allerg|eligib|trial (match|search)|(prescri\w+|medication|drug) (error|alert|safety|warning|check)|drug clash|unsafe|adverse drug',
        'agree': r'preference|shared decision|decision aid|goals of care|\bconsent\b|what (people|patients) want|advance care|end.of.life',
        'allocate': r'\bbeds?\b|waiting (list|time)|scheduling|queue|\brotas?\b|staffing|capacity|length of stay|operating room|worklist|triage|patient flow',
        'watch': r'deteriorat|early warning|getting worse|sepsis|rapid response|\balarms?\b|continuous monitor|vital signs',
        'chase': r'follow-?up (visit|care|test|of)|pending (test|result)|missed (result|appointment|visit)|no-?show|lost to follow|care pathway|process mining'}
HINT = {'what is wrong': ['read'], 'which treatment': ['choose'], 'another test': ['test']}                      # what a person or an AI already wrote in the row
USE = ['Used', 'Read', 'Worth adding']
# three more, named on the page "How a tool is built". The reasons are in works.csv and code.csv
EXTRA = {'https://doi.org/10.1038/s41746-025-01958-8': 1, 'https://github.com/Liyan06/MiniCheck': 2, 'https://github.com/cds-hooks/sandbox': 2}
PART = {'base_risk': ['estimate'], 'base_choose': ['choose'], 'base_images': ['read'], 'which_test': ['test']}
cut = lambda t, n=230: t if len(t) <= n else t[:n].rsplit(' ', 1)[0].rstrip(',;') + ' …'
tidy = lambda t: re.sub(r'\s+', ' ', re.sub(r'\$\s*\\neq\s*\$', 'is not', t).replace('$', '')).strip()


def task(text, hint=()):
    return sorted({TASKS.index(k) for k in [*hint, *(k for k, r in WORD.items() if re.search(r, text, re.I))]})


def licence(t, code=True):
    """A licence name in plain words. Not legal advice: it reads the name, not the file."""
    s = t.strip().lower()
    if s == 'commercial': return 'Sold by a company'
    if not code or s.startswith(('no code', 'not stated', 'no link', 'none seen')): return ''
    if not s or s.startswith(('none found', 'no licence')): return 'No licence: ask first'
    if re.search(r'non-?commercial|\bnc\b|academic|research only|research use', s): return 'Research only'
    if re.search(r'business source|^other|ask |not checked|not opened|noassertion|custom|own licence|read the licence', s): return 'Check the terms'
    if re.search(r'gpl|mpl|eclipse|\bepl|by-sa|share your changes|cecill|eupl', s): return 'You can build with it, if you share your changes'
    if re.search(r'\bmit\b|apache|bsd|cc0|cc.by|\bisc\b|unlicense|public domain|postgresql|zlib|any use', s): return 'You can build a product with it'
    return 'Check the terms'


def sources():
    """library/by-task/sources.csv: the hand-made table of what each example tool uses, read, or could add. It decides before every other list."""
    f = 'library/by-task/sources.csv'; return L(f) if os.path.exists(os.path.join(ROOT, f)) else []


def ours():
    """How we use a link: 0 Used, 1 Read, 2 Worth adding, -1 nobody has said."""
    k = lambda u: re.sub(r'^https?://(www\.)?', '', u.strip().lower()).rstrip('/'); S = {k(x['link']): 2 for x in L('library/labs/picks.csv')}
    S.update({k(x['link']): 0 for x in L('library/explanation.csv') if x['in_our_code'] == 'yes'}); S.update({k(u): v for u, v in EXTRA.items()}); best = {}
    for x in sources(): best[k(x['link'])] = min(best.get(k(x['link']), 9), USE.index(x['use']))
    S.update(best); return lambda u: S.get(k(u), -1)


def build():
    use = ours(); out = []; seen = set()
    def add(n, w, u, t, d, s, c='', lic='', v=9, at=''):
        if u.lower().rstrip('/') in seen: return
        seen.add(u.lower().rstrip('/')); c = c if c.startswith('http') and c != u else ''; m = use(u); out.append([tidy(n), tidy(w), u, t, d, '' if tidy(s) == tidy(n) else tidy(s), c, lic, m, v, at])
    S = {}
    for x in sources(): S.setdefault(x['link'], []).append(x)
    for u, X in S.items():
        x = min(X, key=lambda x: USE.index(x['use'])); g = x['type'] in ('code', 'standard'); at = x['where_in_our_code'].split(',')[0].strip()
        add(x['name'], '', u, {'paper': 0, 'code': 1, 'data': 2, 'existing tool': 3, 'standard': 4}[x['type']], sorted({TASKS.index(y['task']) for y in X}), x['what_it_gives'], '', licence(x['licence']) if g else x['licence'] if x['type'] == 'data' else '', 0, at if os.path.exists(os.path.join(ROOT, at)) else '')
    for x in L('library/works.csv'):
        add(x['name'], f"{x['who']}, {x['year']}", x['link'], 0, task(x['name'] + ' ' + x['does'], PART.get(x['part'], [])), cut(x['result'] or x['does']), x['code'], licence(x['licence'], x['code'].startswith('http')), {'use': 1, 'try': 2, 'watch': 4, 'avoid': 7}[x['verdict']])
    for x in L('library/explanation.csv'):
        g = 'github.com' in x['link']; add(x['name'], f"{x['who']}, {x['year']}", x['link'], int(g), task(x['name'] + ' ' + x['what_it_gives_us']), x['what_it_gives_us'], x['code'], licence(x['licence'], g or x['code'].startswith('http')), 3)
    for f, kind in (('library/systems.csv', 3), ('library/papers.csv', 0), ('library/code.csv', 1)):       # the twenty searches. Each row says how it was tested
        for x in L(f):
            if not x['found_by'][:2].isdigit(): continue
            h = [k for d in x['decision'].split(';') for k in HINT.get(d.strip(), [])]; c = kind == 1 or x['code'].startswith('http')
            add(x['name'], ', '.join(k for k in (cut(x['who'], 80), x['year']) if k), x['link'], kind, task(x['name'] + ' ' + x['what_it_does'], h), cut(x['what_it_does'] + ' ' + x['evidence'], 300), x['code'], licence(x['licence'], c), {'in use': 2, 'tested outside': 2, 'stopped': 5, 'prototype': 4}.get(x['status'], 5))
    for x in L('library/van-der-schaar/code.csv'):
        if x['last_change'] != 'gone': add(x['project'], 'van der Schaar lab', x['link'], 1, task(x['decision'] + ' ' + x['what_it_does'], [v for k, v in (('What is wrong', 'read'), ('Which treatment', 'choose'), ('Is another test', 'test')) if k in x['decision']]), x['what_it_does'], '', licence(x['licence']), 3)
    for x in L('library/labs/projects.csv'):
        add(x['project'], f"{x['lab']}, last change {x['last_change'][:4]}", x['link'], 1, sorted(TASKS.index(k) for k in x['scaffolds'].split('; ') if k), cut(x['what_the_authors_say']), '', licence(x['licence'] if x['licence'] not in ('', 'NONE') else 'None found'), 4)
    for f, who in (('library/van-der-schaar/papers.csv', 'van der Schaar lab'), ('library/other_groups.csv', '')):
        for x in L(f):
            if x['kind'] != 'not medical': add(x['title'], f"{who or x['group'] + ' and colleagues'}, {x['year']}", x['link'], 0, task(x['title'] + ' ' + x['topic'], ['choose'] if 'Which treatment' in x['topic'] else []), x['topic'].replace('Interpretability and XAI', 'Showing why'), x['code'], '', 5)
    for x in L('library/other_fields.csv'): add(x['name'], f"{x['who']}, {x['year']}", x['link'], 0, [], cut(f"Borrowed from {x['field']}. {x['does']}"), x['code'], '', 3)
    for x in L('library/landscape/data/code.csv'):
        t = x['what'] or x['paper_title']; add(x['repo'], x['year'], 'https://github.com/' + x['repo'], 1, task(t), cut(t), '', licence(x['licence']), 4 if x['kind'] != 'paper' else 6)
    for x in L('open-data/datasets.csv'):
        people = '' if x['people'].startswith('not') else cut(x['people'], 60); add(x['name'], people, x['link'], 2, task(x['name'] + ' ' + x['what_it_holds'], [v for k, v in (('choose a treatment', 'choose'), ('find what is wrong', 'read'), ('order another test', 'test')) if k in x['actions']]), cut(x['what_it_holds']), '', re.sub(r'^the list says: ', '', x['access']).split(';')[0].strip().capitalize(), {'start here': 1, 'useful': 2, 'only if needed': 4, '': 6}[x['verdict']])
    out.sort(key=lambda o: o[9])
    with open(os.path.join(HERE, 'library.js'), 'w', encoding='utf-8') as f: f.write('/* made by explore/build.py. Do not edit by hand. */\nconst LIB=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n')
    return [sum(o[3] == i for o in out) for i in range(5)], out


if __name__ == '__main__': n, out = build(); print('papers, code, data, existing tools, standards:', n, os.path.getsize(os.path.join(HERE, 'library.js')) // 1024, 'KB; used, read, worth adding:', [sum(o[8] == i for o in out) for i in range(3)], '; by task:', {k: sum(i in o[4] for o in out) for i, k in enumerate(TASKS)})

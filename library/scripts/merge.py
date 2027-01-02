"""Joins every search file in library/inbox/ into systems.csv, code.csv, papers.csv and groups.csv. python3 library/scripts/merge.py
Same link twice: the better-read row stays, and the other search is noted in found_by. Corrections from re-checks (inbox/checks-*.csv) are applied last."""
import csv, glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import known; from check_inbox import COLS
LIB = os.path.join(known.ROOT, 'library'); IN = os.path.join(LIB, 'inbox'); L = lambda p: list(csv.DictReader(open(p, encoding='utf-8')))
RANK = {'code run': 0, 'full': 1, 'code read': 1, 'summary': 2, 'title': 3}; OUT = {'system': 'systems.csv', 'code': 'code.csv', 'paper': 'papers.csv', 'group': 'groups.csv'}
REDONE = {p[-6:-4] for p in glob.glob(os.path.join(IN, 'repair-*.csv'))}
FIX = {'github.com/openmrs/openmrs-core': 'MPL-2.0', 'github.com/ohdsi/patientlevelprediction': 'Apache-2.0 (R package file)'}   # licences other lists have wrong, corrected by search 07
rank = lambda r: RANK[r['read_level'].split(' (')[0]]
def rows():
    keep, order, repeats = {}, [], 0
    for p in sorted(glob.glob(os.path.join(IN, '[0-9][0-9].csv'))):
        for r in L(p):
            r['found_by'] = os.path.basename(p)[:2]; r['ai_check'] = 'compared with its source a second time by AI' if r['found_by'] in REDONE and r['kind'] != 'group' else ''; k = known.norm(r['link'])
            if k in keep:
                o = keep[k]; repeats += 1; by = o['found_by'] + '; ' + r['found_by']
                if rank(r) < rank(o): keep[k] = r
                keep[k]['found_by'] = by
            else: keep[k] = r; order.append(k)
    fixes = 0
    for p in sorted(glob.glob(os.path.join(IN, 'checks-*.csv'))):
        for c in L(p):
            r = keep.get(known.norm(c['link']))
            if not r: continue
            r['ai_check'] = {'right': 'checked twice by AI, right', 'slip': 'checked twice by AI, small slip fixed', 'wrong': 'checked twice by AI, was wrong, fixed', 'not checked': ''}[c['verdict']]
            if c['column'] and c['correct_value']:
                for col, v in zip(c['column'].split(' | '), c['correct_value'].split(' | ')): r[col.strip()] = v.strip(); fixes += 1
            if c['verdict'] == 'wrong' and c['column'] == 'drop': keep.pop(known.norm(c['link'])); order.remove(known.norm(c['link']))
    return [keep[k] for k in order], repeats, fixes
def old_code():
    """The code we already had, in the same columns, so code.csv is one list of all code."""
    base = dict.fromkeys(COLS + ['found_by', 'ai_check'], '')
    for r in L(os.path.join(LIB, 'van-der-schaar/code.csv')):
        if r['last_change'] == 'gone': continue
        yield {**base, 'name': r['project'], 'kind': 'code', 'who': 'van der Schaar lab', 'country': 'United Kingdom', 'link': r['link'], 'code': r['link'], 'licence': r['licence'], 'last_change': r['last_change'], 'layer': '; '.join(c for c in '123' if c in r['layer']), 'ingredient': r['ingredient'], 'decision': r['decision'].lower().replace('?', '').replace(',', ''), 'what_it_does': r['what_it_does'], 'how_we_would_use_it': r['how_we_would_use_it'], 'read_level': 'summary', 'found_by': 'van-der-schaar/code.csv'}
    for r in L(os.path.join(LIB, 'explanation.csv')):
        if r['code'].startswith('http'): yield {**base, 'name': r['name'], 'kind': 'code', 'year': r['year'], 'who': r['who'], 'link': r['code'], 'code': r['code'], 'licence': r['licence'], 'layer': '2', 'ingredient': 'explain', 'what_it_does': r['what_it_gives_us'], 'read_level': r['read_level'], 'found_by': 'explanation.csv'}
    for r in L(os.path.join(known.ROOT, 'library/landscape/data/code.csv')):
        u = 'https://github.com/' + r['repo']; yield {**base, 'name': r['repo'], 'kind': 'code', 'year': r['year'], 'link': u, 'code': u, 'licence': r['licence'], 'layer': '; '.join(r['layers']), 'what_it_does': r['what'] or r['paper_title'], 'status': 'tested outside' if r['says_outside_test'] == '1' else '', 'read_level': 'title', 'found_by': 'library/landscape/data/code.csv'}
if __name__ == '__main__':
    R, rep, fixes = rows(); n = {}
    for kind, f in OUT.items():
        rs = [r for r in R if r['kind'] == kind]; n[f] = len(rs)
        if kind == 'code':
            seen = {known.norm(r['link']) for r in rs}
            for r in old_code():
                if known.norm(r['link']) not in seen: seen.add(known.norm(r['link'])); r['licence'] = FIX.get(known.norm(r['link']), r['licence']); rs.append(r)
            n['code.csv, with what we had'] = len(rs)
        with open(os.path.join(LIB, f), 'w', newline='', encoding='utf-8') as h:
            w = csv.DictWriter(h, COLS + ['found_by', 'ai_check'], lineterminator='\n'); w.writeheader(); w.writerows(rs)
    print(n, '; repeats joined:', rep, '; facts corrected:', fixes)

"""Checks one search's file before it is merged: python3 library/scripts/check_inbox.py library/inbox/01.csv"""
import collections, csv, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import known
COLS = 'name,kind,year,who,country,link,code,licence,last_change,layer,ingredient,decision,what_it_does,how_we_would_use_it,evidence,how_it_could_be_wrong,status,read_level'.split(',')
KIND = {'paper', 'code', 'system', 'group'}; LAYER = {'1', '2', '3', 'screen'}; DEC = {'what is wrong', 'which treatment', 'how much when', 'another test', 'where how fast', 'any'}
ING = {'RiskNow', 'RiskLater', 'GettingWorse', 'SeeAndMeasure', 'HasItChanged', 'ReadTheRecord', 'WeighItTogether', 'explain', 'trust', 'translate', 'language', 'check', 'screen', 'plumbing', 'testing', 'all', 'none'}
STATUS = {'idea', 'prototype', 'tested outside', 'in use', 'stopped', 'not known'}; READ = {'title', 'summary', 'full', 'code read', 'code run'}
def check(path):
    R = list(csv.DictReader(open(path, encoding='utf-8'))); bad = []; seen = set(); others = known.load(inbox=False)[0]
    if not R or list(R[0]) != COLS: return R, ['columns must be exactly: ' + ','.join(COLS)]
    for i, r in enumerate(R, 2):
        say = lambda m: bad.append(f"line {i} ({(r['name'] or '')[:40]}): {m}"); parts = lambda k: {p.strip() for p in (r[k] or '').split(';') if p.strip()}
        if None in r or None in r.values(): say('wrong number of columns, quote any text with commas'); continue
        for k in 'name kind who link what_it_does how_we_would_use_it evidence how_it_could_be_wrong status read_level layer decision ingredient licence'.split():
            if not r[k].strip(): say('blank ' + k)
        if r['kind'] not in KIND: say('kind ' + r['kind'])
        for k, ok in (('layer', LAYER), ('decision', DEC), ('ingredient', ING)):
            if parts(k) - ok: say(f'{k} not allowed: {parts(k) - ok}')
        if r['status'] not in STATUS: say('status ' + r['status'])
        if r['read_level'].split(' (')[0] not in READ: say('read_level must start with one of ' + str(READ))
        if len(r['what_it_does'].split()) > 25: say('what_it_does is over 25 words')
        if not re.match(r'https?://', r['link']): say('link')
        if 'github.com' in r['code'] + r['link'] and not re.match(r'\d{4}', r['last_change']): say('code without last_change')
        n = known.norm(r['link'])
        if n in seen: say('repeated in this file')
        if n in others: say('we already have it, in ' + others[n])
        seen.add(n)
        if re.search(r'nice\.org\.uk|auanet\.org|nccn\.org|aao\.org', str(r)): say('site we must not use')
        if re.search(r'[\w.]+@[\w.]+\.\w+', str(r)): say('email address')
    return R, bad
if __name__ == '__main__':
    for p in sys.argv[1:]:
        R, bad = check(p); print(p, len(R), 'rows;', len(bad), 'problems', dict(collections.Counter(r['kind'] for r in R)), dict(collections.Counter(r['read_level'].split(' (')[0] for r in R))); print('\n'.join(bad[:60]))

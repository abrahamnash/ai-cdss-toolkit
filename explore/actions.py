"""Sorts every Atlas decision by what the clinician must do: find what is wrong, choose a treatment, how much and when,
order a test, where and how fast, or something else. Rules only, so anyone can read why a decision landed where it did.
The rules were written looking at one half of library/landscape/data/shapes_sample.csv and scored on the other half.
    python explore/actions.py <atlas folder>     prints the score and the counts"""
import csv, collections, hashlib, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SAMPLE = os.path.join(HERE, '../library/landscape/data/shapes_sample.csv')
CODE = {'4': 'treat', '5': 'dose', '6': 'test', '11': 'where', '1': 'name', '7': 'name'}
NAMES = {'name': 'What is wrong?', 'treat': 'Which treatment?', 'dose': 'How much, when, how long?', 'test': 'Is another test worth it?', 'where': 'Where, and how fast?', 'other': 'Something else'}
has = lambda p, t: re.search(p, t) is not None
TEST = r'^(test|order|screen|scan|image|measure|biops|culture|swab|x-ray|sample)\b|^(get|do|repeat|offer|add|use|send|arrange|book|obtain|request|run|check|look for|perform|follow|recheck|re-?image|confirm|go on to|rely on|start with|begin with)\b.*\b(tests?|testing|mri|ct|scans?|x-?rays?|ultrasound|biops\w+|screen\w*|imaging|ecg|echo\w*|angiogra\w+|endoscop\w+|colonoscop\w+|culture\w*|levels?|lumbar puncture|monitoring|eeg|spirometry|sleep study|panel|swab|mammogra\w+|dexa|bone density|smear|genetic|sequencing|assay|catheterization|amniocentesis)\b|^(which|what) (\w+ ){0,4}(tests?|scan|imaging|biopsy|marker|biomarker|sample|screening|image|study|studies|mri|view)\b|^how (often|closely) (to|should) .*(check|scan|image|test|screen|monitor|measure)|look for '
WHERE = r'^(admit|discharge|refer|transfer|send|triage|hospitali[sz]e|keep .* in hospital|observe .* (hospital|unit))\b|\b(admit|admission|discharge|intensive care|icu|home or|at home, or|outpatient or|or outpatient|to hospital|emergency department|same-day|clinic visit|telehealth|in person|step.?down|hand (it|over)|transport|trauma cent|level of care)\b'
TIME = r'\b(now or|now, or|or wait|or later|or delay|delay|early or|or early|when to|how (long|much|soon|fast|often|many|quickly)|stop|continue|keep (it|taking|going|the|giving)|taper|restart|resume|hold|pause|dose|doses|dosing|interval|weeks or|days or|months or|hours|duration|lower|raise|increase|reduce|titrate|space out|extend|shorten|timing|time to|before or after|target|at once or|in stages|finish|slowly|wean|remove .* (now|early|today)|today, or|today or|this week|immediately or|first dose|full.dose or|longer|shorter)\b'
STARTNOW = r'^(start|give|operate|treat|repair|remove|close|fix|deliver|begin|place|do|drain|thaw|try|get|wait|time|schedule)\b.*\b(now|today|early|at once|immediately|within)\b.*\b(or|until)\b.*\b(wait|later|delay\w*|after|until|hold|days|weeks|months)\b'
def action(d):
    q, o = d['question'].lower(), ' / '.join(d['options']).lower(); k, s = d['kind'], int(d['stage'])
    if k == 'legal' or has(r'\b(consent|refus\w+|wishes|disclos\w+|tell the|surrogate|against (medical )?advice|code status|driv(e|ing)\b)', q) and k in ('goal', 'advice', 'legal', 'contact'): return 'other'
    if k == 'info': return 'where' if has(r'^(admit|discharge|refer|transfer)\b', q) else 'test'
    if k == 'contact': return 'test' if has(TEST, q) and not has(WHERE, q) else 'where'
    if k == 'prob': return 'test' if has(TEST, q) else 'name'
    if k == 'eval': return 'test' if has(TEST, q) else 'treat' if has(r'^(treat|start|give|operate|remove|act on|change)\b', q) else 'name'
    if has(WHERE, q) and (k in ('goal', 'advice', 'defer') or has(r'^(admit|discharge|refer|transfer|triage)\b', q)): return 'where'
    if k == 'goal': return 'dose' if has(TIME, q) else 'treat' if s in (6, 7) else 'other'
    if k == 'advice': return 'dose' if has(TIME, q) else 'treat' if s in (1, 6) and has(r'^(which|give|offer|start|treat|use|try|recommend|advise)\b', q) else 'other'
    if has(TEST, q) and s in (1, 3, 4, 8) and k != 'drug': return 'test'
    if has(STARTNOW, q) or has(TIME, q): return 'dose'
    if k == 'defer' and s in (7, 8): return 'dose'
    return 'treat'
def half(i): return int(hashlib.md5(i.encode()).hexdigest(), 16) % 2
def score(D):
    """(right, asked) on the half never used for writing the rules, where both AI reviewers agreed"""
    out = {}
    for h in (0, 1):
        R = [(x['id'], CODE.get(x['reviewer_a'], 'other')) for x in csv.DictReader(open(SAMPLE)) if x['reviewer_a'] == x['reviewer_b'] and half(x['id']) == h]
        out[h] = [(i, a, action(D[i])) for i, a in R]
    return out
if __name__ == '__main__':
    D = {x['id']: x for x in json.load(open(os.path.join(sys.argv[1], 'data/decision_points.json')))}; S = score(D)
    for h, n in ((0, 'half used to write the rules'), (1, 'half kept back')): print(n, sum(a == b for _, a, b in S[h]), 'of', len(S[h]))
    for i, a, b in S[0]:
        if a != b and '-v' in sys.argv: print('  ', a, '->', b, '|', D[i]['kind'], D[i]['stage'], D[i]['question'])
    c = collections.Counter(action(d) for d in D.values()); print({NAMES[k]: (v, round(100 * v / len(D))) for k, v in c.most_common()})

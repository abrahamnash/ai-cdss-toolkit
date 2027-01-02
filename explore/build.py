"""Sorts every Atlas decision into an action, and makes explore/data.js and explore/library.js, which explore/index.html draws.
    python explore/build.py <atlas folder>
Nothing here is new evidence. Every line comes from a table in this repo or the Atlas."""
import collections, csv, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '..')]
import actions as act, library
from scaffolds import CLINICAL, JOURNEY, NAMES
D = json.load(open(os.path.join(sys.argv[1], 'data', 'decision_points.json'))); S = act.score({d['id']: d for d in D}); kind = {d['id']: act.NAMES[act.action(d)] for d in D}
with open(os.path.join(HERE, 'actions.csv'), 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['id', 'action']); w.writerows(kind.items())
# the moving dots: how many decisions go from each specialty to each clinical task
name = {**CLINICAL, 'choose': 'Treatment'}; sp = sorted({d['specialty'] for d in D}); mix = [[0] * len(JOURNEY) for _ in sp]
for d in D: mix[sp.index(d['specialty'])][JOURNEY.index(d['scaffold'])] += 1
asks = lambda k: json.load(open(os.path.join(HERE, '../scaffolds', k, 'example/config.json')))['decision']['question']
assert library.TASKS == JOURNEY; n, rows = library.build()
out = dict(sp=sp, tasks=[[k, name[k], NAMES[k], asks(k)] for k in JOURNEY], mix=mix, lib=n)
with open(os.path.join(HERE, 'data.js'), 'w', encoding='utf-8') as f: f.write('/* made by explore/build.py. Do not edit by hand. */\nconst ALL=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('papers, code, data, existing tools, standards:', n, '; decisions', sum(map(sum, mix)), dict(collections.Counter(kind.values())), '; checks', '%d of %d' % (sum(a == b for _, a, b in S[1]), len(S[1])))

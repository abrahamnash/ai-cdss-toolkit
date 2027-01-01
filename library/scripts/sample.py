"""Picks one row in ten from each search file for a fresh agent to re-open. python3 library/scripts/sample.py <wave> 01 02 ...   Seeded, so it can be repeated."""
import csv, math, os, random, sys
IN = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'inbox'); wave, files = sys.argv[1], sys.argv[2:]; random.seed('wave' + wave); out = []
for f in files:
    R = [r for r in csv.DictReader(open(os.path.join(IN, f + '.csv'), encoding='utf-8')) if r['kind'] != 'group']; out += [{'file': f, **r} for r in random.sample(R, math.ceil(len(R) / 10))]
p = os.path.join(IN, f'sample-{wave}.csv'); w = csv.DictWriter(open(p, 'w', newline='', encoding='utf-8'), list(out[0]), lineterminator='\n'); w.writeheader(); w.writerows(out); print(p, len(out))

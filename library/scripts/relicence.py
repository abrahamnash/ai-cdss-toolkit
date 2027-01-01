"""Re-reads the licence and last change of every GitHub project in the search files, and lists rows that disagree. python3 library/scripts/relicence.py > differences.tsv"""
import concurrent.futures as cf, contextlib, csv, glob, io, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import repo
IN = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'inbox'); short = lambda t: re.sub(r'[^a-z0-9]', '', t.lower().split('(')[0])
def one(j):
    f, r = j; u = r['code'] if 'github.com' in r['code'] else r['link']; m = re.match(r'https?://github\.com/[^/\s;]+/[^/\s;#]+', u)
    if not m: return None
    import subprocess
    try: out = subprocess.run([sys.executable, repo.__file__, m[0]], capture_output=True, text=True, timeout=200).stdout
    except subprocess.TimeoutExpired: return f, r['name'], u, 'timeout', '', '', ''
    lic = (re.search(r'^licence: (.*)$', out, re.M) or [0, 'NOT FOUND'])[1]; last = (re.search(r'^last_change: (.*)$', out, re.M) or [0, ''])[1]
    return f, r['name'], u, r['licence'], lic, r['last_change'], last
if __name__ == '__main__':
    J = [(os.path.basename(p)[:2], r) for p in sorted(glob.glob(os.path.join(IN, '[0-9][0-9].csv'))) for r in csv.DictReader(open(p, encoding='utf-8')) if 'github.com' in r['code'] + r['link']]
    if len(sys.argv) > 1: J = [j for j in J if j[0] in sys.argv[1:]]
    with cf.ThreadPoolExecutor(6) as ex:
        for x in ex.map(one, J):
            if x: print('\t'.join(x), flush=True)

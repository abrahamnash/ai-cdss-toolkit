"""Counts web searches and page fetches, so a run stays under its limit. python3 library/scripts/budget.py <agent> <share> "what for" [how many]
Run it BEFORE each call. It refuses when the agent's share or the whole limit is used up."""
import fcntl, os, sys, tempfile
LOG = os.environ.get('WEB_LOG', os.path.join(tempfile.gettempdir(), 'web_calls.tsv')); LIMIT = 100
who, share, what = sys.argv[1], int(sys.argv[2]), sys.argv[3]; n = int(sys.argv[4]) if len(sys.argv) > 4 else 1
with open(LOG, 'a+') as f:
    fcntl.flock(f, fcntl.LOCK_EX); f.seek(0); L = [l.split('\t') for l in f if l.strip()]; mine = sum(int(l[1]) for l in L if l[0] == who); all_ = sum(int(l[1]) for l in L)
    if mine + n > share or all_ + n > LIMIT: print(f'NO. {who} has used {mine} of {share}; the run has used {all_} of {LIMIT}. Do not make this call.'); sys.exit(1)
    f.write(f'{who}\t{n}\t{what}\n'); print(f'OK. {who} {mine + n}/{share}; run {all_ + n}/{LIMIT}')

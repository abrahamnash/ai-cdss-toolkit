"""Is every outside link in the guide pages also in our lists, so a reader can find its evidence? And does every inside link lead somewhere? python3 library/scripts/check_pages.py"""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import known
PAGES = ['examples/teaching-kit/README.md', 'library/README.md'] + [os.path.relpath(p, known.ROOT) for g in ('library/build-with/*.md', 'examples/teaching-kit/*/*.md') for p in sorted(glob.glob(os.path.join(known.ROOT, g)))]
def check():
    links, _ = known.load(inbox=True); bad = []
    for p in PAGES:
        t = open(os.path.join(known.ROOT, p), encoding='utf-8').read()
        for u in re.findall(r'\]\(((?:[^()\s]|\([^()\s]*\))+)\)', t):
            if u.startswith('#'): continue
            if u.startswith('http'):
                if known.norm(u) not in links and not re.search(r'claude\.ai|abrahamnash', u): bad.append(f'{p}: not in our lists: {u}')
            elif not os.path.exists(os.path.join(known.ROOT, os.path.dirname(p), u.split('#')[0])): bad.append(f'{p}: leads nowhere: {u}')
    return bad
if __name__ == '__main__': b = check(); print('\n'.join(b) or 'Every link is in our lists.')

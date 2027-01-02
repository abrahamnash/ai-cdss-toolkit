"""Is this link already in one of our lists?   python3 library/scripts/known.py <link or name> [...]
Prints the file it is in, or "new". Matches links exactly (http, www, case and version numbers ignored) and long titles by their letters."""
import csv, glob, os, re, sys
csv.field_size_limit(10 ** 9); ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
def norm(u):
    u = re.sub(r'^https?://(www\.|dx\.)?', '', u.strip().lower()).split('#')[0].rstrip('/'); u = re.sub(r'\.git$', '', u)
    m = re.search(r'arxiv\.org/(?:abs|pdf|html)/(\d{4}\.\d{4,5})', u); return 'arxiv.org/abs/' + m[1] if m else u
letters = lambda t: re.sub(r'[^a-z0-9]', '', t.lower())
FILES = ['library/explanation.csv', 'library/works.csv', 'library/other_groups.csv', 'library/other_fields.csv', 'library/van-der-schaar/code.csv', 'library/van-der-schaar/papers.csv', 'library/landscape/data/code.csv', 'library/systems.csv', 'library/code.csv', 'library/papers.csv']
def load(files=FILES, inbox=True):
    links, titles = {}, {}
    for f in files + (sorted(os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, 'library/inbox/*.csv'))) if inbox else []):
        p = os.path.join(ROOT, f)
        if not os.path.exists(p): continue
        for r in csv.DictReader(open(p, encoding='utf-8')):
            us = [r.get('link') or '', r.get('code') or ''] + (['https://github.com/' + r['repo'], 'doi.org/' + r['doi']] if r.get('repo') else [])
            for u in us:
                if u.startswith('http') or u.startswith('doi'): links.setdefault(norm(u), f)
            t = letters(r.get('name') or r.get('title') or r.get('project') or r.get('paper_title') or '')
            if len(t) > 25: titles.setdefault(t, f)
    for u in re.findall(r'\((https?://[^)\s]+)\)', open(os.path.join(ROOT, 'library/README.md'), encoding='utf-8').read()): links.setdefault(norm(u), 'library/README.md')
    return links, titles
if __name__ == '__main__':
    links, titles = load()
    for q in sys.argv[1:]: print(links.get(norm(q)) or titles.get(letters(q)) or 'new', '\t', q)

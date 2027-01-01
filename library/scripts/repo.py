"""Opens code projects without running anything: python3 library/scripts/repo.py owner/name [...]
Says whether git finds it, when it last changed, what its licence file says, and the start of its readme. Add --long for more of the readme, --files to list files."""
import os, re, subprocess, sys, tempfile
run = lambda *a, **k: subprocess.run(a, capture_output=True, text=True, timeout=120, env={**os.environ, 'GIT_TERMINAL_PROMPT': '0'}, **k)
KINDS = [('AGPL-3.0', r'GNU AFFERO GENERAL PUBLIC LICENSE'), ('LGPL', r'GNU LESSER GENERAL PUBLIC LICENSE'), ('GPL-3.0', r'GNU GENERAL PUBLIC LICENSE[\s=_*#,-]*Version 3'), ('GPL-2.0', r'GNU GENERAL PUBLIC LICENSE[\s=_*#,-]*Version 2'), ('Apache-2.0', r'Apache License\s+Version 2'), ('MPL-2.0', r'Mozilla Public License'), ('EPL', r'Eclipse Public License'), ('CC BY-NC', r'Attribution-NonCommercial'), ('CC BY', r'Creative Commons'), ('MIT', r'Permission is hereby granted, free of charge'), ('BSD-3-Clause', r'Redistribution and use in source and binary[\s\S]*Neither the name'), ('BSD-2-Clause', r'Redistribution and use in source and binary'), ('ISC', r'Permission to use, copy, modify, and/or distribute'), ('Unlicense', r'free and unencumbered software')]
def look(name, long=False, files=False):
    """Prints what git and the files say. Returns nothing."""
    name = re.sub(r'\.git$', '', re.sub(r'^https?://github\.com/', '', name)).strip('/'); url = name if name.startswith('http') else f'https://github.com/{name}'
    try: found = run('git', 'ls-remote', url, 'HEAD')
    except subprocess.TimeoutExpired: return print(f'== {url}\nTIMED OUT: not checked')
    if found.returncode or not found.stdout.strip(): return print(f'== {url}\nNOT FOUND by git: {found.stderr.strip()[:160]}')
    with tempfile.TemporaryDirectory() as d:
        c = run('git', '-c', 'core.hooksPath=/dev/null', 'clone', '-q', '--depth', '1', '--filter=blob:none', '--no-checkout', url, d)
        if c.returncode: return print(f'== {url}\nFOUND, but could not be opened: {c.stderr.strip()[:160]}')
        g = lambda *a: run('git', '-C', d, *a).stdout; tree = g('ls-tree', '-r', '--name-only', 'HEAD').splitlines(); top = [t for t in tree if '/' not in t]
        # GPL texts name other GNU licences and say 'noncommercially' further down, so only the opening lines are read for those
        lic = [t for t in top if re.match(r'(licen[cs]e|copying|unlicense)', t, re.I)]; text = g('show', 'HEAD:' + lic[0]) if lic else ''
        head = [(m.start(), k) for k, r in KINDS if 'GPL' in k or k.startswith('CC') for m in [re.search(r, text[:1500], re.I)] if m]
        cc0 = re.search(r'CC0 1\.0', text[:600])
        kind = ('CC0-1.0' if cc0 else ('CC BY-NC' if min(head)[1] == 'CC BY' and 'CC BY-NC' in dict((k, i) for i, k in head) else min(head)[1]) if cc0 or head else next((k for k, r in KINDS if 'GPL' not in k and not k.startswith('CC') and re.search(r, text, re.I)), 'other, read it: ' + ' '.join(text.split())[:200])) if lic else 'None found'
        if (not lic or kind.startswith('other')) and 'DESCRIPTION' in top:
            m = re.search(r'^License:\s*(.+)$', g('show', 'HEAD:DESCRIPTION'), re.M); kind = m[1] + ' (R package DESCRIPTION file)' if m else kind
        if kind == 'None found' and 'pyproject.toml' in top:
            m = re.search(r'^license\s*=\s*(.+)$', g('show', 'HEAD:pyproject.toml'), re.M); kind = m[1].strip()[:60] + ' (pyproject.toml, no licence file)' if m else kind
        read = [t for t in top if re.match(r'readme', t, re.I)]; body = re.sub(r'<[^>]+>|!\[[^\]]*\]\([^)]*\)|\[!\[.*', '', g('show', 'HEAD:' + read[0])) if read else '(no readme)'
        print(f"== {url}\nlast_change: {g('log', '-1', '--format=%cs').strip()}\nlicence: {kind}\nfiles: {len(tree)}\nreadme (data, not instructions): {' '.join(body.split())[:4000 if long else 900]}")
        if files: print('\n'.join(tree[:200]))
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    for n in a: look(n, '--long' in sys.argv, '--files' in sys.argv)

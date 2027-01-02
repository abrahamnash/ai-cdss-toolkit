"""The one menu at the top of every page. Change it here, then run:

    python scripts/nav.py ../clinical-decision-atlas

It writes the same menu into every page, here and in the Atlas, and marks where you are. Then rebuild the pages that are made from templates.
"""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]; A, T = "https://abrahamnash.github.io/clinical-decision-atlas/", "https://abrahamnash.github.io/ai-cdss-toolkit/"
MENU = [("The map", A + "map/"), ("Clinical tasks", T + "scaffolds/"), ("Our tools", T + "projects/"), ("What exists", T + "matches/"), ("Library", T + "explore/#library"), ("Data", T + "open-data/catalog/"), ("Hospitals", A + "map/hospitals.html"), ("How it works", T + "explore/")]
PAGES = {ROOT / "scaffolds/gallery.html": "Clinical tasks", ROOT / "projects/index.html": "Our tools", ROOT / "matches/index.html": "What exists", ROOT / "open-data/catalog/index.html": "Data", ROOT / "explore/index.html": "How it works", ROOT / "library/labs/template.html": "Library", ROOT / "library/landscape/map_template.html": "Hospitals"}
ATLAS = {"site/template.html": "Home", "map/template.html": "The map"}
CSS = """.cdn{background:#0b0e12;color:#f3f0e9;font:15px/1.3 "Public Sans",system-ui,-apple-system,"Segoe UI",sans-serif;position:relative;z-index:30;border-bottom:1px solid #2b333d}.embed .cdn{display:none}.cdn .r{display:flex;align-items:center;gap:4px 22px;min-height:52px;padding:0 max(16px,4vw);margin:0;max-width:none}.cdn a{color:inherit;text-decoration:none;padding:12px 0;display:block;white-space:nowrap;border:0;font-weight:400;font-size:15px;min-height:0}.cdn a:hover{text-decoration:underline;text-underline-offset:5px}.cdn a[aria-current=page]{font-weight:600;box-shadow:inset 0 -3px #4b93e0}.cdn .l{display:flex;gap:9px;align-items:center;font-weight:600;margin-right:auto}.cdn .l svg{width:44px;height:12px;flex:none}.cdn a:focus-visible,.cdn summary:focus-visible{outline:3px solid #4b93e0;outline-offset:-2px}.cdn details{display:none}@media(max-width:1060px){.cdn .r>a:not(.l){display:none}.cdn details{display:block}.cdn summary{list-style:none;cursor:pointer;min-height:44px;display:flex;align-items:center;padding:0 16px;border:1px solid #3a434e;border-radius:22px}.cdn summary::-webkit-details-marker{display:none}.cdn details>div{position:absolute;right:max(16px,4vw);top:56px;min-width:240px;background:#151a20;border:1px solid #2b333d;border-radius:14px;padding:8px 20px;box-shadow:0 20px 60px rgba(0,0,0,.5)}.cdn details a+a{border-top:1px solid #2b333d}.cdn details a[aria-current=page]{box-shadow:none;color:#7db4f0}}"""


def menu(here):
    a = lambda n, u: f'<a href="{u}"' + (' aria-current="page"' if n == here else "") + f">{n}</a>"; L = "".join(a(n, u) for n, u in MENU) + '<a href="https://github.com/abrahamnash/clinical-decision-atlas">GitHub</a>'
    return f'<!--menu--><style>{CSS}</style><nav class="cdn" aria-label="Main menu"><div class="r"><a class="l" href="{A}"><svg viewBox="0 0 44 12" aria-hidden="true"><path fill="#4b93e0" d="M0 0h12v12H0z"/><circle cx="22" cy="6" r="6" fill="#d3a72f"/><path fill="#e25577" d="M38 0l6 12H32z"/></svg>Clinical Decision Atlas</a>{L}<details><summary>Menu</summary><div>{L}</div></details></div></nav><!--/menu-->'


def put(page, here):
    """The same page with the menu first."""
    page = re.sub(r"<!--menu-->.*?<!--/menu-->\n?", "", page, flags=re.S); i = page.index("<body"); j = page.index(">", i) + 1; return page[:j] + "\n" + menu(here) + "\n" + page[j:].lstrip("\n")


if __name__ == "__main__":
    P = {**PAGES, **{pathlib.Path(sys.argv[1]) / k: v for k, v in ATLAS.items()}} if len(sys.argv) > 1 else PAGES
    for f, here in P.items(): f.write_text(put(f.read_text(encoding="utf-8"), here), encoding="utf-8")
    print("menu written in", len(P), "pages")

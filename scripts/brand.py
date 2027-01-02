"""One look for every page in every repo: colours, type, header and footer. Change it here, then run:

    python scripts/brand.py ../clinical-decision-atlas

Each page keeps the block between <!--brand--> and <!--/brand-->, and the one between <!--foot--> and <!--/foot-->. This file writes both.
Templates are listed in PAGES and ATLAS below. Rebuild the pages made from them afterwards.

Use these classes and no others for shared things: .in (page width), .night (dark band), .lead, .soft, .btn and .btn.two, .state (the status line).
The three marks mean one thing only, how far AI should go: blue square acts, gold circle recommends, red triangle informs. Never use their colours for
buttons, links, charts or warnings. Those are ink and grey.
"""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]; A, T, G = "https://abrahamnash.github.io/clinical-decision-atlas/", "https://abrahamnash.github.io/ai-cdss-toolkit/", "https://github.com/abrahamnash/"
IV, GB = "https://abrahamnash.github.io/iv-to-oral-cdss/app/", "https://abrahamnash.github.io/gaucher-cdss/tool/"
MENU = [("Atlas", A + "map/"), ("Tools", A + "tools/"), ("Hospitals", A + "world/"), ("Datasets", T + "open-data/catalog/"), ("Library", A + "library/")]
FOOT = [("Atlas", [("The decision map", A + "map/"), ("Existing tools and studies", T + "matches/"), ("Read by specialty", G + "clinical-decision-atlas/blob/main/specialties/README.md")]),
        ("Tools", [("All the tools", A + "tools/#all"), ("How a tool is built", T + "explore/"), ("Build your own", G + "ai-cdss-toolkit")]),
        ("Hospitals", [("The hospital map", A + "world/"), ("Running studies", A + "map/hospitals.html"), ("Work with us", A + "hospitals/")]),
        ("Data and research", [("Datasets", T + "open-data/catalog/"), ("Behind each tool", A + "library/"), ("Papers and code", T + "explore/#library"), ("Open code from labs", T + "library/labs/")]),
        ("About", [("Who we are", A + "about/"), ("Correct something", A + "about/#correct"), ("Source code", G + "clinical-decision-atlas")])]
PAGES = {ROOT / "matches/index.html": "Atlas", ROOT / "open-data/catalog/index.html": "Datasets", ROOT / "explore/index.html": "Tools", ROOT / "library/labs/template.html": "Library", ROOT / "library/landscape/map_template.html": "Hospitals"}
ATLAS = {"site/template.html": "Home", "map/template.html": "Atlas", "site/tools.html": "Tools", "site/tool.html": "Tools", "library/index.html": "Library", "hospitals/index.html": "Hospitals", "world/index.html": "Hospitals", "about/index.html": "About"}
PRODUCTS = {"iv-to-oral-cdss/app/page.html": "Tools", "gaucher-cdss/tool/page.html": "Tools"}
STATUS = "Research only. An open first draft, not yet reviewed by clinicians. Never use it for patient care."
MARKS = '<svg viewBox="0 0 44 12" aria-hidden="true"><path class="mA" d="M0 0h12v12H0z"/><circle class="mB" cx="22" cy="6" r="6"/><path class="mC" d="M38 0l6 12H32z"/></svg>'
CSS = """@font-face{font-family:"Hanken Grotesk";src:local("Hanken Grotesk Variable"),url("https://abrahamnash.github.io/clinical-decision-atlas/assets/font/hanken-grotesk.woff2") format("woff2");font-weight:100 900;font-display:swap}
:root{color-scheme:light dark;--bg:light-dark(#fff,#0b0e12);--ink:light-dark(#111315,#f3f0e9);--soft:light-dark(#5b6168,#a7adb4);--line:light-dark(#e1e4e7,#2a3038);--panel:light-dark(#f4f5f6,#151a20);--A:light-dark(#1f6fd6,#5b9df0);--B:light-dark(#a87400,#e0ae3a);--C:light-dark(#c2392b,#f0616d);--font:"Hanken Grotesk",system-ui,-apple-system,"Segoe UI",sans-serif}
.night{color-scheme:dark;background:#0b0e12;color:#f3f0e9;--bg:#0b0e12;--ink:#f3f0e9;--soft:#a7adb4;--line:#2a3038;--panel:#151a20;--A:#5b9df0;--B:#e0ae3a;--C:#f0616d}
.mA{fill:var(--A)}.mB{fill:var(--B)}.mC{fill:var(--C)}
.hd{position:relative;z-index:40;background:var(--bg);color:var(--ink);font:400 16px/1.3 var(--font);border-bottom:1px solid var(--line)}.embed .hd,.embed .ft{display:none}.hd .r{display:flex;align-items:center;gap:0 30px;min-height:64px;max-width:1280px;margin:0 auto;padding:0 max(18px,4vw)}.hd a{color:inherit;text-decoration:none;display:flex;align-items:center;min-height:44px;white-space:nowrap}.hd a:hover{text-decoration:underline;text-underline-offset:6px;text-decoration-thickness:1px}.hd .l{gap:10px;font-weight:600;font-size:17px;letter-spacing:-.01em;margin-right:auto}.hd .l svg{width:40px;height:11px;flex:none}.hd a[aria-current=page]{font-weight:600}.hd .gh svg{width:22px;height:22px;fill:currentColor}.hd details{display:none}.hd :focus-visible,.ft :focus-visible,.btn:focus-visible{outline:3px solid var(--ink);outline-offset:3px}
@media(max-width:860px){.hd .r>a:not(.l){display:none}.hd details{display:block}.hd summary{list-style:none;cursor:pointer;min-height:44px;display:flex;align-items:center;padding:0 18px;border:1px solid var(--line);border-radius:22px;font-weight:600}.hd summary::-webkit-details-marker{display:none}.hd details>div{position:absolute;left:0;right:0;top:100%;background:var(--bg);border-bottom:1px solid var(--line);padding:6px max(18px,4vw) 18px}.hd details a{min-height:54px;font-size:20px}.hd details a+a{border-top:1px solid var(--line)}}@media(max-width:350px){.hd .l svg{display:none}}
.ft{background:var(--bg);color:var(--ink);border-top:1px solid var(--line);font:400 16px/1.5 var(--font);padding:56px 0 48px}.ft .r{max-width:1280px;margin:0 auto;padding:0 max(18px,4vw)}.ft .c{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:36px 32px}.ft b{display:block;font-weight:600;margin-bottom:8px}.ft a{display:block;color:var(--soft);text-decoration:none;padding:5px 0}.ft a:hover{color:var(--ink);text-decoration:underline;text-underline-offset:4px}.ft p{margin:44px 0 0;max-width:none;color:var(--soft);font-size:15px}.ft p strong{color:var(--ink);font-weight:600}@media(max-width:900px){.ft .c{grid-template-columns:repeat(2,minmax(0,1fr))}}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:0 24px;border-radius:25px;background:var(--ink);color:var(--bg);border:1px solid var(--ink);font:600 17px/1.2 var(--font);text-decoration:none;cursor:pointer}.btn:hover{opacity:.86}.btn.two{background:none;color:var(--ink);border-color:color-mix(in srgb,var(--ink) 38%,transparent)}
.state{display:flex;flex-wrap:wrap;gap:8px 22px;list-style:none;margin:0;padding:0;font:400 15px/1.3 var(--font);color:var(--soft)}.state li{display:flex;align-items:center;gap:8px}.state li::before{content:"";width:11px;height:11px;border-radius:50%;border:1.5px solid var(--soft);flex:none}.state .y{color:var(--ink)}.state .y::before{background:var(--ink);border-color:var(--ink)}"""
BASE = """*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:400 18px/1.5 var(--font);overflow-x:clip;-webkit-font-smoothing:antialiased}h1,h2,h3{font-family:var(--font);font-weight:600;margin:0;text-wrap:balance}h1{font-size:clamp(40px,5.4vw,76px);line-height:1.02;letter-spacing:-.032em}h2{font-size:clamp(30px,3.7vw,50px);line-height:1.06;letter-spacing:-.026em}h3{font-size:22px;line-height:1.2;letter-spacing:-.012em}p{margin:0;max-width:62ch}a{color:inherit;text-underline-offset:4px;text-decoration-thickness:1px}img{max-width:100%;height:auto;display:block}button,input,select{font:inherit;color:inherit}.in{max-width:1280px;margin:0 auto;padding:0 max(18px,4vw)}.lead{font-size:clamp(19px,1.7vw,23px);line-height:1.42;color:var(--soft);max-width:56ch}.soft{color:var(--soft)}[hidden]{display:none!important}@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}"""
GH = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 0a8 8 0 0 0-2.53 15.59c.4.07.55-.17.55-.38v-1.34c-2.23.48-2.7-1.07-2.7-1.07-.36-.93-.89-1.17-.89-1.17-.73-.5.05-.49.05-.49.8.06 1.23.83 1.23.83.72 1.22 1.87.87 2.33.66.07-.52.28-.87.5-1.07-1.77-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.6 7.6 0 0 1 4 0c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48v2.2c0 .21.15.46.55.38A8 8 0 0 0 8 0"/></svg>'


def head(here, night=False):
    a = lambda n, u: f'<a href="{u}"' + (' aria-current="page"' if n == here else "") + f">{n}</a>"; L = "".join(a(n, u) for n, u in MENU)
    return f'<!--brand--><style>{CSS}</style><header class="hd{" night" if night else ""}"><div class="r"><a class="l" href="{A}">{MARKS}Clinical Decision Atlas</a>{L}<a class="gh" href="{G}clinical-decision-atlas" aria-label="Source code on GitHub">{GH}</a><details><summary>Menu</summary><div>{L}<a href="{G}clinical-decision-atlas">Source code</a></div></details></div></header><!--/brand-->'


def foot(): return '<!--foot--><footer class="ft"><div class="r"><div class="c">' + "".join(f"<div><b>{t}</b>" + "".join(f'<a href="{u}">{n}</a>' for n, u in L) + "</div>" for t, L in FOOT) + f"</div><p><strong>{STATUS}</strong> The Atlas, the toolkit and IV to Oral are open source. Made by Abraham Nash, a medical doctor and computer scientist.</p></div></footer><!--/foot-->"


def put(page, here, night=False):
    """The same page with the shared header first and the shared footer last."""
    page = re.sub(r"<!--(menu|brand|foot)-->.*?<!--/\1-->\n?", "", page, flags=re.S); i = page.index("<body"); j = page.index(">", i) + 1; page = page[:j] + "\n" + head(here, night) + "\n" + page[j:].lstrip("\n")
    k = page.find("<!--footer here-->"); e = page.rindex("</body>") if k < 0 else k + len("<!--footer here-->"); return page[:e].rstrip("\n") + "\n" + foot() + "\n" + page[e:].lstrip("\n")


if __name__ == "__main__":
    P = {**PAGES, **{pathlib.Path(sys.argv[1]) / k: v for k, v in ATLAS.items()}, **{pathlib.Path(sys.argv[1]).parent / k: v for k, v in PRODUCTS.items()}} if len(sys.argv) > 1 else PAGES; n = 0
    for f, here in P.items():
        if f.exists(): f.write_text(put(f.read_text(encoding="utf-8"), here, here == "Home"), encoding="utf-8"); n += 1
    print("the shared look is written in", n, "pages")

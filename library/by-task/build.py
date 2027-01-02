"""Write the eleven task pages, README.md and sources.json from two files you can edit by hand.

    sources.csv    every paper, project, dataset and standard. One row each. This is the file to add to
    pages.json     the words around the tables: moments in the clinic, the drawing, what data is needed, the open jobs

    python library/by-task/build.py
"""
import csv, gzip, html, io, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT))
from scaffolds import CLINICAL, JOURNEY

SITE = "https://abrahamnash.github.io/"; ATLAS = SITE + "clinical-decision-atlas/map/"; REPO = "https://github.com/abrahamnash/ai-cdss-toolkit/"
COLUMNS = ["task", "type", "layer", "name", "link", "use", "what_it_gives", "where_in_our_code", "licence", "can_i_build_on_it", "checked"]
TYPES = ["paper", "code", "data", "standard", "existing tool"]; USES = ["Used", "Read", "Worth adding"]
LAYERS = {"data": "Data", "1 works it out": "1 Works it out", "2 shows why": "2 Shows why", "3 puts it in words": "3 Puts it in words", "screen": "Screen", "tests it": "Tests it"}
PLAIN = "  classDef default fill:transparent,stroke:#8b8b8b"          # lines and words only, so a diagram reads in light and dark
STATUS = "Research only. No clinician has reviewed it. Never use it for patient care."


def read_sources():
    """The rows of sources.csv, each checked. A slip stops here with the line to fix."""
    with open(HERE / "sources.csv", encoding="utf-8-sig", newline="") as f: rows = list(csv.DictReader(f))
    for n, r in enumerate(rows, 2):
        for what, ok in (("columns", list(r) == COLUMNS and None not in r.values()), ("task", r["task"] in JOURNEY), ("type", r["type"] in TYPES), ("layer", r["layer"] in LAYERS), ("use", r["use"] in USES), ("link", re.match(r"https?://\S+$", r["link"] or "")), ("name", r["name"]), ("what_it_gives", r["what_it_gives"]), ("checked, with a date", re.search(r"\d{4}-\d\d-\d\d$", r["checked"] or "")), ("where_in_our_code", bool(r["where_in_our_code"]) == (r["use"] == "Used"))):
            if not ok: raise SystemExit(f"sources.csv, line {n} ({r.get('name')}): check the {what}.")
    return rows


def decisions(): return {r["id"]: r for r in csv.DictReader(io.TextIOWrapper(gzip.open(ROOT / "cdss/starter/atlas.csv.gz"), encoding="utf-8"))}


def table(heads, rows): return ["| " + " | ".join(heads) + " |", "| " + " | ".join([":---"] * len(heads)) + " |"] + ["| " + " | ".join(str(c).replace("|", "\\|") for c in r) + " |" for r in rows] + [""]
def named(r): return f"[{r['name']}]({r['link']})"
def code(r): f, fn = r["where_in_our_code"].split(", "); return f"[`{fn}`](../../{f})"
def licence(r): return r["can_i_build_on_it"] + (f" ({r['licence']})" if r["licence"] not in ("Paper", "") else "")


def by_layer(rows):
    """In the order data goes through the tool. The layer is written once, at the first of its rows."""
    out, last = [], None
    for r in sorted(rows, key=lambda r: list(LAYERS).index(r["layer"])): out.append((f"**{LAYERS[r['layer']]}**" if r["layer"] != last else "", r)); last = r["layer"]
    return out


def side_by_side(left, right):
    """The record on the left, our card on the right, drawn in plain characters so it works anywhere."""
    n = max(len(left), len(right)); pad = lambda L: L + [""] * (n - len(L)); a, b = max(map(len, left)), max(map(len, right))
    row = lambda x, y: f"│ {x:<{a}} │  │ {y:<{b}} │"
    return ["```text", f"  {'The record':<{a + 4}}  Our card", f"┌{'─' * (a + 2)}┐  ┌{'─' * (b + 2)}┐"] + [row(x, y) for x, y in zip(pad(left), pad(right))] + [f"└{'─' * (a + 2)}┘  └{'─' * (b + 2)}┘", "```", ""]


def diagram(p, used):
    """Sources, record, three layers, screen, decision. What is inside each box comes from the Used rows."""
    def box(layer, title, own=""):
        names = list(dict.fromkeys(r["name"].split(",")[0] for r in used if r["layer"] == layer and r["type"] != "data")); more = len(names) - 4; names = names[:4] + ([f"and {more} more"] if more > 0 else [])
        return f'["<b>{title}</b><br/>' + "<br/>".join(html.escape(x, quote=False).replace('"', "'") for x in names or [own]) + '"]'
    L = ["```mermaid", '%%{init: {"flowchart": {"nodeSpacing": 24, "rankSpacing": 28}}}%%', "flowchart TB", f'  S["<b>Sources</b><br/>{", ".join([p["feeds"][0]] + [x[0].lower() + x[1:] for x in p["feeds"][1:]])}"] --> R["<b>The record</b><br/>{" ".join(p["reads"])}"] --> T', '  subgraph T["The tool"]', "    direction LR"]
    L += [f"    A{box('1 works it out', '1 Works it out')} --> B{box('2 shows why', '2 Shows why', p['own'].get('2', ''))} --> C{box('3 puts it in words', '3 Puts it in words', p['own'].get('3', ''))}", "  end"]
    return L + [f'  T --> V["<b>Screen</b><br/>{p["own"]["screen"]}"] --> D(["<b>{p["decision"]}</b><br/>The clinician decides"])', f"  X{box('tests it', 'Tests it')} -.-> T", PLAIN, "  style T fill:transparent,stroke:#8b8b8b", "```", ""]


def page(t, rows, P, D):
    p, mine = P[t], [r for r in rows if r["task"] == t]; of = lambda u: [r for r in mine if r["use"] == u]; used = of("Used"); i = JOURNEY.index(t); near = [f"[{CLINICAL[x]}]({x}.md)" for x in JOURNEY[max(0, i - 1):i] + JOURNEY[i + 1:i + 2]]
    L = [f"# {CLINICAL[t]}", "", f"**{p['line']}**", "", f"[All eleven tasks](README.md) · [Every decision of this kind]({ATLAS}#{t}) · [Add something](#add-something)", "", "## In the clinic", ""]
    for d, words in p["moments"]:
        if D[d]["scaffold"] != t: raise SystemExit(f"pages.json: {d} is a decision for {D[d]['scaffold']}, and it sits under {t}.")
        who, rest = words.split(". ", 1); L += [f"- **{who}.** {rest} [{D[d]['question']}]({ATLAS}#{d}) `{d}`"]
    L += ["", "## The tool", "", f"**In:** {p['goes_in']}", "", f"**Out:** {p['comes_out']}", ""] + side_by_side(p["record"], p["card"]) + ["Made-up patient, made-up limits. The numbers come from our example.", "", f"[**Try the example**]({SITE}ai-cdss-toolkit/scaffolds/{t}/example/) · [Read the code](../../scaffolds/{t}/scaffold.py) · [What it scored](../../scaffolds/{t}/README.md)", ""]
    L += ["## What it is built from", "", "Many sources feed the record. The tool runs over it in three layers, and a screen sits on top.", ""] + diagram(p, used) + ["### Used: this runs in our code today", ""] + table(["Layer", "Source", "What it gives", "Where it runs"], [(y, named(r), r["what_it_gives"], code(r)) for y, r in by_layer(used)])
    L += ["## What shaped it", "", "**Read:** these shaped our choices. None of their code is in ours.", ""] + table(["Layer", "Source", "What we took from it"], [(y, named(r), r["what_it_gives"]) for y, r in by_layer(of("Read"))])
    add = [r for r in of("Worth adding") if r["type"] != "data"]; L += ["## Worth adding", "", "Found, and not run by us yet."]
    for head, keep in (("A stronger engine, or an idea for one", ("1 works it out",)), ("A way to show reasons, and to say them", ("2 shows why", "3 puts it in words")), ("A better test, screen or link to the record", ("tests it", "screen", "data"))):
        part = [r for r in add if r["layer"] in keep]
        if part: L += ["", f"### {head}", ""] + table(["Source", "What it would add", "Can I build on it?"], [(named(r), r["what_it_gives"], licence(r)) for r in part])[:-1]
    L += ["", "## Data to train it", "", f"**The table must hold:** {p['must_hold']}", ""] + table(["Dataset", "What is in it", "Can I build on it?"], [(named(r) + (" **Used**" if r["use"] == "Used" else ""), r["what_it_gives"], licence(r)) for r in mine if r["type"] == "data"]) + [f"**What nobody has:** {p['nobody']}", "", f"[Search all 22,834 datasets]({SITE}ai-cdss-toolkit/open-data/catalog/)", ""]
    L += ["## What's missing", "", "Pick one. The sizes are our guesses.", ""]
    for n, j in enumerate(p["jobs"], 1): L += [f"{n}. **{j['job']}.** {j['size']}.", f"   - **Look in:** {j['look_in']}.", f"   - **Search for:** {j['search_for']}", f"   - **Good looks like:** {j['good_looks_like']}.", f"   - **How to add it:** {j['how_to_add'].rstrip('.')}."]
    L += ["", "## Add something", "", f"1. Open [`sources.csv`]({REPO}edit/main/library/by-task/sources.csv) and copy this row under the other `{t}` rows:", "", "```csv", f'{t},data,data,Name of the dataset,https://doi.org/10.1234/example,Worth adding,"What is in it, in one plain line",,CC BY 4.0,"Any use, with credit",link opened 2027-01-31', "```", "", f"2. Run `python library/by-task/build.py`. This page changes.", "3. Open a pull request. [How we check it](../../CONTRIBUTING.md).", "", f"The columns, in order: {', '.join(f'`{x}`' for x in COLUMNS)}.", "", f"Layers: {', '.join(f'`{x}`' for x in LAYERS)}. Types: {', '.join(f'`{x}`' for x in TYPES)}. `Used` needs the file and function in `where_in_our_code`.", "", "---", "", f"Next to this: {' · '.join(near)}", "", f"*{STATUS}*", ""]
    return "\n".join(L)


def readme(rows, P):
    n = lambda t, u: sum(r["task"] == t and r["use"] == u for r in rows); N = lambda u: sum(r["use"] == u for r in rows)
    L = ["# From a moment in the clinic to the code", "", "**We map the decisions physicians make, then build one tool for each kind.** This folder shows, for all eleven kinds, what runs inside the tool, which research it comes from, and what is still missing.", ""]
    L += ["## The idea, and the papers behind it", ""] + [f"- **[{b['name']}]({b['link']}).** {b['says']}" for b in P["behind"]] + [""]
    L += ["So every tool here has the same shape. Many sources feed the record: notes, results, scans, traces, orders and devices. The tool runs over it in **three layers**:", "", "1. **Works it out.** Statistics and machine learning.", "2. **Shows why.** The facts that moved the answer, and what would change it.", "3. **Puts it in words.** Today these are our own fixed sentences. A language model has to earn its place.", "", "A screen sits on top, and the clinician decides. You can swap any layer for your own. Each page below follows one chain:", ""]
    L += ["```mermaid", '%%{init: {"flowchart": {"rankSpacing": 16, "padding": 8}}}%%', "flowchart LR", '  M["A moment<br/>in clinic"] --> D["The<br/>decision"] --> T["Our<br/>tool"] --> C["The code<br/>inside it"] --> R["Research<br/>behind it"] --> A["The<br/>data"] --> G["What is<br/>missing"]', PLAIN, "```", ""]
    L += ["## The eleven tasks", "", "In the order a patient meets them.", ""] + table(["Clinical task", "A moment in the clinic", "Used", "Read", "Worth adding", "Biggest gap"], [(f"[**{CLINICAL[t]}**]({t}.md)", P[t]["short"], n(t, "Used"), n(t, "Read"), n(t, "Worth adding"), P[t]["gap"]) for t in JOURNEY])
    L += ["**Used** means its method or code runs in ours today. **Read** means it shaped a choice we made. **Worth adding** means we found it and haven't run it.", ""]
    L += ["## Find something", "", "| To find | Do this |", "| :--- | :--- |", f"| A paper, project or dataset | Open [`sources.csv`](sources.csv) and type in GitHub's \"Search this file\" box |", "| A decision, such as *blood thinner* | `python -m cdss find \"blood thinner\"`, or [the Atlas](" + ATLAS + ") |", "| Every kind of tool | `python -m cdss scaffolds` |", f"| The wider library | [Search the web page]({SITE}clinical-decision-atlas/library/) |", ""]
    L += ["## Add something", "", "`sources.csv` is the only file you need to edit. Each row is one source for one task. Then run:", "", "```bash", "pip install -e .", "python library/by-task/build.py", "```", "", "It rewrites the eleven pages, this one and `sources.json`. If a row has a slip, it names the line. The words around the tables are in [`pages.json`](pages.json).", ""]
    L += ["## How far to trust it", "", f"{len(rows)} rows: {N('Used')} Used, {N('Read')} Read and {N('Worth adding')} Worth adding. Some sources serve more than one task. An AI chose and described them. The last column, `checked`, says how each was checked and when. A test runs each tool and confirms that every function named under Used is truly called. Most papers were read as summaries, so open the source before you quote it.", "", f"*{STATUS}*", ""]
    return "\n".join(L)


def small(rows, P):
    """The same rows for the website, without repeating the column names."""
    return {"columns": COLUMNS, "layers": LAYERS, "behind": P["behind"], "tasks": {t: {"name": CLINICAL[t], "asks": P[t]["line"], "moment": P[t]["short"], "gap": P[t]["gap"], "page": f"library/by-task/{t}.md"} for t in JOURNEY}, "rows": [[r[c] for c in COLUMNS] for r in rows]}


def files():
    """Everything this writes, as name -> text. The test compares it with what is on disk."""
    rows, P, D = read_sources(), json.loads((HERE / "pages.json").read_text(encoding="utf-8")), decisions()
    return {**{f"{t}.md": page(t, rows, P, D) for t in JOURNEY}, "README.md": readme(rows, P), "sources.json": json.dumps(small(rows, P), ensure_ascii=False, separators=(",", ":")) + "\n"}


if __name__ == "__main__":
    F = files()
    for name, text in F.items(): (HERE / name).write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote {len(F)} files in {HERE.relative_to(ROOT)}")

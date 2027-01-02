"""The command line. `python -m cdss` lists what it can do."""
import argparse, json, sys
from .starter import KINDS, atlas, find, finished, make as make_kit

def tests(gates):
    """The tests a tool must pass, in plain words."""
    return "The tests it must pass:\n" + "\n".join(f"  {'passed    ' if g['passed'] else 'NOT PASSED'}  {g['asks']} {g['found']}" for g in gates)


def main(argv=None):
    from scaffolds import CLINICAL, JOURNEY, NAMES, project
    p = argparse.ArgumentParser(prog="python -m cdss", description="Turn a medical decision into a working tool. Research only, never for patient care."); s = p.add_subparsers(dest="do"); text = lambda q: (q.add_argument("--question"), q.add_argument("--facts", help='split by ";"'), q.add_argument("--options", help='split by "/"'), q.add_argument("--folder"))
    f = s.add_parser("find", help="search every decision in the Atlas"); f.add_argument("words", nargs="+")
    s.add_parser("scaffolds", help="list the eleven clinical tasks and the code for each")
    n = s.add_parser("new", help="make a working tool for one decision"); n.add_argument("id", nargs="?", help="an id from find, such as cardio-176"); n.add_argument("--scaffold", choices=NAMES); text(n)
    t = s.add_parser("train", help="learn from a table of your own, and test"); t.add_argument("folder", help="the tool: its folder, or its id"); t.add_argument("--data", help="a CSV file. It never leaves this computer")
    e = s.add_parser("refresh", help="make the example people again after you edit config.json"); e.add_argument("folder")
    a = s.add_parser("ask", help="one answer for one person"); a.add_argument("folder"); a.add_argument("case", help="a JSON file with the facts")
    v = s.add_parser("serve", help="answer over the web, for a browser or a hospital record system"); v.add_argument("folder"); v.add_argument("--port", type=int, default=8080)
    r = s.add_parser("drift", help="have this month's patients changed from those it learned from?"); r.add_argument("folder"); r.add_argument("--data", required=True, help="a CSV file of new people")
    k = s.add_parser("kit", help="the teaching kit: three layers, in the smallest possible code"); k.add_argument("id", nargs="?"); k.add_argument("--kind", choices=KINDS); text(k); a = p.parse_args(argv)
    if a.do == "scaffolds": print("\n".join(f"{CLINICAL[x]:<26} {NAMES[x]:<44} {x}" for x in JOURNEY)); return 0
    if a.do == "find":
        R, done = find(" ".join(a.words)), finished()
        if not R: print("Nothing found. Try fewer or simpler words."); return 0
        print("\n".join(f"{r['id']:<14} {r['question']}\n{'':<14} {r['specialty']}. {CLINICAL[r['scaffold']]}{'. Starts with real units and example safety rules' if r['id'] in done else ''}" for r in R)); print(f"\nMake a tool for one:  python -m cdss new {next((r['id'] for r in R if r['id'] in done), R[0]['id'])}"); return 0
    if a.do in ("new", "kit"):
        d = next((r for r in atlas() if r["id"] == a.id), None) if a.id else {"question": a.question, "facts": a.facts or "", "options": a.options or "", "kind": ""} if a.question else None; kind = getattr(a, "scaffold" if a.do == "new" else "kind")
        if not d: print(f"There is no decision called {a.id}." if a.id else "Give an id, or a --question.", "Search with: python -m cdss find <words>"); return 1
        if not a.id and not kind: print(f"Say which kind it is, with --{'scaffold' if a.do == 'new' else 'kind'}. See: python -m cdss scaffolds"); return 1
        try: to = project.make(d, a.folder, kind) if a.do == "new" else make_kit(d, a.folder, kind)
        except (ValueError, FileExistsError) as e: print(e); return 1
        if a.do == "kit": print(f"Made {to}\n\nNext:\n  cd {to}\n  python run.py --page     see all three layers answer for one made-up person"); return 0
        r = project.run(to); ready = d.get("id") in finished() and kind in (None, r["scaffold"]); name = a.id if a.id and to == project.place(a.id).resolve() else to
        print(f"{d['question']}\n{CLINICAL[r['scaffold']]}. {'It starts with real units, example safety rules and made-up patients. The limits are made up.' if ready else 'Everything is on a made-up scale, 0 to 10, until you give it real units and safety rules in config.json.'}\n\n{tests(r['gates'])}\n\n{r['verdict']}")
        if project.toolkit(to): print("\nWarning: this folder is inside the toolkit, so git may mix your tool with ours. Keep yours somewhere else, with --folder.")
        print(f"\nSee it:       open {to / 'results/screen.html'}\nMake it real: {to / 'README.md'}\nYour data:    python -m cdss train {name} --data yours.csv"); return 0
    try: tool = project.find_tool(a.folder) if a.do else None
    except ValueError as e: print(e); return 1
    if a.do in ("train", "drift"):
        table = project.find_table(tool, a.data) if a.data else None
        if a.data and not table: print(f"There is no table called {a.data} here, or in {tool}, or in {tool / 'data/private'}. Put it in data/private: git ignores that folder."); return 1
        try:
            if a.do == "train": r = project.run(tool, table); print(f"{tests(r['gates'])}\n\n{r['verdict']}\n\nSee it: open {(tool / 'results/screen.html').resolve()}"); return 0
            print(project.drift(tool, table)); return 0
        except (ValueError, OSError, KeyError) as e: print(f"Can't use that table: {e}"); return 1
    if a.do == "refresh": print(f"Made {project.refresh(tool) / 'data/example.csv'} again. Now run: python -m cdss train {a.folder}"); return 0
    if a.do == "ask":
        try: print(project.ask(tool, json.load(open(a.case, encoding="utf-8"))).text()); return 0
        except (OSError, ValueError, KeyError) as e: print(f"Can't answer: {e}"); return 1
    if a.do == "serve": h = project.serve(tool, a.port); print(f"Open http://127.0.0.1:{a.port}. Record systems: /cds-services. Stop with Ctrl+C."); h.serve_forever()
    p.print_help(); print('\nNew here? Try:  python -m cdss find "blood clot"'); return 0


if __name__ == "__main__":
    try: sys.exit(main())
    except BrokenPipeError: sys.stderr.close()       # someone piped it into `head`. Nothing is wrong

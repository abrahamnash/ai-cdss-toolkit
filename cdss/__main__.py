"""The command line. `python -m cdss` lists what it can do."""
import argparse, json, pathlib, sys
from .starter import KINDS, atlas, find, make as make_kit

def main(argv=None):
    from scaffolds import CLINICAL, JOURNEY, NAMES, project
    p = argparse.ArgumentParser(prog="python -m cdss", description="Turn a medical decision into a working tool. Research only."); s = p.add_subparsers(dest="do"); text = lambda q: (q.add_argument("--question"), q.add_argument("--facts", help='split by ";"'), q.add_argument("--options", help='split by "/"'), q.add_argument("--folder"))
    f = s.add_parser("find", help="search every decision in the Atlas"); f.add_argument("words", nargs="+")
    s.add_parser("scaffolds", help="list the scaffolds and what each one answers")
    n = s.add_parser("new", help="make a working tool for one decision, on the right scaffold"); n.add_argument("id", nargs="?", help="an Atlas id, such as hospit-017"); n.add_argument("--scaffold", choices=NAMES); text(n)
    t = s.add_parser("train", help="learn from a table of your own, and test"); t.add_argument("folder"); t.add_argument("--data", help="a CSV file. It never leaves this computer")
    e = s.add_parser("refresh", help="make the example table again after editing config.json"); e.add_argument("folder")
    a = s.add_parser("ask", help="one answer for one person"); a.add_argument("folder"); a.add_argument("case", help="a JSON file with the facts")
    v = s.add_parser("serve", help="answer over the web, for a hospital record system"); v.add_argument("folder"); v.add_argument("--port", type=int, default=8080)
    k = s.add_parser("kit", help="the teaching kit: three layers, in the smallest possible code"); k.add_argument("id", nargs="?"); k.add_argument("--kind", choices=KINDS); text(k); a = p.parse_args(argv)
    if a.do == "scaffolds": print("\n".join(f"{CLINICAL[x]:<30} {x:<10} {NAMES[x]}" for x in JOURNEY)); return 0
    if a.do == "find": print("\n".join(f"{r['id']:<14} {r['question']}\n{'':<14} {r['specialty']}. {r['clinical_task']} ({r['scaffold']})" for r in find(" ".join(a.words))) or "Nothing found. Try fewer words."); return 0
    if a.do in ("new", "kit"):
        d = next((r for r in atlas() if r["id"] == a.id), None) if a.id else {"question": a.question, "facts": a.facts or "", "options": a.options or "", "kind": ""} if a.question else None; kind = getattr(a, "scaffold" if a.do == "new" else "kind")
        if not d: print("No such decision. Search with: python -m cdss find <words>"); return 1
        if not a.id and not kind: print(f"Say which kind it is, with --{'scaffold' if a.do == 'new' else 'kind'}. See: python -m cdss scaffolds"); return 1
        try: to = project.make(d, a.folder, kind) if a.do == "new" else make_kit(d, a.folder, kind)
        except (ValueError, FileExistsError) as e: print(e); return 1
        if a.do == "kit": print(f"Made {to}\n\nNext:\n  cd {to}\n  python run.py --page     see all three layers answer for one invented person"); return 0
        r = project.run(to); print(f"Made {to}\nKind of decision: {CLINICAL[r['scaffold']].lower()}. Scaffold: {r['scaffold']}\n\n" + "\n".join(f"  {'pass' if g['passed'] else 'FAIL'}  {g['asks']} {g['found']}" for g in r["gates"]) + f"\n\n{r['verdict']}\n\nOpen {to / 'results/screen.html'} to see it. README.md says how to make it real."); return 0
    if a.do == "train":
        try: inside = pathlib.Path(a.folder) / (a.data or ""); r = project.run(a.folder, a.data if not a.data or pathlib.Path(a.data).exists() or not inside.exists() else inside)
        except (ValueError, OSError, KeyError) as e: print(f"Can't use that table: {e}"); return 1
        print("\n".join(f"  {'pass' if g['passed'] else 'FAIL'}  {g['asks']} {g['found']}" for g in r["gates"]) + f"\n\n{r['verdict']}"); return 0
    if a.do == "refresh": print(f"Made {project.refresh(a.folder) / 'data/example.csv'} again."); return 0
    if a.do == "ask":
        try: print(project.ask(a.folder, json.load(open(a.case, encoding="utf-8"))).text()); return 0
        except (OSError, ValueError, KeyError) as e: print(f"Can't answer: {e}"); return 1
    if a.do == "serve": h = project.serve(a.folder, a.port); print(f"Open http://127.0.0.1:{a.port}. Record systems: /cds-services. Stop with Ctrl+C."); h.serve_forever()
    p.print_help(); return 0

if __name__ == "__main__": sys.exit(main())

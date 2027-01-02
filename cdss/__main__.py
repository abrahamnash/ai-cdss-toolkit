"""The command line. `python -m cdss` lists what it can do."""
import argparse, sys
from .starter import KINDS, atlas, find, make

def main(argv=None):
    p = argparse.ArgumentParser(prog="python -m cdss", description="Turn a medical decision into a working three-layer starting point. Research only."); s = p.add_subparsers(dest="do")
    f = s.add_parser("find", help="search the 10,720 decisions in the Atlas"); f.add_argument("words", nargs="+")
    n = s.add_parser("new", help="make a kit for one decision"); n.add_argument("id", nargs="?", help="an Atlas id, such as infect-027"); n.add_argument("--folder"); n.add_argument("--kind", choices=KINDS); n.add_argument("--question"); n.add_argument("--facts", help='split by ";"'); n.add_argument("--options", help='split by "/"')
    s.add_parser("kinds", help="the five kinds of decision"); a = p.parse_args(argv)
    if a.do == "kinds": print("\n".join(f"{k:<16} {v}" for k, v in KINDS.items())); return 0
    if a.do == "find":
        R = find(" ".join(a.words)); print("\n".join(f"{r['id']:<14} {r['question']}\n{'':<14} {r['specialty']}. {r['kind']}" for r in R) or "Nothing found. Try fewer words."); return 0
    if a.do == "new":
        if a.id: d = next((r for r in atlas() if r["id"] == a.id), None)
        else: d = {"question": a.question, "facts": a.facts or "", "options": a.options or "", "kind": ""} if a.question else None
        if not d: print("No such decision. Search with: python -m cdss find <words>"); return 1
        if not a.id and not a.kind: print("Say which kind it is, with --kind. See: python -m cdss kinds"); return 1
        try: to = make(d, a.folder, a.kind)
        except (ValueError, FileExistsError) as e: print(e); return 1
        print(f"Made {to}\n\nNext:\n  cd {to}\n  python run.py            see all three layers answer for one invented person\n  python run.py --page     the same, as a page\n  python -m pytest         check it\n\nThen open kit.json. Every number in it is invented."); return 0
    p.print_help(); return 0

if __name__ == "__main__": sys.exit(main())

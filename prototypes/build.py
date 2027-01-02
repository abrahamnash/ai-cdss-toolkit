"""Makes one page per prototype from three small files: demo.json (people and facts), logic.js (the rules) and the shared parts.

    python prototypes/build.py            build every folder that has a demo.json
    python prototypes/build.py right-bed  build one

To add a prototype: copy a folder, change demo.json and logic.js, run this, then add a row to README.md and a few cases to test_prototypes.py.
"""
import json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import brand  # noqa: E402  the shared colours, type, header and footer

PARTS = HERE / "parts"


def folders(): return sorted(p.parent for p in HERE.glob("*/demo.json"))


def page(folder):
    """The whole page as text. Nothing is fetched when it opens except the typeface."""
    read = lambda p: p.read_text(encoding="utf-8")
    demo = json.loads(read(folder / "demo.json"))
    strip = lambda s: "\n".join(line for line in s.splitlines() if "module.exports" not in line)
    code = "\n".join(strip(read(f)) for f in (PARTS / "engines.js", folder / "logic.js", PARTS / "tool.js", PARTS / "screen.js"))
    data = json.dumps(demo, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = read(PARTS / "page.html").replace("<!--TITLE-->", f"{demo['name']}: {demo['question']}").replace("<!--ABOUT-->", demo["about"])
    html = html.replace("/*CSS*/", read(PARTS / "style.css").replace("/*BASE*/", brand.BASE)).replace("/*DATA*/null", data).replace("/*CODE*/", code)
    return brand.put(html, "Tools")


if __name__ == "__main__":
    for f in folders():
        if len(sys.argv) < 2 or f.name in sys.argv[1:]:
            (f / "index.html").write_text(page(f), encoding="utf-8"); print("built", f.name)

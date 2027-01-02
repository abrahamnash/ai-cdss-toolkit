"""From one decision to a folder that works. `python -m cdss new <id>` calls make(), then run().

    make(decision, folder)     writes config.json, made-up data, documents and tests
    refresh(folder)            makes the example table again after you edit config.json
    run(folder, table)         learns, tests, and writes results/ with the report and the screen
    ask(folder, case)          one answer
    serve(folder)              the same answer over the web, for a hospital record system (CDS Hooks) or a browser
"""
import csv, datetime, html, json, pathlib, re, sys
import joblib
import numpy as np
from . import CLINICAL, NAMES, load
from .core import read_table, split, write_table

HERE = pathlib.Path(__file__).parent
MADE_UP = "MADE UP. Every number here is a placeholder, and so is every person in the example data."


def config(d, name):
    """config.json for one decision. Facts and options come from the Atlas. Everything else is a clearly marked placeholder."""
    cut = lambda s, by, most: [x.strip().rstrip(".") for x in str(s).split(by) if x.strip()][:most]; facts, options = cut(d.get("facts", ""), ";", 6) or ["first fact", "second fact", "third fact"], cut(d.get("options", ""), "/", 4) or ["Option A", "Option B"]; T = load(name); own = json.loads(json.dumps(T.extra))
    facts = [f.replace(",", "") for f in facts]; facts += ["another fact"] * (len(facts) < 2)
    if name == "estimate": own.update(if_high=options[0], if_low=options[-1])
    if name == "time": own.update(act=options[0], wait=options[1] if len(options) > 1 else "Wait")
    return {"decision": {"id": d.get("id", ""), "question": d["question"], "field": d.get("specialty", ""), "problem": d.get("problem", "")}, "scaffold": name, "status": MADE_UP, "invented": True, "reviewed_by_clinician": None, "trained_on": None, "facts": [{"name": f, "unit": "", "possible": [0, 10], "fhir": None, "source": None} for f in facts], "options": options, **own}


def make(d, folder=None, name=None, settings=None):
    """settings: anything to put into config.json straight away, such as facts with their real units."""
    name = name or d.get("scaffold") or "choose"; to = pathlib.Path(folder or d.get("id") or re.sub(r"[^a-z0-9]+", "-", d["question"].lower()).strip("-")[:40]).resolve()
    if to.exists() and any(to.iterdir()): raise FileExistsError(f"{to} already has something in it. Give a new folder, and add your data after it is made.")
    return write(to, {**config(d, name), **(settings or {})})


def refresh(folder):
    """After config.json changes: make the example people and the table guide again. Your own documents stay as they are."""
    to = pathlib.Path(folder).resolve(); return write(to, json.loads((to / "config.json").read_text(encoding="utf-8")), again=True)


def write(to, c, again=False):
    name, d = c["scaffold"], c["decision"]; T = load(name); tool = T(c)
    for s in ("data", "results", "docs", "tests"): (to / s).mkdir(parents=True, exist_ok=True)
    rows = tool.made_up()
    if name == "read":
        P = np.stack([r["file"] for r in rows]); lo, hi = np.percentile(P, [.1, 99.9]); np.savez_compressed(to / "data/pictures.npz", pictures=(255 * np.clip((P - lo) / (hi - lo), 0, 1)).astype(np.uint8)); rows = [{**r, "file": f"data/pictures.npz#{i}"} for i, r in enumerate(rows)]
    if not again: (to / "config.json").write_text(json.dumps(tool.c, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"); (to / ".gitignore").write_text("# people's data and trained models stay where they are\ndata/private/\n*.joblib\n__pycache__/\n", encoding="utf-8")
    write_table(rows, to / "data/example.csv")
    what = {"question": d["question"], "name": name, "Name": CLINICAL[name], "asks": NAMES[name], "id": d.get("id") or "not in the Atlas yet", "columns": ", ".join(f"`{k}`" for k in rows[0]), "about": about(T), "facts": "\n".join(f"- {f['name']}" for f in c["facts"]), "options": "\n".join(f"- {o}" for o in c["options"])}
    for f in (HERE / "files").rglob("*"):
        if f.is_file() and "__pycache__" not in f.parts and (not again or f.parent.name == "data"): t = f.read_text(encoding="utf-8"); out = to / f.relative_to(HERE / "files"); out.write_text(re.sub(r"\{\{(\w+)\}\}", lambda m: what.get(m[1], m[0]), t), encoding="utf-8")
    return to


def about(T):
    """What the scaffold's own file says about its table."""
    return sys.modules[T.__module__].__doc__.split("\n\n", 1)[1].strip()


def run(folder, table=None):
    """Learn from a table, test on people held back, and write everything down. Without a table it uses the made-up example."""
    to = pathlib.Path(folder); c = json.loads((to / "config.json").read_text(encoding="utf-8")); T = load(c["scaffold"]); tool = T(c); own = table is not None
    if hasattr(tool, "folder"): tool.folder = to
    rows = read_table(table or to / "data/example.csv"); lacking = [f for f in tool.facts if c["scaffold"] not in ("read", "allocate", "chase", "agree") and f not in rows[0]]
    if lacking: raise ValueError(f"The table has no column called {', '.join(lacking)}. Rename the column, or the fact in config.json.")
    learn, tune, held = split(rows, T.keep_together, parts=c.get("split", (.6, .2, .2))); tool.fit(learn, tune); R = tool.test(held); made_up = not own; d = R.to_dict()
    if not any(r.get("when") is not None for r in rows[:50]): d["notes"] = d["notes"] + ["The table has no `when` column, so people were held back at random. Add one to test on the newest."]
    d.update(question=c["decision"]["question"], rows=len(rows), learned_from=len(learn), made=str(datetime.date.today()), made_up=made_up, verdict=verdict(R, made_up, c.get("invented", True), c.get("reviewed_by_clinician"))); tool.said_ = d["verdict"]; tool.ready_ = own and not c.get("invented", True) and R.passed and bool(c.get("reviewed_by_clinician")); (to / "results/report.json").write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"); (to / "results/report.md").write_text(report_page(d), encoding="utf-8"); joblib.dump(tool, to / "model.joblib"); (to / "results/screen.html").write_text(screen(tool, d, held if made_up else None, typical(tool, rows) if own else None, to / "screen.html"), encoding="utf-8"); return d


def verdict(R, made_up, placeholders, clinician):
    bad = [g.asks for g in R.gates if not g.passed]
    if made_up: return "A practice run on made-up people. It shows the parts work. It says nothing about real patients."
    if placeholders: return f"Not ready. config.json still holds made-up numbers. Replace each one and give its source, then set `invented` to false.{f' {len(bad)} of {len(R.gates)} gates failed too.' if bad else ''}"
    if bad: return f"Not ready. {len(bad)} of {len(R.gates)} gates failed."
    if not clinician: return "Not ready. The numbers passed every gate, but no clinician has checked the question, the options or the limits. Are these still today's options?"
    return "Every gate passed. Next: a silent test, where it runs in the background and nobody acts on it."


def report_page(d):
    f = lambda v: "" if v is None else f"{v:,.2f}".rstrip("0").rstrip("."); L = [f"# {d['question']}", "", f"**{d['verdict']}**", "", f"Learned from {d['learned_from']:,} rows. Tested on {d['people']:,} it had never seen. {d['made']}.", "", "| Measure | This tool | Compared with | |", "| :--- | ---: | ---: | :--- |"] + [f"| **{s['name']}**: {s['plain'][0].lower() + s['plain'][1:]} | {f(s['tool'])} | {f(s['rival'])} | {s['rival_name']} |" for s in d["scores"]] + ["", "| Gate | | Found |", "| :--- | :---: | :--- |"] + [f"| {g['asks']} | {'✅' if g['passed'] else '❌'} | {g['found']} |" for g in d["gates"]]
    return "\n".join(L + [""] + [f"> {n}" for n in d["notes"]]) + "\n"


def typical(tool, rows):
    """The middle value of each fact, and how far each one usually runs. Totals only: no real person is ever put on a page."""
    if tool.name not in ("estimate", "choose", "time", "test", "check") or len(rows) < 50: return None
    X = tool.X(rows); yes = [f.get("unit") == "yes/no" for f in tool.c["facts"]]; mid = np.nanmedian(X, 0); return {"case": {f: float(round(m) if y else round(m, 1)) for f, m, y in zip(tool.facts, mid, yes)}, "ends": {f: [float(v) for v in np.nanpercentile(X[:, j], [3, 97])] for j, f in enumerate(tool.facts)}}


def slim(a): return {k: v for k, v in a.to_dict().items() if k != "numbers"} | {"options": a.numbers.get("options"), "plan": a.numbers.get("plan"), "chance": a.numbers.get("chance"), "line": a.numbers.get("line")}


def screen(tool, report, rows=None, middle=None, own_page=None):
    """One page, nothing to install. It holds three made-up people, or one typical case if the table is real, and what the answer becomes as each fact is dragged."""
    S = []; yes = {f["name"] for f in tool.c["facts"] if f.get("unit") == "yes/no"}
    for k in range(3) if rows else range(1) if middle else []:
        case = tool.example(rows, k) if rows else middle["case"]; a = tool.decide(case); item = {"answer": slim(a), "facts": {f: case[f] for f in tool.facts if isinstance(case.get(f), (int, float))}, "sweep": {}}
        if "heat" in a.numbers: P = np.asarray(tool.open(case["file"]), float); q = max(1, max(P.shape) // 64); P = P[::q, ::q] if P.ndim > 1 else P[None, ::q]; item["picture"] = ((P - P.min()) / (np.ptp(P) + 1e-9) * 255).round().astype(int).tolist(); item["heat"] = a.numbers["heat"]
        if item["facts"] and tool.name in ("estimate", "choose", "time", "test", "check", "dose"):
            for f in item["facts"]: lo, hi = np.percentile([r[f] for r in rows if r.get(f) is not None], [3, 97]) if rows else middle["ends"][f]; item["sweep"][f] = [[v, slim(tool.decide({**case, f: v}))] for v in ([0., 1.] if f in yes else [round(float(v), 1) for v in np.linspace(lo, hi, 13)])]
        if "rows" in case: item["lines"] = {f: [r[f] for r in case["rows"]] for f in tool.facts[:4]}
        if "list" in case: item["people"] = [{"id": r["id"], "kind": r.get("kind"), "minutes": round(tool.minutes(r["kind"])), "waited": r.get("waited")} for r in case["list"]]; item["places"] = tool.c["places"]
        if "choices" in case: item["said"] = [[tool.words(np.array([c[f"d_{m}"] for m in tool.M])), tool.M[int(np.argmax([c[f"d_{m}"] for m in tool.M]))] if c["chose_a"] else tool.M[int(np.argmin([c[f"d_{m}"] for m in tool.M]))]] for c in case["choices"] if any(c[f"d_{m}"] > 0 for m in tool.M) and any(c[f"d_{m}"] < 0 for m in tool.M)]
        if "open" in case: item["open"] = [[r["id"], r["kind"], round(case["today"] - r["sent"]), r.get("owner")] for r in case["open"]]
        S.append(item)
    data = {"question": report["question"], "scaffold": tool.name, "asks": CLINICAL[tool.name], "bars": tool.bars, "report": report, "people": S, "facts": [{"name": f["name"], "unit": f.get("unit", "")} for f in tool.c["facts"]], "live": False, "ready": tool.ready_, "typical": bool(middle), "form": tool.name in ("estimate", "choose", "time", "check")}
    return (own_page if own_page and own_page.exists() else HERE / "screen.html").read_text(encoding="utf-8").replace("/*DATA*/null", json.dumps(data, ensure_ascii=False, separators=(",", ":"), default=float).replace("</", "<\\/")).replace("<!--TITLE-->", html.escape(report["question"]))


def ask(folder, case): tool = joblib.load(pathlib.Path(folder) / "model.joblib"); return honest(tool, tool.decide(case))


def honest(tool, a):
    """A tool that hasn't passed says so before it says anything else."""
    if not tool.ready_: a.headline = f"{'PRACTICE ONLY' if tool.said_.startswith('A practice') else 'NOT READY'}. {a.headline}"; a.next_steps = ["Don't use this for care. It isn't ready."] + a.next_steps
    return a


YES_NO = {"373066001": 1., "373067005": 0., "Y": 1., "N": 0.}   # how SNOMED CT and HL7 write yes and no. Any other code is left out, and asked for


def from_fhir(bundle, c):
    """Facts from a hospital record. Each fact in config.json names its code under `fhir`, such as a LOINC number. The newest value wins.

    A value in an unexpected unit is left out, so the tool asks for it. It never guesses a conversion.
    """
    out, when = {}, {}
    for e in bundle.get("entry", []):
        r = e.get("resource", {}); codes = {x.get("code") for x in r.get("code", {}).get("coding", [])}; q = r.get("valueQuantity") or {}; v = next((float(r[k]) for k in ("valueBoolean", "valueInteger") if k in r), q.get("value")); v = next((YES_NO[x["code"]] for x in r.get("valueCodeableConcept", {}).get("coding", []) if x.get("code") in YES_NO), v); t = r.get("effectiveDateTime") or r.get("issued") or ""
        for f in c["facts"]:
            if r.get("resourceType") == "Observation" and r.get("status") in ("final", "amended", "corrected") and f.get("fhir") in codes - {None} and isinstance(v, (int, float)) and (not f.get("unit") or "valueQuantity" not in r or q.get("unit", "") in (f["unit"], "") or q.get("code") == f["unit"]) and t >= when.get(f["name"], ""): out[f["name"]], when[f["name"]] = float(v), t
    return out


def card(a, c):
    """The answer as a CDS Hooks card: the standard way to show advice inside a hospital record."""
    return {"cards": [{"summary": a.headline[:139], "indicator": "warning" if a.answer in ("call", "escalate", "stop", "check_facts") else "info", "detail": "\n".join([f"- {s['plain']}" for s in a.why] + ([f"\nWhat would change this: {a.changes_it}"] if a.changes_it else []) + [f"- Still unknown: {u}" for u in a.unknown]), "source": {"label": ("Made-up example. " if c.get("invented") else "") + "Research only, not for patient care"}}]}


def serve(folder, port=8080):
    """A small local server. It listens on this computer only and has no login: put it behind your hospital's own gateway."""
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    to = pathlib.Path(folder); tool = joblib.load(to / "model.joblib"); c = tool.c; sid = re.sub(r"[^a-z0-9]+", "-", (c["decision"]["id"] or tool.name).lower()); page = (to / "results/screen.html").read_bytes().replace(b'"live":false', b'"live":true', 1)
    class H(BaseHTTPRequestHandler):
        def send(self, x, kind="application/json", code=200): b = x if isinstance(x, bytes) else json.dumps(x, default=float).encode(); self.send_response(code); self.send_header("Content-Type", kind + "; charset=utf-8"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
        def do_GET(self):
            if self.path == "/cds-services": return self.send({"services": [{"hook": "patient-view", "id": sid, "title": c["decision"]["question"], "description": tool.asks, "prefetch": {"facts": "Observation?patient={{context.patientId}}&code=" + ",".join(f["fhir"] for f in c["facts"] if f.get("fhir"))}}]})
            return self.send(page, "text/html") if self.path in ("/", "/index.html") else self.send({"error": "not found"}, code=404)
        def do_POST(self):
            try: q = json.loads(self.rfile.read(min(int(self.headers.get("Content-Length", 0)), 5_000_000)) or b"{}"); hook = self.path == f"/cds-services/{sid}"
            except ValueError: return self.send({"error": "That isn't JSON."}, code=400)
            if not hook and self.path not in ("/ask", "/view"): return self.send({"error": "not found"}, code=404)
            if not hook and self.headers.get("Origin") and self.headers["Origin"].split("//")[-1] != self.headers.get("Host"): return self.send({"error": "Only this tool's own page may ask."}, code=403)
            if self.path == "/view":               # agree or disagree, and why. Kept on this computer, with no facts about the person
                (to / "data/private").mkdir(parents=True, exist_ok=True); f = to / "data/private/views.csv"; new = not f.exists()
                with open(f, "a", encoding="utf-8", newline="") as h: w = csv.writer(h); new and w.writerow(["when", "view", "answer", "why"]); w.writerow([datetime.datetime.now().isoformat(timespec="minutes")] + [str(q.get(k, ""))[:300] for k in ("view", "answer", "why")])
                return self.send({"saved": True})
            try: a = honest(tool, tool.decide(from_fhir((q.get("prefetch") or {}).get("facts") or {}, c) if hook else q))
            except (KeyError, TypeError, ValueError) as e: return self.send({"error": f"Can't use these facts: {e}"}, code=400)
            self.send(card(a, c) if hook else a.to_dict())
        def log_message(self, *a): pass                # patient facts never go into a log
    return ThreadingHTTPServer(("127.0.0.1", port), H)

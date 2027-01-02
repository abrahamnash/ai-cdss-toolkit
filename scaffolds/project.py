"""From one decision to a folder that works. `python -m cdss new <id>` calls make(), then run().

    make(decision, folder)     writes config.json, made-up data, documents and tests
    refresh(folder)            makes the example table again after you edit config.json
    run(folder, table)         learns, tests, and writes results/ with the report and the screen
    ask(folder, case)          one answer
    serve(folder)              the same answer over the web, for a hospital record system (CDS Hooks) or a browser

A few decisions have finished settings in showcase.json: real units, safety rules, the clinical moment and three made-up people. `new` uses them.
"""
import csv, datetime, html, json, pathlib, re, sys
import joblib
import numpy as np
from threadpoolctl import threadpool_limits
from . import CLINICAL, NAMES, load
from .core import read_table, reads, split, write_table
from .time.scaffold import waiting

HERE = pathlib.Path(__file__).parent; ROOT = HERE.parent
MADE_UP = "MADE UP. Every number here is a placeholder, and so is every person in the example data."
SCALE = "made up, 0 to 10"                          # the unit of a fact nobody has given a real unit yet
NO_TEST = re.compile(r"^(no|none|neither|skip|stop|wait|watch|treat|start|refer|discharge|reassure)\b", re.I)


def finished(id=None):
    """Settings someone has worked through, by Atlas id. With no id, all of them."""
    S = json.loads((HERE / "showcase.json").read_text(encoding="utf-8")); F = {s["id"]: (k, {a: b for a, b in s.items() if a not in ("id", "question")}) for k, s in S.items() if s.get("id")}; return F if id is None else F.get(id)


def config(d, name):
    """config.json for one decision. Facts and options come from the Atlas, all of them. Everything else is a clearly marked placeholder."""
    cut = lambda s, by: list(dict.fromkeys(x.strip().rstrip(".").replace(",", "") if by == ";" else x.strip().rstrip(".") for x in str(s).split(by) if x.strip())); facts, options = cut(d.get("facts", ""), ";") or ["first fact", "second fact", "third fact"], cut(d.get("options", ""), "/") or ["Option A", "Option B"]; own = json.loads(json.dumps(load(name).extra)); facts += ["another fact"] * (len(facts) < 2)
    options = [o[0].upper() + o[1:] for o in options] if name != "check" else options; either = " / ".join(options)
    if name == "estimate": own.update(if_high=f"High enough to act. Choose between: {either}", if_low="Low. Keep to usual care, and watch")
    if name == "time" and len(options) > 1: w = waiting(options); acts = [o for o in options if o != w]; own.update(act=acts[0] if len(acts) == 1 else acts, wait=w)
    if name == "test": T = [o for o in options if not NO_TEST.match(o)]; own.update(tests={t: round(.01 + .03 * i, 2) for i, t in enumerate(T)}) if T else None
    return {"decision": {"id": d.get("id", ""), "question": d["question"], "field": d.get("specialty", ""), "problem": d.get("problem", "")}, "scaffold": name, "status": MADE_UP, "invented": True, "reviewed_by_clinician": None, "trained_on": None, "moment": {"where": "", "when": "", "who": "", "open": ""}, "only_for": "", "facts": [{"name": f, "unit": "", "scale": SCALE, "possible": [0, 10], "normal": None, "fhir": None, "source": None} for f in facts], "options": options, **own}


def toolkit(p):
    """True if this folder sits inside the toolkit's own git folder, where a finished tool doesn't belong."""
    p = pathlib.Path(p).resolve(); return (ROOT / ".git").exists() and (p == ROOT or ROOT in p.parents)


def place(name):
    """Where a tool goes when nobody says: in the current folder, or next to the toolkit if you are standing inside it."""
    return (ROOT.parent / "my-tools" if toolkit(".") else pathlib.Path(".")) / name


def find_tool(name):
    """The folder of a tool, by path or by name, from wherever you stand."""
    for p in (pathlib.Path(name), place(name)):
        if (p / "config.json").exists(): return p
    raise ValueError(f"There is no tool in {pathlib.Path(name).resolve()} or {place(name).resolve()}. Make one first: python -m cdss new {pathlib.Path(name).name}")


def find_table(tool, name):
    """A table, by its path, or by its name inside the tool's own folders. None if it isn't there."""
    return next((p for p in (pathlib.Path(name), *(pathlib.Path(tool) / d / name for d in ("", "data/private", "data"))) if p.is_file()), None)


def drift(folder, table):
    """Compare new people with those the tool learned from, in words."""
    tool = joblib.load(pathlib.Path(folder) / "model.joblib")
    if getattr(tool, "X_", None) is None: return "This kind of tool has no facts to compare. Check its results against what really happened."
    D = sorted(tool.has_it_drifted(read_table(table)).items(), key=lambda x: -x[1]); moved = [f for f, v in D if v > .2]
    return (f"These have changed since it learned: {', '.join(moved)}.\nLook again before you rely on it, and test it on the new people." if moved else "These people look like those it learned from.") + "\n\n" + "\n".join(f"  {'changed' if v > .2 else 'same   '}  {f}" for f, v in D)


def make(d, folder=None, name=None, settings=None):
    """settings: anything to put into config.json straight away, such as facts with their real units. Finished settings are used when there are any."""
    done = finished(d.get("id")) if settings is None and d.get("id") else None; done = done if done and name in (None, done[0]) else None; name = name or (done and done[0]) or d.get("scaffold") or "choose"; to = pathlib.Path(folder or place(d.get("id") or re.sub(r"[^a-z0-9]+", "-", d["question"].lower()).strip("-")[:40])).resolve()
    if to.exists() and any(to.iterdir()): raise FileExistsError(f"{to} already has something in it. Give a new folder with --folder, or delete that one first.")
    return write(to, {**config(d, name), **({"example": "Real units, made-up limits and made-up people.", **done[1]} if done else settings or {})})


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
    what = {"question": d["question"], "name": name, "Name": CLINICAL[name], "asks": NAMES[name], "id": d.get("id") or "not in the Atlas yet", "columns": ", ".join(f"`{k}`" for k in rows[0]), "about": about(T), "facts": "\n".join(f"- {f['name'][0].upper() + f['name'][1:]}" + (f" ({f['unit']})" if f.get("unit") else f" (scale: {f['scale']})" if f.get("scale") else "") for f in c["facts"]), "options": "\n".join(f"- {o}" for o in c["options"]), "moment": moment(c) or "Not written yet. Fill in `moment` in config.json: where, when, who, and what is open in the record.", "only_for": c.get("only_for") or "Not written yet. Fill in `only_for` in config.json."}
    for f in (HERE / "files").rglob("*"):
        if f.is_file() and "__pycache__" not in f.parts and (not again or f.parent.name == "data"): t = f.read_text(encoding="utf-8"); out = to / f.relative_to(HERE / "files"); out.write_text(re.sub(r"\{\{(\w+)\}\}", lambda m: what.get(m[1], m[0]), t), encoding="utf-8")
    return to


def moment(c):
    """The clinical moment in one line: 'Medical ward. Ward round, 8:10 am. The resident, with the pharmacist. The medication list is open.'"""
    m = c.get("moment") or {}; return " ".join(m[k].rstrip(".") + "." for k in ("where", "when", "who", "open") if m.get(k))


def about(T):
    """What the scaffold's own file says about its table."""
    return sys.modules[T.__module__].__doc__.split("\n\n", 1)[1].strip()


def run(folder, table=None):
    with threadpool_limits(1): return run_(folder, table)      # many small sums: one thread is far quicker than several


def run_(folder, table=None):
    """Learn from a table, test on people held back, and write everything down. Without a table it uses the made-up example."""
    to = pathlib.Path(folder); c = json.loads((to / "config.json").read_text(encoding="utf-8")); T = load(c["scaffold"]); tool = T(c); own = table is not None
    if hasattr(tool, "folder"): tool.folder = to
    rows = read_table(table or to / "data/example.csv"); lacking = [f for f in tool.facts if c["scaffold"] not in ("read", "allocate", "chase", "agree") and f not in rows[0]]
    if lacking: raise ValueError(f"The table has no column called {', '.join(lacking)}. Rename the column, or the fact in config.json. data/README.md lists the columns it needs.")
    learn, tune, held = split(rows, T.keep_together, parts=c.get("split", (.6, .2, .2))); tool.fit(learn, tune); R = tool.test(held); made_up = not own; d = R.to_dict()
    if not any(r.get("when") is not None for r in rows[:50]): d["notes"] = d["notes"] + ["The table has no `when` column, so people were held back at random. Add one to test on the newest."]
    d.update(question=c["decision"]["question"], rows=len(rows), learned_from=len(learn), made=str(datetime.date.today()), made_up=made_up, verdict=verdict(R, made_up, c.get("invented", True), c.get("reviewed_by_clinician"))); tool.said_ = d["verdict"]; tool.ready_ = own and not c.get("invented", True) and R.passed and bool(c.get("reviewed_by_clinician")); (to / "results/report.json").write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"); (to / "results/report.md").write_text(report_page(d), encoding="utf-8"); joblib.dump(tool, to / "model.joblib"); (to / "results/screen.html").write_text(screen(tool, d, held if made_up else None, typical(tool, rows) if own else None, to / "screen.html"), encoding="utf-8"); return d


def verdict(R, made_up, placeholders, clinician):
    bad = [g.asks for g in R.gates if not g.passed]
    if made_up: return "A practice run on made-up people. It shows the parts work. It says nothing about real patients."
    if placeholders: return f"Not ready. config.json still holds made-up numbers. Replace each one and give its source, then set `invented` to false.{f' {len(bad)} of {len(R.gates)} tests failed too.' if bad else ''}"
    if bad: return f"Not ready. {len(bad)} of {len(R.gates)} tests failed."
    if not clinician: return "Not ready. It passed every test, but no clinician has checked the question, the options or the limits. Are these still today's options?"
    return "It passed every test. Next: a silent run. It answers, and nobody sees it."


def report_page(d):
    f = lambda s, v: "" if v is None else f"{reads(v, s.get('show', ''))} {s.get('show', '')}".strip(); L = [f"# {d['question']}", "", f"**{d['verdict']}**", "", f"Learned from {d['learned_from']:,} rows. Tested on {d['people']:,} it had never seen. {d['made']}.", "", "| Measure | This tool | Compared with | |", "| :--- | ---: | ---: | :--- |"] + [f"| **{s['name']}**. {s.get('means') or s['plain'] + '.'} | {f(s, s['tool'])} | {f(s, s['rival'])} | {s['rival_name']} |" for s in d["scores"]] + ["", "| Test it must pass | | Found |", "| :--- | :---: | :--- |"] + [f"| {g['asks']} | {'✅' if g['passed'] else '❌'} | {g['found']} |" for g in d["gates"]]
    return "\n".join(L + [""] + [f"> {n}" for n in d["notes"]]) + "\n"


def typical(tool, rows):
    """The middle value of each fact, and how far each one usually runs. Totals only: no real person is ever put on a page."""
    if tool.name not in ("estimate", "choose", "time", "test", "check") or len(rows) < 50: return None
    X = tool.X(rows); yes = [f.get("unit") == "yes/no" for f in tool.c["facts"]]; mid = np.nanmedian(X, 0); return {"case": {f: float(round(m) if y else round(m, 1)) for f, m, y in zip(tool.facts, mid, yes)}, "ends": {f: [float(v) for v in np.nanpercentile(X[:, j], [3, 97])] for j, f in enumerate(tool.facts)}}


def slim(a): return {k: v for k, v in a.to_dict().items() if k not in ("numbers", "question")} | {k: a.numbers[k] for k in ("options", "plan", "chance", "line", "labels", "ruled_out", "rule") if a.numbers.get(k)}


NAMES_MADE_UP = ["Alex Moreno", "Sam Whitaker", "Jo Lindberg"]


def screen(tool, report, rows=None, middle=None, own_page=None):
    """One page, nothing to install. It holds three made-up people, or one typical case if the table is real, and what the answer becomes as each fact is dragged."""
    S = []; c = tool.c; F = {f["name"]: f for f in c["facts"]}; yes = {n for n, f in F.items() if f.get("unit") == "yes/no"}; R = c.get("record") or []
    for k in range(3) if rows else range(1) if middle else []:
        case = tool.shown(rows, k) if rows else middle["case"]; a = tool.decide(case); who = {a: b for a, b in (R[k] if k < len(R) else {"name": NAMES_MADE_UP[k]}).items() if a in ("name", "age", "place", "problems", "orders")} if rows and "list" not in case and "open" not in case else None; item = {"who": who, "answer": slim(a), "facts": {f: case.get(f) for f in tool.facts if f in case and (case[f] is None or isinstance(case[f], (int, float)))}, "sweep": {}}
        if who and not who.get("age") and F.get("age", {}).get("unit") == "years": who["age"] = case.get("age")
        if "heat" in a.numbers: P = np.asarray(tool.open(case["file"]), float); q = max(1, max(P.shape) // 64); P = P[::q, ::q] if P.ndim > 1 else P[None, ::q]; item["picture"] = ((P - P.min()) / (np.ptp(P) + 1e-9) * 255).round().astype(int).tolist(); item["heat"] = a.numbers["heat"]
        if item["facts"] and tool.name in ("estimate", "choose", "time", "test", "check", "dose"):
            for f, now in item["facts"].items():
                lo, hi = F[f].get("usual") or np.percentile([r[f] for r in rows if r.get(f) is not None], [3, 97]) if rows else middle["ends"][f]
                item["sweep"][f] = [[v, slim(tool.decide({**case, f: v}))] for v in ([0., 1.] if f in yes else sorted({tool.near(F[f], v) for v in [*np.linspace(lo, hi, 21), *([now] if now is not None else [])]}))]
            for f, (V, put, now) in tool.levers(case).items(): item["facts"] = {f: now, **item["facts"]}; item["sweep"][f] = [[v, slim(tool.decide(put(v)))] for v in V]
        if tool.name == "test": item["back"] = {t: ("Positive" if case[t] else "Negative") if t in tool.also_units() else case[t] for t in tool.T if case.get(t) is not None}
        if case.get("past"): item["past"] = [[p["setting"], p["reading"]] for p in case["past"]]
        if "rows" in case: item["lines"] = {f: [r[f] for r in case["rows"]] for f in tool.facts}
        if "list" in case: item["people"] = [{"id": r["id"], "kind": r.get("kind"), "minutes": round(tool.minutes(r["kind"])), "waited": r.get("waited"), "harm": r.get("harm_per_day"), "must": bool(tool.must(r))} for r in sorted(case["list"], key=lambda r: -tool.need(r))]; item["places"] = c["places"]
        if "choices" in case: item["said"] = [[tool.words(np.array([q[f"d_{m}"] for m in tool.M])), tool.M[int(np.argmax([q[f"d_{m}"] for m in tool.M]))] if q["chose_a"] else tool.M[int(np.argmin([q[f"d_{m}"] for m in tool.M]))]] for q in case["choices"] if any(q[f"d_{m}"] > 0 for m in tool.M) and any(q[f"d_{m}"] < 0 for m in tool.M)]
        if "open" in case: item["open"] = [[r["id"], r["kind"], round(case["today"] - r["sent"]), r.get("owner") + (", away today" if r.get("owner") in (case.get("away") or []) else "")] for r in case["open"]]
        S.append(item)
    facts = [{"name": f["name"], "unit": f.get("unit", ""), "scale": f.get("scale", ""), "normal": f.get("normal")} for f in c["facts"]] + [{"name": f"latest {c['reading']}", "unit": c.get("reading_unit", ""), "normal": c["target"], "range": "target"} for _ in [0] if tool.name == "dose"]
    data = {"question": report["question"], "id": c["decision"].get("id", ""), "scaffold": tool.name, "asks": CLINICAL[tool.name], "moment": {k: v for k, v in (c.get("moment") or {}).items() if v}, "only_for": c.get("only_for", ""), "note": c.get("picture_note", ""), "outcome": c.get("outcome", ""), "placeholder": bool(c.get("invented") and not c.get("example")), "bars": tool.bars, "report": report, "people": S, "facts": facts, "live": False, "ready": tool.ready_, "typical": bool(middle), "form": tool.name in ("estimate", "choose", "time", "check")}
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
    return {**out, **readings(bundle, c)} if c.get("scaffold") == "dose" else out


def readings(bundle, c):
    """For a dose tool: the step now, and past readings in order with the step each one was taken on. Their codes are `reading_fhir` and `setting_fhir` in config.json."""
    def seen(code, unit=""):
        L = [r for r in (e.get("resource", {}) for e in bundle.get("entry", [])) if code and r.get("resourceType") == "Observation" and r.get("status") in ("final", "amended", "corrected") and code in {x.get("code") for x in r.get("code", {}).get("coding", [])}]
        return sorted((r.get("effectiveDateTime") or r.get("issued") or "", float(v)) for r in L for q in [r.get("valueQuantity") or {}] for v in [r.get("valueInteger", q.get("value"))] if isinstance(v, (int, float)) and (not unit or "valueQuantity" not in r or q.get("unit", "") in (unit, "") or q.get("code") == unit))
    S = seen(c.get("setting_fhir")); R = seen(c.get("reading_fhir"), c.get("reading_unit", "")); on = lambda t: next((v for d, v in reversed(S) if d <= t), None)
    return {"setting": S[-1][1], "past": [{"setting": on(t), "reading": v} for t, v in R if on(t) is not None]} if S else {}


def card(a, c):
    """The answer as a CDS Hooks card: the standard way to show advice inside a hospital record."""
    return {"cards": [{"summary": a.headline[:139], "indicator": "critical" if a.answer == "urgent" else "warning" if a.numbers.get("rule") or a.answer in ("call", "escalate", "stop", "check_facts", "held") else "info", "detail": "\n".join([f"- {s['plain']}" for s in a.why] + ([f"\nWhat would change this: {a.changes_it}"] if a.changes_it else []) + [f"- Still unknown: {u}" for u in a.unknown]), "source": {"label": ("Made-up example. " if c.get("invented") else "") + "Research only, not for patient care"}}]}


def serve(folder, port=8080):
    """A small local server. It listens on this computer only and has no login: put it behind your hospital's own gateway."""
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    to = pathlib.Path(folder); tool = joblib.load(to / "model.joblib"); c = tool.c; sid = re.sub(r"[^a-z0-9]+", "-", (c["decision"]["id"] or tool.name).lower()); page = (to / "results/screen.html").read_bytes().replace(b'"live":false', b'"live":true', 1)
    class H(BaseHTTPRequestHandler):
        def send(self, x, kind="application/json", code=200): b = x if isinstance(x, bytes) else json.dumps(x, default=float).encode(); self.send_response(code); self.send_header("Content-Type", kind + "; charset=utf-8"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
        def do_GET(self):
            if self.path == "/cds-services": return self.send({"services": [{"hook": "patient-view", "id": sid, "title": c["decision"]["question"], "description": tool.asks, "prefetch": {"facts": "Observation?patient={{context.patientId}}&code=" + ",".join(x for x in [*(f.get("fhir") for f in c["facts"]), c.get("reading_fhir"), c.get("setting_fhir")] if x)}}]})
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

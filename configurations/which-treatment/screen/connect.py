"""Connects the kit to a hospital record. Two open standards do the work:

    FHIR        the shared format for health records. facts_from() reads it, risk_assessment() writes it
    CDS Hooks   the record system asks an outside tool for advice at a set moment, and gets "cards" back. discovery() and respond() speak it

Standard library only, and never tested on a real record system. serve() starts a small local server for the public CDS Hooks Sandbox.
Security (sign-in, encryption, audit) is NOT here: a hospital must add it before any real use.
"""
import json, math, re, uuid
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from ..layer3_words import cap

SERVICE = "which-treatment"

def discovery(kit):
    """What the record system sees when it asks "what can you do, and what do you need?"."""
    codes = ",".join([f["code"] for f in kit.spec["facts"]] + sorted({r["fact"] for v in kit.spec["rules"].values() for r in v}))
    return {"services": [{"id": SERVICE, "hook": "order-select", "title": kit.spec["title"], "description": f"Compares {len(kit.options)} options for one person. Advice only. It never places an order.", "prefetch": {"patient": "Patient/{{context.patientId}}", "facts": f"Observation?patient={{{{context.patientId}}}}&code={codes}&_sort=-date"}}]}

safe = lambda t: t if isinstance(t, str) and re.fullmatch(r"[A-Za-z0-9/%. ]{1,15}", t) else "an unknown unit"      # text from outside never reaches the card as it came

def _when(o):
    """When a reading was taken, as a real time. None if it doesn't say."""
    t = o.get("effectiveDateTime") or (o.get("effectivePeriod") or {}).get("end") or (o.get("effectivePeriod") or {}).get("start")
    try: d = datetime.fromisoformat(str(t).replace("Z", "+00:00")); return d if d.tzinfo else d.replace(tzinfo=timezone.utc)
    except (ValueError, TypeError): return None

def facts_from(kit, bundle, patient=None, now=None):
    """FHIR Observations -> (facts, answers, problems). When in doubt it leaves the fact blank and says why, so the kit asks a person.

    Another patient's row, a future date, an old or unfinished reading, another unit, or a value such as ">150" is never used. For a safety question, one "yes" anywhere in the record beats any later "no".
    """
    now = now or datetime.now(timezone.utc); rows = [(e or {}).get("resource") or {} for e in ((bundle or {}).get("entry") or [])]; by = {}; bad = []
    for o in rows:
        if o.get("resourceType") != "Observation" or o.get("status") in ("entered-in-error", "cancelled"): continue
        who = (o.get("subject") or {}).get("reference", "")
        if patient and who.rsplit("/", 1)[-1] != str(patient): bad.append("A reading without this patient's name on it was left out."); continue
        for c in (o.get("code") or {}).get("coding") or []: by.setdefault(c.get("code"), []).append(o)
    done = ("final", "amended", "corrected"); x = []
    for f in kit.spec["facts"]:
        n = f["name"]; all_ = by.get(f["code"], []); ready = sorted([(w, o) for o in all_ if o.get("status") in done and (w := _when(o)) and w <= now + timedelta(days=1)], key=lambda t: t[0]); v = math.nan; x.append(v)
        if len(ready) < len(all_): bad.append(f"A reading of the {n} was left out, because it is unfinished or its date is missing or in the future.")
        if not ready: continue
        w, o = ready[-1]; top = [q for t, q in ready if t == w]; q = o.get("valueQuantity") or {}
        if f["unit"] == "yes/no":
            got = {t["valueBoolean"] for _, t in ready if isinstance(t.get("valueBoolean"), bool)}; x[-1] = float(True in got) if got else v; continue
        if (now - w).days > f.get("max_age_days", 365): bad.append(f"The {n} is from {w:%d %B %Y}, which is too old to use."); continue
        if len({json.dumps(t.get("valueQuantity"), sort_keys=True) for t in top}) > 1: bad.append(f"There are two different readings of the {n} at the same time."); continue
        units = {u for u in (q.get("unit"), q.get("code")) if u} or {"no unit"}
        if units != {f["unit"]}: bad.append(f"The {n} arrived in {safe(sorted(units - {f['unit']})[0])}, not {f['unit']}."); continue
        if q.get("comparator") or isinstance(q.get("value"), bool) or not isinstance(q.get("value"), (int, float)): bad.append(f"The {n} isn't an exact number."); continue
        x[-1] = float(q["value"])
    answers = {}
    for k in {r["fact"] for v in kit.spec["rules"].values() for r in v}:
        got = {o["valueBoolean"] for o in by.get(k, []) if isinstance(o.get("valueBoolean"), bool)}; stop = next(r.get("stops_when", True) for v in kit.spec["rules"].values() for r in v if r["fact"] == k)
        if stop in got: answers[k] = stop                                                                      # any answer that would stop the plan wins, even an unfinished or undated one
        elif got and all(o.get("status") in done for o in by[k]): answers[k] = not stop
    return x, answers, list(dict.fromkeys(bad))

def to_card(kit, a, link=None, problems=()):
    """One Answer as one CDS Hooks card. The summary has a 140-character limit. The options are named, because some record systems only show a card that names what is being ordered."""
    md = list(problems) + [s["plain"] for s in a.why] + ([f"**Still unknown:** {' '.join(a.unknown)}"] if a.unknown else []) + ([f"**What would change this:** {a.changes_it}"] if a.changes_it else []) + [f"**Next:** {' '.join(a.next_steps)}"] + ([f"**How it was checked:** {a.numbers['checked']}"] if a.numbers.get("checked") and a.answer != "need_facts" else []) + [f"**Be careful:** {' '.join(a.numbers['cautions'])}" for _ in [0] if a.numbers.get("cautions")]
    head = a.headline if len(a.headline) <= 140 else a.headline[:139].rsplit(" ", 1)[0] + "…"; c = {"uuid": str(uuid.uuid4()), "summary": head, "indicator": "warning" if a.answer in ("check_facts", "none_safe", "outside_experience") else "info", "detail": "\n\n".join(md), "source": {"label": f"{kit.spec['source']['label']}, version {kit.spec['version']}"}, "overrideReasons": [{"code": k, "display": t} for k, t in (("wishes", "The person prefers something else"), ("facts", "The facts are wrong or out of date"), ("unlike", "This person isn't like those in the trial"), ("other", "Another reason"))]}
    if link: c["links"] = [{"label": "See the full card", "url": link, "type": "smart"}]
    return c

def respond(kit, request, link=None):
    """A CDS Hooks request in, cards out. If anything is missing it says so. It never guesses."""
    pid = (request.get("context") or {}).get("patientId"); x, ans, bad = facts_from(kit, (request.get("prefetch") or {}).get("facts"), pid)
    if not pid: x, ans, bad = [None] * len(kit.names), {}, ["The record system didn't say which patient this is, so nothing was read."]
    x = [None if v != v else v for v in map(lambda v: math.nan if v is None else v, x)]; return {"cards": [to_card(kit, kit(x, ans), link, bad)]}

def risk_assessment(kit, a, patient="example"):
    """The result as a FHIR RiskAssessment, so it can be kept in the record with its version."""
    return {"resourceType": "RiskAssessment", "status": "preliminary", "subject": {"reference": f"Patient/{patient}"}, "method": {"text": f"{kit.spec['title']} version {kit.spec['version']}"}, "note": [{"text": a.headline}] + [{"text": c} for c in a.numbers.get("cautions", [])],
            "prediction": [{"outcome": {"text": f"{cap(h)} with {o}"}, "probabilityRange": {"low": {"value": round(100 * v[1], 1), "unit": "%"}, "high": {"value": round(100 * v[2], 1), "unit": "%"}}, "whenRange": {"high": {"value": kit.when, "unit": kit.spec["per"]}}} for o, d in a.numbers.get("chances", {}).items() if o not in a.numbers.get("barred", {}) for h, v in d.items()]}

def serve(kit, port=8080):
    class H(BaseHTTPRequestHandler):
        def _send(self, d, code=200):
            b = json.dumps(d).encode(); self.send_response(code); [self.send_header(k, v) for k, v in (("Content-Type", "application/json"), ("Content-Length", str(len(b))), ("Access-Control-Allow-Origin", "*"), ("Access-Control-Allow-Headers", "*"))]; self.end_headers(); self.wfile.write(b)
        def do_OPTIONS(self): self._send({})
        def do_GET(self): self._send(discovery(kit)) if self.path == "/cds-services" else self._send({"error": "not here"}, 404)
        def do_POST(self):
            if self.path == f"/cds-services/{SERVICE}/feedback": return self._send({})          # thrown away here. A hospital would keep it
            if self.path != f"/cds-services/{SERVICE}": return self._send({"error": "not here"}, 404)
            try: self._send(respond(kit, json.loads(self.rfile.read(max(0, min(int(self.headers.get("Content-Length", 0)), 2_000_000))))))
            except (ValueError, TypeError, KeyError, AttributeError) as e: self._send({"error": f"could not read the request: {type(e).__name__}"}, 400)
        def log_message(self, *a): pass
    print(f"Ready on http://localhost:{port}/cds-services. Stop with Ctrl+C."); HTTPServer(("127.0.0.1", port), H).serve_forever()

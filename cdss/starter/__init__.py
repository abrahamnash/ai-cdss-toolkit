"""Turn any decision into a working three-layer starting point.

    python -m cdss find "sepsis fluids"        search the 12,810 decisions in the Clinical Decision Atlas
    python -m cdss kit infect-027              make a folder with running code for that decision
    python -m cdss kit --question "..." --kind which-treatment --facts "a; b; c" --options "x / y"

Every number in a new kit is invented, and marked as invented. It shows how the parts fit. It says nothing about medicine until you replace them.
"""
import csv, gzip, hashlib, io, json, pathlib, re, shutil
import numpy as np

HERE = pathlib.Path(__file__).parent
KINDS = {"what-is-wrong": "What is wrong?", "which-treatment": "Which treatment?", "how-much-when": "How much, when, how long?", "another-test": "Is another test worth it?", "where-how-fast": "Where, and how fast?"}


def atlas():
    """Every decision, as a list of dicts. A copy made on 31 December 2026: no clinician has reviewed it."""
    return list(csv.DictReader(io.StringIO(gzip.decompress((HERE / "atlas.csv.gz").read_bytes()).decode())))

def finished():
    """Ids of the decisions with finished settings: real units, safety rules and made-up patients. They make the best first tool."""
    f = HERE.parents[1] / "scaffolds/showcase.json"; return {s["id"] for s in json.loads(f.read_text(encoding="utf-8")).values() if s.get("id")} if f.exists() else set()

def find(words, most=12):
    """Decisions that match the words best. A match in the question counts most, then in the problem. Long words also match their family: cardioversion finds cardiovert."""
    w = [(x, x[:max(6, len(x) - 4)]) for x in (x[:-1] if len(x) > 4 and x.endswith("s") else x for x in re.findall(r"[a-z0-9]+", words.lower()) if x not in ("the", "a", "an", "of", "in", "for", "and", "or", "to", "on"))]; S = []; done = finished()
    for r in atlas():
        q, p, o = r["question"].lower(), f"{r['problem']} {r['id']}".lower(), f"{r['specialty']} {r['facts']} {r['options']}".lower(); v = [5 if x in q else 4.5 if stem in q else 3 if x in p else 2 if stem in p else 1 if x in o else .9 if stem in o else 0 for x, stem in w]
        if v and any(v): S.append((sum(x > 0 for x in v), sum(v), r["id"] in done, r))
    return [r for *_, r in sorted(S, key=lambda s: (-s[0], -(s[1] + 4 * s[2]), not s[2]))[:most]]

split = lambda s, by, most: [x.strip().rstrip(".") for x in s.split(by) if x.strip()][:most]

def plan(d, kind=None):
    """The kit.json for one decision: what it asks, what it needs to know, what the choices are. All numbers are made up."""
    k = kind or next((a for a, b in KINDS.items() if b == d["kind"]), "which-treatment"); r = np.random.default_rng(int(hashlib.md5(d["question"].encode()).hexdigest()[:8], 16))
    facts, options = split(d["facts"], ";", 6), split(d["options"], "/", 4)
    if len(facts) < 2 or len(options) < 2: raise ValueError("A decision needs at least two facts and two options.")
    K = {"decision": {"id": d.get("id", ""), "question": d["question"], "kind": k, "specialty": d.get("specialty", ""), "problem": d.get("problem", "")},
         "status": "INVENTED. Every number below is a placeholder. Replace it, then say where it came from.", "reviewed_by_clinician": None,
         "facts": [{"name": f, "unit": "points", "scale": "made up, 0 to 10", "possible": [0, 10], "other_units": [], "typical": 5, "spread": 2, "pushes": round(float(r.choice([-1, 1]) * r.uniform(.4, 1.1)), 2), "source": None} for f in facts],
         "safety": [{"ask": f"Is there a reason {options[-1 if k == 'where-how-fast' else 0][:1].lower() + options[-1 if k == 'where-how-fast' else 0][1:]} would be unsafe for this person?", "fact": "unsafe", "stops_when": True, "applies_to": options[0], "source": None}]}
    if k == "what-is-wrong": K["options"] = [{"name": o, "how_common": round(1 / len(options), 2), "pattern": [round(float(v), 2) for v in r.normal(0, 1.1, len(facts))]} for o in options]; K["tests"] = {"a first test": {o: round(float(v), 2) for o, v in zip(options, np.linspace(.9, .1, len(options)))}, "a second test": {o: round(float(v), 2) for o, v in zip(options, r.permutation(np.linspace(.75, .25, len(options))))}}
    if k == "which-treatment": K["outcome"], K["within"], K["time_unit"] = "a bad outcome", 30, "days"; K["options"] = [{"name": o, "share_of_bad_outcome_left": [round(m, 2), round(m * .8, 2), round(min(1, m * 1.2), 2)], "chance_of_harm": [round(h, 3), round(h * .6, 3), round(h * 1.6, 3)]} for o, m, h in zip(options, [1.] + [float(v) for v in r.uniform(.5, .85, 3)], [.01] + [float(v) for v in r.uniform(.02, .1, 3)])]; K["person_minds"] = {"a bad outcome": 90, "harm from treatment": 50}
    if k == "how-much-when": K["options"] = [{"name": o} for o in options]; K["measure"] = {"name": facts[0], "unit": "points", "limit": 7, "bad": "above", "test_noise_percent": 4, "natural_swing_percent": 6}; K["check_every"], K["time_unit"] = 1, "day"
    if k == "another-test": K["options"] = [{"name": o} for o in options]; K["condition"] = d.get("problem") or "the condition"; K["test"] = {"name": "test", "finds_it_if_there": .88, "clear_if_not_there": .85, "good_of_treating": 5, "harm_of_treating_for_nothing": 1, "harm_of_the_test": .05}
    if k == "where-how-fast": K["outcome"], K["within"], K["time_unit"] = "getting worse", 24, "hours"; K["options"] = [{"name": o, "safe_up_to": float(v)} for o, v in zip(options, [.1, .35, 1.] if len(options) == 3 else [.15, 1.] if len(options) == 2 else [.08, .2, .45, 1.])]
    return K

def make(d, folder=None, kind=None):
    """Write the kit. Returns its folder. Refuses to overwrite anything."""
    K = plan(d, kind); k = K["decision"]["kind"]; to = pathlib.Path(folder or (d.get("id") or re.sub(r"[^a-z0-9]+", "-", d["question"].lower()).strip("-")[:40])).resolve()
    if to.exists() and any(to.iterdir()): raise FileExistsError(f"{to} already has something in it.")
    shutil.copytree(HERE / "kit", to, dirs_exist_ok=True, ignore=shutil.ignore_patterns("base_*", "__pycache__")); shutil.copy(HERE / "kit" / f"base_{k.replace('-', '_')}.py", to / "layer1_base.py")
    (to / "kit.json").write_text(json.dumps(K, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for f in ("README.md",): t = (to / f).read_text(encoding="utf-8"); (to / f).write_text(t.replace("{question}", d["question"]).replace("{kind}", KINDS[k]).replace("{id}", d.get("id") or "not in the Atlas yet").replace("{facts}", "\n".join(f"- {f['name']}" for f in K["facts"])).replace("{options}", "\n".join(f"- {o['name']}" for o in K["options"])), encoding="utf-8")
    return to

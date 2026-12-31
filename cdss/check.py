"""The checker: does the note match the explanation? It errs towards rejecting, because the fallback is always safe."""
import re

UP = r"\b(rais\w*|increas\w*|higher|push\w* up|adds? to)\b"
DOWN = r"\b(lower\w*|reduc\w*|decreas\w*|push\w* down|protect\w*)\b"
ADVICE = r"\b(should|must|recommend\w*|start|stop|prescribe|order|treat|admit|discharge|diagnos\w*|because of|caused by)\b"
UNSURE = r"\b(not sure|unsure|uncertain|cannot tell|can't tell)\b"

def _numbers(t):
    return [float(n) for n in re.findall(r"(?<![\w.])-?\d+(?:\.\d+)?", t.replace(",", ""))]

def check_note(note, e):
    """Return a list of problems. An empty list means the note may be shown."""
    bad, low = [], note.lower()
    allowed = {e["risk_percent"], float(round(e["risk_percent"])), float(e["error_rate_percent"])} | {f["value"] for f in e["factors"]}
    names = " ".join([e["outcome"]] + [f["name"] + " " + f["unit"] for f in e["factors"]])
    allowed |= set(_numbers(names))
    bad += [f"number not in the explanation: {n:g}" for n in _numbers(note) if n not in allowed]
    if not {e["risk_percent"], float(round(e["risk_percent"]))} & set(_numbers(note)):
        bad.append("the risk is missing")
    # Direction is read clause by clause, from the words nearest each factor.
    for f in e["factors"]:
        if f["name"].lower() not in low:
            bad.append(f"factor missing: {f['name']}")
    for clause in re.split(r"\.(?:\s|$)|;|\bbut\b|\bwhile\b|\bwhereas\b|\balthough\b", low):
        inside = [f for f in e["factors"] if f["name"].lower() in clause]
        if not inside:
            continue
        rest = clause
        for f in inside:
            rest = rest.replace(f["name"].lower(), " ")
        up, down = bool(re.search(UP, rest)), bool(re.search(DOWN, rest))
        if up == down:
            bad.append("direction unclear for: " + ", ".join(f["name"] for f in inside)); continue
        bad += [f"wrong direction: {f['name']}" for f in inside if (f["direction"] == "raises") != up]
    if re.search(r"\b(not|no|never|n't)\s+(?:\w+\s+)?(rais|increas|lower|reduc|decreas)", low) or re.search(r"n't\s+(rais|increas|lower|reduc)", low):
        bad.append("a negated direction can't be checked")
    if e["answer"] == "not sure" and not re.search(UNSURE, low):
        bad.append("doesn't say the model is not sure")
    if e["answer"] != "not sure" and re.search(UNSURE, low):
        bad.append("says not sure when the model gave an answer")
    if e["unusual"] and not re.search(r"\b(differs?|different|unlike|unusual|outside)\b", low):
        bad.append("doesn't warn that this patient is unusual")
    if re.search(ADVICE, low):
        bad.append("contains advice or a cause: " + re.search(ADVICE, low).group(0))
    return bad

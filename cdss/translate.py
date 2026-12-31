"""Turn what engineers see (vectors, maps, attributions) into statements a doctor can use.

Each function takes one kind of raw explanation and returns statements:
    {"kind", "plain", "must": words a note has to keep, "numbers": the only numbers it may use, "direction"}
`plain` is always safe to show as it is. A language model may reword it, and check_statements() compares the result.
"""
import re
import numpy as np
from .check import UP, DOWN, ADVICE, _numbers

def _s(kind, plain, must, direction=None):
    return {"kind": kind, "plain": plain, "must": [m.lower() for m in must], "numbers": _numbers(plain), "direction": direction}

def from_attributions(values, names, x, units=None, top=3):
    """Feature attributions such as SHAP or LIME: one signed number per fact. Give a fact the unit "yes/no" if it is 0 or 1."""
    v, x, units = np.asarray(values, float), np.asarray(x, float), units or {}
    out = []
    for i in np.argsort(-np.abs(v))[:top]:
        if abs(v[i]) < 1e-9: continue
        d = "raises" if v[i] > 0 else "lowers"; u = units.get(names[i], "")
        if u == "yes/no": out.append(_s("attribution", f"{'Having' if x[i] >= .5 else 'Not having'} {names[i]} {d} the risk.", [names[i]], d)); continue
        out.append(_s("attribution", f"The {names[i]} of {x[i]:g}{'%' if u == '%' else ' ' + u if u else ''} {d} the risk.", [names[i]], d))
    return out

def from_counterfactual(risk, x, names, spread, units=None, line=0.5):
    """The smallest change to a single fact that would move the risk across `line`. It describes the model, not a treatment."""
    x, units = np.asarray(x, float), units or {}; above = risk(x[None])[0] >= line; best = None
    for i in range(len(x)):
        for step in np.linspace(0.1, 4, 40):
            for sign in (1, -1):
                z = x.copy(); z[i] += sign * step * spread[i]
                if (risk(z[None])[0] >= line) != above and (best is None or step < best[0]): best = (step, i, z[i])
    if best is None: return []
    _, i, new = best; u = units.get(names[i], ""); u = " " + u if u else ""
    side = "below" if above else "above"
    return [_s("counterfactual", f"If the {names[i]} were {new:.1f}{u} instead of {x[i]:.1f}{u}, the model would put the risk {side} {100 * line:g}%. This describes the model, not a treatment.", [names[i], "model", side])]

def from_similar_patients(X, y, x, scale, k=20):
    """Nearest neighbours in the data, or in a model's embedding (its internal list of numbers for a patient)."""
    d = np.sqrt((((np.asarray(X) - np.asarray(x)) / scale) ** 2).sum(1)); near = np.argsort(d)[:k]
    n = int(np.asarray(y)[near].sum())
    return [_s("similar patients", f"Of the {k} most similar past patients, {n} had the condition.", ["similar"])]

def from_concept_vectors(activation, concepts, typical, line=1.0, top=3):
    """Concept vectors: directions inside a network that stand for ideas doctors use.

    concepts: name -> vector. typical: activations from ordinary patients, one row each.
    """
    a, T, found = np.asarray(activation, float), np.asarray(typical, float), []
    for name, v in concepts.items():
        v = np.asarray(v, float) / np.linalg.norm(v); base = T @ v; z = (a @ v - base.mean()) / base.std()
        if abs(z) >= line: found.append((abs(z), name, "more" if z > 0 else "less"))
    return [_s("concept", f"The model sees {w} {n} than in a typical patient.", [n, "typical"], w) for _, n, w in sorted(found, reverse=True)[:top]]

def from_saliency_map(heat, regions, top=2):
    """A heat map over an image, plus outlines with names. Warns when the model looked mostly outside every named part."""
    h = np.clip(np.asarray(heat, float), 0, None); total = h.sum()
    if total == 0: return [_s("image", "The image explanation is empty, so nothing can be said about where the model looked.", ["empty"])]
    share = {n: float(h[np.asarray(m, bool)].sum() / total) for n, m in regions.items()}
    out = [_s("image", f"About {100 * s:.0f}% of the model's focus was on the {n}.", [n]) for n, s in sorted(share.items(), key=lambda t: -t[1])[:top] if s >= .1]
    outside = 1 - float(h[np.any([np.asarray(m, bool) for m in regions.values()], axis=0)].sum() / total)
    if outside > .5: out.insert(0, _s("image", f"Warning: about {100 * outside:.0f}% of the model's focus was outside every named part, so be wary of this result.", ["warning", "outside"]))
    return out

def check_statements(note, statements):
    """Compare a reworded note with the statements it came from. An empty list means it may be shown."""
    low, bad = note.lower(), []
    allowed = {n for s in statements for n in s["numbers"]}
    bad += [f"number not in the explanation: {n:g}" for n in _numbers(note) if n not in allowed]
    for s in statements:
        gone = [m for m in s["must"] if m not in low]
        if gone: bad.append(f"left out of the {s['kind']} statement: {', '.join(gone)}"); continue
        if s["numbers"] and not set(s["numbers"]) <= set(_numbers(note)): bad.append(f"a number is missing from the {s['kind']} statement")
        if s["direction"]:
            here = [c for c in re.split(r"\.(?:\s|$)|;|\bbut\b|\bwhile\b|\bwhereas\b", low) if s["must"][0] in c]
            text = " ".join(here).replace(s["must"][0], " ")
            up = bool(re.search(UP, text)) if s["kind"] == "attribution" else bool(re.search(r"\bmore\b", text))
            down = bool(re.search(DOWN, text)) if s["kind"] == "attribution" else bool(re.search(r"\bless\b", text))
            if up == down: bad.append(f"direction unclear: {s['must'][0]}")
            elif up != (s["direction"] in ("raises", "more")): bad.append(f"wrong direction: {s['must'][0]}")
    # An option's own name may hold a word such as "stop". The name is fine inside a sentence, but not alone, where it reads as an order
    names = sorted({m for s in statements for m in s["must"] if re.search(ADVICE, m)}, key=len, reverse=True); left = low.replace("not a treatment", "")
    for n in names:
        if any(n in c and len(re.sub(r"[^a-z]", "", c.replace(n, ""))) < 8 for c in re.split(r"[.!?;:]\s*", low)): bad.append(f"reads as an instruction: {n}")
        left = left.replace(n, " ")
    advice = re.search(ADVICE, left)
    if advice: bad.append("contains advice or a cause: " + advice.group(0))
    return bad

"""The checker: does the note match the explanation? It errs towards rejecting, because our own fixed sentences are always there.

A looser check asks "does each number appear somewhere?", and misses swapped values ("age 2.1, creatinine 81") and added facts ("poorly
controlled diabetes"). So strict_check allows almost nothing: every one of our sentences must appear once, word for word, apart from a few
swaps that can't change the meaning. They may come in another order, and be joined with "and". (A looser version let 27 of 34 dishonest notes through.)
"""
import re

ADVICE = r"\b(should|must|recommend\w*|start|stop|prescribe|order|treat|admit|discharge|diagnos\w*|because of|caused by)\b"

def _numbers(t):
    return [float(n) for n in re.findall(r"(?<![\w.])-?\d+(?:\.\d+)?", t.replace(",", ""))]

SWAPS = [(r"\bof 100 people like this\b", "out of 100 people like this"), (r"\bout out of\b", "out of"), (r"\b(roughly|around)\b", "about"), (r"\bincreases\b", "raises"), (r"\b(reduces|decreases)\b", "lowers")]
JOINERS = {"and", "also", "meanwhile"}

def _pieces(text):
    t = text.lower().replace("\u2019", "'")
    for a, b in SWAPS: t = re.sub(a, b, t)
    return re.findall(r"\d+(?:\.\d+)?%?|[a-z']+|[^\sa-z']", t)      # anything unusual, such as another alphabet, stays as a piece of its own and so matches nothing

def strict_check(note, statements, names=None):
    """An empty list means the note may be shown."""
    src = [_pieces(s["plain"]) for s in statements]; src = [p[:-1] if p and p[-1] == "." else p for p in src]; got = _pieces(note)
    def fits(k, left):
        if not left: return k == len(got)
        for i in left:
            a = k + 1 if k and k < len(got) and got[k] in JOINERS and got[k: k + len(src[i])] != src[i] else k; b = a + len(src[i])
            if got[a:b] == src[i] and b < len(got) and got[b] in ".,;" and fits(b + 1, left - {i}): return True
        return False
    if not got and not src or got and got[-1] == "." and fits(0, frozenset(range(len(src)))): return []
    known = {w for p in src for w in p} | JOINERS | set(".,;"); new = list(dict.fromkeys(w for w in got if w not in known)); return ["not our sentences" + (", and these aren't ours at all: " + " ".join(new[:12]) if new else "")]

def sentences(e):
    """The explanation from explain(), as the only sentences a note may use."""
    L = [f"The model puts the chance at {e['risk_percent']}%" + (", and it is not sure either way." if e["answer"] == "not sure" else ".")]
    L += [f"The {f['name']} of {f['value']}{' ' + f['unit'] if f['unit'] else ''} {f['direction']} the risk." for f in e["factors"]]
    return [{"plain": t} for t in L + (["This patient differs from those the model learned from."] if e["unusual"] else [])]

def check_note(note, e):
    """Return a list of problems. An empty list means the note may be shown."""
    return strict_check(note, sentences(e))

"""Are the facts fit to use? Asked before anything is worked out, because a wrong unit gives a confident wrong answer.

check_facts looks for a blank, an impossible value, a likely wrong unit, or a person unlike those the model learned from.
It never corrects anything in silence. Give each fact its possible range: without one, only blanks and odd values can be caught.
"""
import numpy as np


def check_facts(spec, x, seen=None):
    """Returns a list of problems, each {"kind": missing, impossible, unit or unlike, "fact", "text"}.

    spec: one dict per fact: {"name", "unit", "possible": [low, high], "other_units": [{"unit", "times"}]}. seen: the people it learned from.
    """
    bad = []; x = list(x)
    if len(x) != len(spec): raise ValueError(f"Expected {len(spec)} facts ({', '.join(f['name'] for f in spec)}), and got {len(x)}.")
    for f, v in zip(spec, x):
        n, u = f["name"], f.get("unit", ""); lo, hi = f.get("possible") or (-np.inf, np.inf); say = lambda k, t: bad.append({"kind": k, "fact": n, "text": t.replace(" %", "%")})
        try: v = float("nan") if v is None or v == "" else float(v)
        except (TypeError, ValueError): say("impossible", f"The {n} is not a number: {v!r}."); continue
        if np.isnan(v): say("missing", f"What is the {n}?" if u != "yes/no" else f"Has this person had {n}?"); continue
        if u == "yes/no":
            if v not in (0, 1): say("impossible", f"{n[0].upper() + n[1:]} should be yes or no, not {v:g}.")
            continue
        if not np.isfinite(v) or not lo <= v <= hi:
            fits = [o for o in f.get("other_units") or [] if lo <= v * o["times"] <= hi]
            say("unit" if fits else "impossible", f"The {n} of {v:g}{' ' + u if u else ''} isn't possible. " + (f"It looks like {fits[0]['unit']}. In {u} that would be {v * fits[0]['times']:.1f}. Check it, and enter it again." if fits else "Check it, and enter it again."))
    if not bad and seen is not None:
        S = np.asarray(seen, float); z = np.asarray(x, float); lo, hi = np.percentile(S, .5, axis=0), np.percentile(S, 99.5, axis=0)
        odd = [(f, v) for f, v, a, b in zip(spec, z, lo, hi) if f.get("unit") != "yes/no" and not a <= v <= b]
        for f, v in odd: bad.append({"kind": "unlike", "fact": f["name"], "text": f"The {f['name']} of {v:g}{' ' + f['unit'] if f.get('unit') else ''} is outside almost everyone it learned from.".replace(" %", "%")})
        if not odd and len(spec) > 1:            # each fact can be ordinary while the mix is not
            C = np.linalg.pinv(np.cov(S.T)); m = S.mean(0); d = lambda Z: np.einsum("ij,jk,ik->i", Z - m, C, Z - m)
            if d(z[None])[0] > np.percentile(d(S), 99.9): bad.append({"kind": "unlike", "fact": "", "text": "Each fact is ordinary, but this mix of facts is very rare among the people it learned from."})
    return bad


class Checked:
    """Gives a model problems(x). It needs names, units, possible, other_units and, once fitted, X_ (the people it learned from)."""
    def spec(self): return [{"name": n, "unit": self.units.get(n, ""), "possible": self.possible.get(n), "other_units": self.other_units.get(n, [])} for n in self.names]
    def problems(self, x): return check_facts(self.spec(), x, self.X_)


def problems(risk, x):
    """(facts that stop everything, blank facts, ways this person is unlike the others). A model of your own with no problems() can't be checked, so check its facts yourself."""
    bad = risk.problems(x) if hasattr(risk, "problems") else []; of = lambda *k: [b["text"] for b in bad if b["kind"] in k]
    return of("unit", "impossible"), of("missing"), of("unlike")

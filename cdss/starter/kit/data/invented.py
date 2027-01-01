"""Invented people, drawn from kit.json. No real person is in here. Replace people() with a loader for your own data."""
import json, pathlib
import numpy as np

KIT = json.loads((pathlib.Path(__file__).parents[1] / "kit.json").read_text(encoding="utf-8"))
F = KIT["facts"]; TYPICAL, SPREAD, PUSH = (np.array([f[k] for f in F], float) for k in ("typical", "spread", "pushes"))

LOW, HIGH = (np.array([f["possible"][i] for f in F], float) for i in (0, 1)); inside = lambda X: np.clip(X, LOW, HIGH)        # nobody outside what is possible
RANGES = {f["name"]: f["possible"] for f in F}; OTHER_UNITS = {f["name"]: f["other_units"] for f in F}

def people(n, seed):
    """Facts, and what happened to each person, in the form this kind of decision needs."""
    r = np.random.default_rng(seed); kind = KIT["decision"]["kind"]
    if kind == "what-is-wrong":
        O = KIT["options"]; p = np.array([o["how_common"] for o in O], float); y = r.choice(len(O), n, p=p / p.sum()); X = r.normal(TYPICAL + SPREAD * np.array([o["pattern"] for o in O])[y], SPREAD); return inside(X), np.array([o["name"] for o in O])[y]
    X = inside(r.normal(TYPICAL, SPREAD, (n, len(F)))); z = ((X - TYPICAL) / SPREAD) @ PUSH
    if kind == "another-test": return X, (r.random(n) < 1 / (1 + np.exp(-(z - 1)))).astype(int)
    end = KIT.get("within", 24); t = r.exponential(end / (.22 * np.exp(z))); left = r.uniform(.3 * end, 1.6 * end, n); T = np.minimum(np.minimum(t, left), end)   # some people leave early
    return X, T, (t <= left) & (t <= end)

def readings(seed=1, n=6):
    """One invented person's readings over time, for a decision about how much and when."""
    r = np.random.default_rng(seed); m = KIT["measure"]; way = 1 if m["bad"] == "above" else -1; return list(range(n)), [round(float(v), 1) for v in m["limit"] - way * (2.6 - .42 * np.arange(n)) + r.normal(0, .15, n)]

"""Read. What does this scan, trace or note show?

Table: one row per picture or trace. `file` (a .npy, .png or .jpg), `label` (1 the finding is there, 0 it isn't). Optional: id, when, group,
and `box` (top, left, bottom, right of the finding, split by spaces) so it can be checked that the tool looks in the right place.
The small built-in eye measures texture and edges in a grid. It shows every step on a laptop. For real images, set `eye` to a function that
turns a picture into numbers, such as a MONAI, DINOv2 or UNI model. Everything after that stays the same.
"""
import numpy as np, pathlib
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from ..core import Report, Scaffold, auc, bootstrap, calibration, pc, say


def small_eye(a, grid=8):
    """Brightness, contrast, edges and the brightest spot in each square of a grid. Works on a picture or on a trace."""
    from scipy.ndimage import gaussian_filter
    a = np.asarray(a, float); a = (a - a.mean()) / (a.std() + 1e-9); b, e = gaussian_filter(a, 2), np.sqrt(sum(d ** 2 for d in np.gradient(a))) if a.ndim > 1 else abs(np.gradient(a))
    spot = (gaussian_filter(a, 3) - gaussian_filter(a, 8)) if a.ndim > 1 else gaussian_filter(a, 3) - gaussian_filter(a, 12); top = np.sort(spot.ravel())[-9:]
    cut = lambda m: [s for r in np.array_split(m, grid) for s in (np.array_split(r, grid, 1) if m.ndim > 1 else [r])]; f = np.array([[s.mean() for s in cut(a)], [s.std() for s in cut(a)], [s.mean() for s in cut(e)], [s.max() for s in cut(b)]])
    return np.concatenate([np.sort(f, 1)[:, [0, len(f[0]) // 2, -3, -2, -1]].ravel(), f.mean(1), [f[3].max() - np.median(f[3]), spot.max(), top.mean(), spot.max() / (spot.std() + 1e-9)]])


class Tool(Scaffold):
    name, asks = "read", "What does this scan, trace or note show?"
    bars = ("Chance", "percent", "none")
    extra = {"outcome": "the finding", "most_missed": .1, "certain_enough": .9}
    eye = staticmethod(small_eye); folder = pathlib.Path(".")

    def demo(self, n=900, seed=0, size=64):
        """Made-up pictures: noise, with a soft round spot in half of them."""
        r = np.random.default_rng(seed); yy, xx = np.mgrid[:size, :size]; R = []
        for i in range(n):
            a = r.normal(0, 1, (size, size)) + .8 * np.sin(xx / r.uniform(5, 9)) ; y = int(r.random() < .5); box = ""
            if y: cy, cx, s = r.integers(12, size - 12), r.integers(12, size - 12), r.uniform(2.5, 5); a += r.uniform(1.2, 3.) * np.exp(-((yy - cy) ** 2 + (xx - cx) ** 2) / (2 * s * s)); box = f"{cy - 8} {cx - 8} {cy + 8} {cx + 8}"
            R.append({"id": f"p{i}", "when": i, "file": a.astype(np.float32), "label": y, "box": box, "group": "AB"[i % 2]})
        return R

    def open(self, f):
        if isinstance(f, np.ndarray): return f
        name, _, k = str(f).partition("#"); p = self.folder / name
        if p.suffix == ".npz": return self.pack(p)[int(k)].astype(float)        # many pictures in one file: pictures.npz#12
        if p.suffix == ".npy": return np.load(p, allow_pickle=False)
        from PIL import Image
        return np.asarray(Image.open(p).convert("L"), float)

    def pack(self, p):
        if p not in self.__dict__.setdefault("packs_", {}): self.packs_[p] = np.load(p, allow_pickle=False)["pictures"]
        return self.packs_[p]

    def features(self, rows): return np.array([self.eye(self.open(r["file"])) for r in rows])

    def fit(self, rows, tune=None):
        tune = tune or rows[len(rows) * 3 // 4:]; self.m_ = make_pipeline(StandardScaler(), LogisticRegression(C=.3, max_iter=3000)).fit(self.features(rows), [int(r["label"]) for r in rows]); self.X_ = None
        p, y = self.m_.predict_proba(self.features(tune))[:, 1], np.array([int(r["label"]) for r in tune]); s = np.sort(p[y == 1]); self.line_ = float(s[int(self.c["most_missed"] * len(s))]) if len(s) else .5; q = np.sort(p[y == 0]); self.sure_ = (float(np.quantile(s, 1 - self.c["certain_enough"])) if len(s) else .5, float(np.quantile(q, self.c["certain_enough"])) if len(q) else .5); return self

    def chance(self, a): return float(self.m_.predict_proba(self.eye(a)[None])[0, 1])

    def where(self, a, patch=8):
        """Cover one patch at a time. Where covering it drops the chance most is where it is looking."""
        a = np.asarray(a, float); base = self.chance(a); n = [s // patch for s in a.shape[:2]] if a.ndim > 1 else [a.shape[0] // patch]; H = np.zeros(n)
        for k in np.ndindex(*n): b = a.copy(); b[tuple(slice(i * patch, (i + 1) * patch) for i in k)] = np.median(a); H[k] = base - self.chance(b)
        return H

    def test(self, rows):
        y, p = np.array([int(r["label"]) for r in rows]), self.m_.predict_proba(self.features(rows))[:, 1]; one = np.array([self.open(r["file"]).max() for r in rows]); R = Report(self.name, len(rows)); R.score("Telling pictures apart", "Ranks a picture with the finding above one without", auc(y, p), auc(y, one), "The brightest point alone", show="in 100", means="Shown one picture with the finding and one without, it picks the right one {tool} times in 100. A coin toss gets 50."); hit = p >= self.line_; sens, spec = float(hit[y == 1].mean()), float((~hit)[y == 0].mean()); R.score("Found", "Share of findings it catches", sens, show="in 100", means="Of every 100 pictures with the finding, it catches {tool}."); R.score("Cleared", "Share of normal pictures it clears", spec, show="in 100", means="Of every 100 normal pictures, it clears {tool}. The rest get a second look for nothing."); lo = bootstrap(hit[y == 1].astype(float))[1]
        R.gate("At least 50 with the finding and 50 without?", min(y.sum(), (1 - y).sum()) >= 50, f"{int(y.sum())} with, {int((1 - y).sum())} without"); R.gate(f"Misses no more than {100 * self.c['most_missed']:.0f} in 100, give or take?", sens >= 1 - self.c["most_missed"] - .05, f"Catches {100 * sens:.0f}% (at least {100 * lo:.0f}% with 95% confidence)"); R.gate("Are its chances honest?", calibration(y, p) <= .08, f"Off by {100 * calibration(y, p):.1f} points on average")
        B = [r for r in rows if r.get("box") and self.chance(self.open(r["file"])) >= self.line_][:60]
        if B:
            ok = 0
            for r in B: a = self.open(r["file"]); H = self.where(a); k = np.unravel_index(H.argmax(), H.shape); t, l, b, e = map(float, str(r["box"]).split()); ok += t - 8 <= k[0] * 8 <= b + 8 and l - 8 <= k[1] * 8 <= e + 8
            R.gate("Does it look in the right place?", ok / len(B) >= .8, f"In {ok} of {len(B)} pictures the part that mattered most was on the finding")
        g = {k: float(hit[i & (y == 1)].mean()) for k in {r.get("group") for r in rows} - {None} for i in [np.array([r.get("group") == k for r in rows])] if (i & (y == 1)).sum() >= 20}
        if len(g) > 1: R.gate("Equally good in every group?", max(g.values()) - min(g.values()) <= .1, ", ".join(f"{k} catches {100 * v:.0f}%" for k, v in sorted(g.items())))
        return R

    def decide(self, case):
        """case: {"file": a picture or a path}."""
        if case.get("file") is None: return self.answer("need_facts", "There is no picture to read.", unknown=["The picture or trace."])
        a = self.open(case["file"]); p = self.chance(a); f = self.c["outcome"]; lo, hi = min(self.sure_), max(self.sure_); H = self.where(a); k = np.unravel_index(H.argmax(), H.shape); place = ("the " + ["top", "middle", "bottom"][min(2, 3 * k[0] // H.shape[0])] + " " + ["left", "center", "right"][min(2, 3 * k[1] // H.shape[1])]) if H.ndim == 2 else f"about {100 * (k[0] + .5) / H.shape[0]:.0f}% of the way along"
        why = [say("chance", f"The chance that {f} is here is {pc(p)}.", ["chance"])] + ([say("where", f"The part that mattered most is {place}.", ["mattered most"])] if p >= self.line_ else []); n = {"chance": p, "heat": H.round(4).tolist()}
        if lo < p < hi: return self.answer("not_sure", "It can't tell. A person should read this one first.", why, "a clearer picture.", next_steps=["Move it to the front of the reading list."], **n)
        if p >= self.line_: return self.answer("found", f"It shows {f}, most likely.", why, f"a chance under {pc(self.line_)}.", next_steps=[*(self.c.get("check_first") or []), "Look at the marked place yourself.", "Confirm before acting."], **n)
        return self.answer("clear", f"No sign of {f}.", why, f"a chance of {pc(self.line_)} or more.", next_steps=["A person still reads this picture.", "This tool looks for one thing only. Other problems can be there."], **n)

    def example(self, rows, k):
        """One clear finding, one clean picture, and one it is unsure about."""
        P = self.m_.predict_proba(self.features(rows))[:, 1]; y = np.array([int(r["label"]) for r in rows]); lo, hi = min(self.sure_), max(self.sure_); i = [np.where(y == 1)[0][np.argsort(-P[y == 1])[3]], np.where(y == 0)[0][np.argsort(P[y == 0])[3]], int(np.argmin(abs(P - (lo + hi) / 2)))][k]; return {"file": rows[i]["file"]}

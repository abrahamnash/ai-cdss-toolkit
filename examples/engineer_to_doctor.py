"""Five things an engineer sees, and what the doctor reads instead. Everything here is made up."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np
from made_up_patients import build, patients, FEATURES, UNITS
from cdss import translate as t

def gallery(seed=3):
    r = np.random.default_rng(seed); m = build(); X, y = patients(4000, 5); names = list(FEATURES.values()); units = {FEATURES[k]: u for k, u in UNITS.items()}
    p = m.risk(X); x = X[np.argmin(abs(p - .62))].round(1); w = np.array(list(m.contributions(x).values()))
    # A pretend image network: 64 internal numbers, with two directions that stand for ideas doctors know.
    c = {"marrow scarring": r.normal(size=64), "fresh swelling": r.normal(size=64)}; ordinary = r.normal(size=(500, 64))
    act = r.normal(size=64) * .3 + 2.4 * c["marrow scarring"] / np.linalg.norm(c["marrow scarring"])
    yy, xx = np.mgrid[:60, :60]; hip = (xx - 20) ** 2 + (yy - 25) ** 2 < 90; shaft = (abs(xx - 20) < 5) & (yy > 36)
    heat = np.exp(-((xx - 22) ** 2 + (yy - 26) ** 2) / 40); corner = np.exp(-((xx - 55) ** 2 + (yy - 5) ** 2) / 20)
    reg = {"top of the thigh bone": hip, "shaft of the thigh bone": shaft}; vec = lambda v: np.array2string(np.asarray(v)[:6], precision=2, separator=", ") + (" …" if len(v) > 6 else "")
    return [("Attribution (SHAP-style values)", vec(w), t.from_attributions(w, names, x, units)),
            ("Counterfactual (nearest point across the line)", f"x' = argmin |x' - x| subject to f(x') < 0.5, x = {vec(x)}", t.from_counterfactual(m.risk, x, names, X.std(0), units)),
            ("Similar patients (nearest neighbours)", "indices in patient space", t.from_similar_patients(X, y, x, X.std(0))),
            ("Concept vectors (directions inside a network)", vec(act), t.from_concept_vectors(act, c, ordinary)),
            ("Saliency map (heat map on a scan)", "60 x 60 grid of numbers", t.from_saliency_map(heat, reg)),
            ("Saliency map, looking in the wrong place", "60 x 60 grid of numbers", t.from_saliency_map(corner, reg))]

if __name__ == "__main__":
    for name, raw, s in gallery():
        print(f"\n{name}\n  Engineer sees: {raw}\n  Doctor reads:  " + " ".join(k["plain"] for k in s))

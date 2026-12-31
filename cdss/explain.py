"""Layer 2, explanation. Everything the note may say, as plain data. The language layer sees this and nothing else."""
import numpy as np

def explain(model, x, top=3):
    x = np.asarray(x, float).ravel()
    c = model.contributions(x)
    names = list(model.features)
    order = sorted((f for f in names if abs(c[f]) >= 0.1), key=lambda f: -abs(c[f]))[:top]
    return {
        "outcome": model.outcome,
        "risk_percent": min(99.9, max(0.1, round(100 * float(model.risk(x)[0]), 1))),  # never claims certainty
        "answer": model.answer(x),
        "error_rate_percent": round(100 * model.alpha),
        "factors": [{"key": f, "name": model.features[f], "value": round(float(x[names.index(f)]), 1),
                     "unit": model.units.get(f, ""), "direction": "raises" if c[f] > 0 else "lowers",
                     "weight": round(c[f], 2)} for f in order],
        "unusual": [model.features[f] for f in model.unusual(x)],
    }

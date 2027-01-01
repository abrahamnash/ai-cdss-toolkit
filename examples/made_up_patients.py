"""A demonstration on made-up patients. The numbers were invented for this file and say nothing about real medicine.

Decision: which adults with an unexplained large spleen should be offered a blood test for a rare storage disease?
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import json
import numpy as np
from cdss import RiskModel, explain, write_note

FEATURES = {"spleen": "spleen length", "platelets": "platelet count", "hb": "hemoglobin", "ferritin": "ferritin", "bone_pain": "bone pain score"}
UNITS = {"spleen": "cm", "platelets": "x10^9/L", "hb": "g/dL", "ferritin": "ng/mL", "bone_pain": "of ten"}

def patients(n, seed, shift=0.0):
    r = np.random.default_rng(seed)
    y = r.random(n) < 0.10
    X = np.column_stack([r.normal(13 + 4 * y + shift, 2.2), r.normal(230 - 95 * y, 55), r.normal(13.6 - 1.3 * y, 1.3),
                         np.exp(r.normal(4.6 + 1.1 * y, .7)), np.clip(r.normal(1.5 + 2.5 * y, 1.6), 0, 10)])
    return X, y.astype(int)

def build(seed=1):
    X, y = patients(6000, seed); A, b = patients(3000, seed + 100)
    return RiskModel("Chance this person has the storage disease", FEATURES, UNITS).fit(X, y, A, b)

def good_llm(e):  # stands in for a language model that behaves
    s = f"The model puts the chance at {e['risk_percent']}%"
    s += ", and it is not sure either way." if e["answer"] == "not sure" else "."
    s += "".join(f" The {f['name']} of {f['value']}{' ' + f['unit'] if f['unit'] else ''} {f['direction']} the risk." for f in e["factors"])
    return s + (" This patient differs from those the model learned from." if e["unusual"] else "")

def stand_in(prompt):  # a real language model gets the same prompt
    return good_llm(json.loads(prompt[prompt.index("{"):]))

if __name__ == "__main__":
    m = build(); X, y = patients(4000, 999); p = m.risk(X)
    ans = np.array([m.answer(x) for x in X])
    print("Calibration on new made-up patients (predicted, then what happened):")
    for a, b in ((0, .05), (.05, .2), (.2, .5), (.5, 1.01)):
        k = (p >= a) & (p < b); print(f"  {100*a:.0f}-{100*min(b,1):.0f}%: {k.sum()} people, predicted {100*p[k].mean():.1f}%, observed {100*y[k].mean():.1f}%")
    print("Answers:", {a: int((ans == a).sum()) for a in ("yes", "no", "not sure")})
    print(f"True cases answered 'no': {int(((ans=='no')&(y==1)).sum())} of {int(y.sum())}; people without it answered 'yes': {int(((ans=='yes')&(y==0)).sum())} of {int((y==0).sum())}\n")
    e = explain(m, X[np.argsort(-p)[40]]); print(write_note(e, stand_in)["note"], "\n")
    liar = lambda prompt: stand_in(prompt).replace("raises", "lowers", 1)
    r = write_note(explain(m, X[np.argsort(-p)[40]]), liar); print("A note with one flipped direction was caught:", r["problems"]); print("Shown instead:\n" + r["note"])

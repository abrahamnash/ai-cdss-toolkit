"""The five kinds of decision, each running from start to finish. Every person, condition and number here is invented."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import numpy as np
from cdss import *
from cdss.ingredients import black_box

def people(n, seed):
    """An invented world: three causes of a swollen knee. "Condition A" makes fever, "B" is common in older people, "C" follows a fall."""
    r = np.random.default_rng(seed); y = r.choice(["condition A", "condition B", "condition C"], n, p=[.2, .5, .3]); a, b, c = (y == "condition A"), (y == "condition B"), (y == "condition C")
    return np.column_stack([r.normal(99 + 2.6 * a, .8), r.normal(45 + 18 * b, 12), (r.random(n) < .1 + .8 * c).astype(float), np.clip(r.normal(300 + 350 * a + 120 * c, 110), 20, None)]), y

NAMES, UNITS = ["temperature", "age", "a recent fall", "fluid on the scan"], {"temperature": "°F", "age": "years", "a recent fall": "yes/no", "fluid on the scan": "square mm"}

def later(n, seed):
    """Another invented world: who gets worse over 24 hours. Some people leave before then."""
    r = np.random.default_rng(seed); X = np.column_stack([r.normal(82, 14, n), np.minimum(r.normal(96, 2.2, n), 100), r.normal(60, 15, n)]); h = .012 * np.exp(.055 * (X[:, 0] - 82) - .38 * (X[:, 1] - 96) + .02 * (X[:, 2] - 60)); t = r.exponential(1 / h); leave = r.uniform(6, 40, n); T = np.minimum(np.minimum(t, leave), 24)
    return X, T, (t <= leave) & (t <= 24), h

def what_is_wrong():
    X, y = people(3000, 1); C, d = people(1500, 2)
    return WhatIsWrong(RiskNow(NAMES, UNITS, possible={"temperature": (80, 112), "age": (0, 120), "fluid on the scan": (0, 5000)}, other_units={"temperature": [{"unit": "°C plus 32", "times": 1.8}]}).fit(X, y, C, d), tests={"joint fluid test": {"condition A": .9, "condition B": .05, "condition C": .05}, "X-ray": {"condition A": .1, "condition B": .7, "condition C": .3}},
                       record=ReadTheRecord({"a recent fall": ["fell", "fall", "tripped"]}), pictures={"fluid on the scan": SeeAndMeasure("fluid on the scan", (1., 1.))})

def scan(area, seed=0):
    r = np.random.default_rng(seed); q = np.sqrt(area / np.pi); b, a = np.mgrid[:64, :64]; return ((a - 32) ** 2 + (b - 32) ** 2 < q * q) * 1. + r.normal(0, .08, (64, 64))

def survival(): X, T, E, _ = later(2500, 3); return RiskLater(["heart rate", "oxygen level", "age"], {"heart rate": "a minute", "oxygen level": "%", "age": "years"}, possible={"heart rate": (20, 250), "oxygen level": (40, 100), "age": (0, 120)}).fit(X, T, E)

def which_treatment(risk):
    return WhichTreatment(risk, "getting worse", 24, {"watchful waiting": {"effect": 1., "harms": {"a bad bleed": .002}}, "medicine one": {"effect": (.6, .45, .8), "harms": {"a bad bleed": (.03, .02, .04)}}, "medicine two": {"effect": (.7, .5, .95), "harms": {"a bad bleed": (.01, .005, .02)}}},
                          WeighItTogether({"getting worse": 60, "a bad bleed": 100}), rules={"medicine one": [Rule("Has this person had a bleed before?", "past_bleed")]})

def how_much_when(): return HowMuchWhen(GettingWorse("blood marker", "units", limit=50, bad="above"), HasItChanged("blood marker", "units", 4, 6), every=3)
def another_test(): return AnotherTest("scan", "condition A", sensitivity=.9, specificity=.85, benefit=4, harm=1, test_harm=.02)
def where_how_fast(risk): return WhereHowFast(risk, "getting worse", 24, [("home", .1), ("ward", .5), ("intensive care", 1.)], rules=[Rule("Is there someone at home?", "someone_home", stops_when=False)])

def all_five():
    w = what_is_wrong(); s = survival(); t = GettingWorse("heart rate", "a minute", 110).fit(range(6), [84, 88, 91, 97, 99, 104])
    return [w([101.2, 44, np.nan, np.nan], "Came in with a hot knee. No recent fall. Feels unwell.", {"fluid on the scan": scan(640)}), w([99.1, 58, 1, 380]), which_treatment(s)([96, 93, 70], {"past_bleed": False}), which_treatment(s)([96, 93, 70]),
            how_much_when()([0, 3, 6, 9], [36, 39, 43, 47]), another_test()(.3), another_test()(.02), where_how_fast(s)([78, 97, 45], {"someone_home": True}), where_how_fast(s)([98, 93, 66], {}, t)]

if __name__ == "__main__":
    for a in all_five(): print("\n" + a.question.upper() + "\n" + a.text())
    X, y = people(3000, 1); C, d = people(1500, 2); Z, e = people(3000, 5); m = RiskNow(NAMES, UNITS).fit(X, y, C, d); b = RiskNow(NAMES, UNITS, black_box()).fit(X, y, C, d)
    print("\nREADABLE OR BLACK BOX?\n" + choose_model(lambda q: m.chance(q, "condition A"), lambda q: b.chance(q, "condition A"), Z, e == "condition A")["why"])
    print("\nCAN THE BLACK BOX'S EXPLANATIONS BE TRUSTED?"); [print(f"- {k}: {v}") for k, v in trust.report(b.explainer("condition A"), Z[:40]).items()]

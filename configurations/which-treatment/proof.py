"""Is the kit honest, and is it worth using? Run on a second trial, from somewhere else, that it never learned from.

The question most tools skip: does choosing person by person do better than giving EVERYONE the one best option?
"""
import numpy as np
from scipy import stats
from .layer1_base import known_by, regress
from .layer2_xai import second_choice


def _loss(kit, T):
    """For each measured outcome: (did it happen, weight). People who left early are stood in for by those who stayed."""
    return {o: known_by(T["outcomes"][o], kit.when) for o in kit.measured}

def value(kit, T, choice, L=None, rows=None, minds=None, parts=False):
    """How much harm people come to if everyone follows `choice`, as one weighted score, or as parts: the chance of each outcome. Uses only people who, by chance, got what the choice says."""
    L = L or _loss(kit, T); m = minds or kit.spec["minds"]; i = np.arange(len(T["arm"])) if rows is None else rows; same = (T["arm"] == choice)[i]; out = 0.; each = {}
    for o, (y, w) in L.items(): k = w[i] * same; out += m[o] * (k * y[i]).sum() / max(k.sum(), 1e-9); each[o] = float((k * y[i]).sum() / max(k.sum(), 1e-9))
    if parts: return each
    for h in {h for d in kit.fixed.values() for h in d}: out += m[h] * np.array([np.atleast_1d(kit.fixed[o].get(h, 0))[0] for o in kit.options])[choice[i]].mean()
    return float(out)

def beats_one_for_all(kit, T, draws=400, seed=0):
    """Positive gain: choosing person by person spares more harm. Scaled so that 0.01 is worth one serious event avoided in 100 people."""
    L = _loss(kit, T); r = np.random.default_rng(seed); n = len(T["arm"]); mine = kit.choose(T["X"]); one = np.full(n, kit.options.index(kit.best_for_all_)); s = kit.spec["minds"][kit.main]; g = lambda i=None: (value(kit, T, one, L, i) - value(kit, T, mine, L, i)) / s
    lo, hi = np.percentile([g(r.integers(0, n, n)) for _ in range(draws)], [2.5, 97.5]); gain = g(); a, b = value(kit, T, one, L, parts=True), value(kit, T, mine, L, parts=True); return {"gain": gain, "fewer": {o: a[o] - b[o] for o in a}, "low": float(lo), "high": float(hi), "verdict": "clear gain" if lo > 0 else "worse" if hi < 0 else "no clear gain", "against": kit.best_for_all_, "different_choice": float((mine != one).mean())}

def promised_and_seen(kit, T, option, parts=3):
    """Split people by the gain the kit promised them. Did each part really gain that much?"""
    p = kit.chances(T["X"], kit.options[0])[kit.main] - kit.chances(T["X"], option)[kit.main]; y, w = known_by(T["outcomes"][kit.main], kit.when); cut = np.quantile(p, np.linspace(0, 1, parts + 1)); g = np.clip(np.searchsorted(cut, p, side="right") - 1, 0, parts - 1); k = kit.options.index(option); out = []
    for j in range(parts):
        a, b = [(g == j) & (T["arm"] == v) for v in (0, k)]; m = lambda i: (np.average(y[i], weights=w[i]), (w[i].sum() ** 2 / (w[i] ** 2).sum())); (pa, na), (pb, nb) = m(a), m(b); e = 1.96 * np.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb); out.append({"promised": float(p[g == j].mean()), "seen": float(pa - pb), "low": float(pa - pb - e), "high": float(pa - pb + e), "missed": bool(abs(pa - pb - p[g == j].mean()) > e * 2.64 / 1.96)})      # "missed" uses a wider line, because six groups are looked at
    return out

def expected_and_seen(kit, T):
    """In each group of people: how many had the outcome, against how many the kit expected. Above 1, the kit missed people there."""
    y, w = known_by(T["outcomes"][kit.main], kit.when); P = np.array([kit.chances(T["X"], o)[kit.main] for o in kit.options])[T["arm"], np.arange(len(T["arm"]))]; out = {}
    for g in ["everyone"] + sorted(set(T["group"])): i = np.full(len(y), True) if g == "everyone" else T["group"] == g; s = float((w[i] * y[i]).sum() / (w[i] * P[i]).sum()); e = 1.96 / np.sqrt(y[i].sum()); out[g] = {"ratio": s, "low": float(s * np.exp(-e)), "high": float(s * np.exp(e))}
    return out

def nothing_where_nothing_should_be(kit, T, outcome):
    """The medicines can't affect this outcome. If they seem to, the data are not what they claim. Returns a p value: below 0.05 is a warning."""
    y, w = known_by(T["outcomes"][outcome], kit.when); k = w > 0; A = np.eye(len(kit.options))[T["arm"]][:, 1:]; b, V = regress(np.column_stack([np.ones(k.sum()), A[k]]), y[k], w[k]); return float(stats.chi2.sf(b[1:] @ np.linalg.solve(V[1:, 1:], b[1:]), len(b) - 1))

def prove(kit, T, unrelated="a broken wrist"):
    """Runs everything, and remembers the verdict so that every card shows it."""
    P = beats_one_for_all(kit, T); act = [o for o in kit.options[1:]]; P["promised_and_seen"] = {o: promised_and_seen(kit, T, o) for o in act}; P["groups"] = expected_and_seen(kit, T); P["unrelated_p"] = nothing_where_nothing_should_be(kit, T, unrelated) if unrelated in T["outcomes"] else None
    P["two_methods_agree"] = None if kit.second_ is None else float((second_choice(kit, kit.second_, T["X"]) == np.array(kit.options)[kit.choose(T["X"])]).mean()); kit.proof_ = P; return P

def in_words(kit):
    """The proof as plain lines."""
    P = kit.proof_; e = kit.effects[kit.main]; c = lambda v: f"{100 * v:.1f}"; L = [f"Does the benefit differ between people? {'Yes, and the kit uses that.' if e.differs() else 'No clear sign, so everyone gets the average effect.'} " + ("" if e.how == "paper" else f" (chance of seeing this by luck: with risk {e.p_['risk']:.3f}, with the named facts {e.p_['facts']:.3f})"),
        f"Against giving everyone {P['against']}: {P['verdict']}. Overall harm spared, as a score where 1.0 is worth one serious event in 100 people: {c(P['gain'])} (from {c(P['low'])} to {c(P['high'])}). In 100 people: " + ", ".join(f"{c(abs(v))} {'fewer' if v >= 0 else 'more'} with {h}" for h, v in P["fewer"].items()) + f". The kit picks something else for {100 * P['different_choice']:.0f}% of people."]
    for o, R in P["promised_and_seen"].items(): L.append(f"{o}, people in 100 spared, promised then seen: " + "; ".join(f"{c(r['promised'])} then {c(r['seen'])} ({c(r['low'])} to {c(r['high'])}{', MISSED' if r['missed'] else ''})" for r in R))
    L += ["People who had the outcome, against the number expected: " + "; ".join(f"{g} {v['ratio']:.2f} ({v['low']:.2f} to {v['high']:.2f})" for g, v in P["groups"].items())]
    if P["unrelated_p"] is not None: L.append(f"An outcome the medicines can't affect: {'no effect seen, as it should be' if P['unrelated_p'] >= .05 else 'AN EFFECT WAS SEEN. Check the data'} (p = {P['unrelated_p']:.2f})")
    if P["two_methods_agree"] is not None: L.append(f"Two ways of doing the sums pick the same option for {100 * P['two_methods_agree']:.0f}% of people.")
    L.append(f"Readable model or black box? {kit.choice_['why']}"); return L

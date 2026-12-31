"""Layer 2 for black boxes: explainable AI (XAI). Seven ways to open a model nobody can read.

Every method here is "model-agnostic": it needs only a function that turns a table of patients into numbers.
So the same code explains a neural network, a forest, a survival model, or the *benefit* of a treatment.

    ex = Explainer(model.predict, background=X_train, names=["age", "hemoglobin"], units={"age": "years"})
    ex.shap(x)             what pushed this answer up or down
    ex.lime(x)             the same question, asked another way. Compare the two
    ex.counterfactual(x)   the smallest change that would flip the answer
    ex.rules(x)            a short rule list that imitates the model
    ex.similar(x)          the past patients the model treats most alike
    ex.importance(X, y)    which facts the model leans on overall
    ex.curve("age")        how one fact moves the answer, all else fixed

For images: occlusion_map(). For ideas inside a neural network: concept_test().
Always test an explanation before showing it: see trust.py. Papers, licences and other tools: library/explanation.csv.
"""
from dataclasses import dataclass, field
from itertools import combinations
from math import factorial
import numpy as np
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.tree import DecisionTreeRegressor
from . import translate


@dataclass
class Explainer:
    predict: callable            # table of patients (rows) -> one number each
    background: np.ndarray       # ordinary patients, to compare with
    names: list                  # plain-language name of each column
    units: dict = field(default_factory=dict)
    line: float = 0.5            # the answer flips here
    can_change: list = None      # names a counterfactual may alter. Leave out age and other fixed facts
    max_background: int = 100    # more is steadier and slower
    seed: int = 0

    def __post_init__(self):
        B = np.asarray(self.background, float); r = np.random.default_rng(self.seed)
        self.all_ = B; self.bg_ = B[r.choice(len(B), min(len(B), self.max_background), replace=False)]
        self.mean_, self.sd_ = B.mean(0), np.where(B.std(0) == 0, 1, B.std(0))
        self.names = list(self.names); self._tree = None

    def _f(self, X):
        return np.asarray(self.predict(np.atleast_2d(np.asarray(X, float))), float).ravel()

    # --- What pushed it? -------------------------------------------------------------------------------------------
    def shap(self, x, rounds=60):
        """SHAP values (Lundberg and Lee 2017). They add up exactly: usual + sum(values) = this patient's answer.

        Exact for up to 10 facts. Beyond that, averages over random orders, which still adds up exactly.
        """
        x = np.asarray(x, float).ravel(); d = len(x); base = float(self._f(self.bg_).mean())
        if d <= 10:
            v = {}
            for bits in range(2 ** d):
                Z = self.bg_.copy(); on = [i for i in range(d) if bits >> i & 1]; Z[:, on] = x[on]; v[bits] = Z
            out = self._f(np.vstack([v[b] for b in range(2 ** d)])).reshape(2 ** d, -1).mean(1); phi = np.zeros(d)
            for i in range(d):
                for b in range(2 ** d):
                    if not b >> i & 1:
                        s = bin(b).count("1"); phi[i] += factorial(s) * factorial(d - s - 1) / factorial(d) * (out[b | 1 << i] - out[b])
            return {"usual": base, "values": phi, "answer": base + phi.sum(), "exact": True}
        r = np.random.default_rng(self.seed); phi = np.zeros(d)
        for _ in range(rounds):
            order = r.permutation(d)
            for o in (order, order[::-1]):          # each order and its mirror: steadier for the same work
                Z = self.bg_.copy(); steps = [Z.copy()]
                for i in o: Z[:, i] = x[i]; steps.append(Z.copy())
                m = self._f(np.vstack(steps)).reshape(d + 1, -1).mean(1); phi[o] += np.diff(m)
        phi /= 2 * rounds
        return {"usual": base, "values": phi, "answer": base + phi.sum(), "exact": False}

    def lime(self, x, n=2000, width=0.75):
        """LIME (Ribeiro 2016): a straight-line model that is only valid near this patient."""
        x = np.asarray(x, float).ravel(); r = np.random.default_rng(self.seed); Z = x + r.normal(size=(n, len(x))) * self.sd_
        k = width * np.sqrt(len(x)); w = np.exp(-(((Z - x) / self.sd_) ** 2).sum(1) / k ** 2); S = (Z - self.mean_) / self.sd_; y = self._f(Z)
        m = Ridge(alpha=1e-3).fit(S, y, sample_weight=w)
        return {"values": m.coef_ * (x - self.mean_) / self.sd_, "slope_per_sd": m.coef_, "fit": float(m.score(S, y, w))}

    # --- What would flip it? ---------------------------------------------------------------------------------------
    def counterfactual(self, x, most=2, grid=15):
        """The smallest change that crosses `line` (Wachter 2017), using only values real patients have had.

        It describes the MODEL. It is not advice: lowering the number may do nothing for the person.
        Returns None when no change to `most` facts or fewer is enough.
        """
        x = np.asarray(x, float).ravel(); high = self._f(x)[0] >= self.line
        ok = [i for i, n in enumerate(self.names) if self.can_change is None or n in self.can_change]
        vals = {i: np.unique(np.quantile(self.all_[:, i], np.linspace(.01, .99, grid))) for i in ok}; best = None
        for k in range(1, most + 1):
            for c in combinations(ok, k):
                G = np.array(np.meshgrid(*[vals[i] for i in c])).reshape(k, -1).T; Z = np.repeat(x[None], len(G), 0); Z[:, c] = G
                cost = (abs(G - x[list(c)]) / self.sd_[list(c)]).sum(1); hit = (self._f(Z) >= self.line) != high
                if hit.any():
                    j = np.flatnonzero(hit)[np.argmin(cost[hit])]
                    if best is None or cost[j] < best[0]: best = (cost[j], c, G[j], Z[j])
            if best: break                           # one change is easier to grasp than two
        if best is None: return None
        lo = x.copy(); hi = best[3].copy()            # slide back to just past the line
        for _ in range(30):
            mid = (lo + hi) / 2
            if (self._f(mid)[0] >= self.line) != high: hi = mid
            else: lo = mid
        return {"changes": [{"name": self.names[i], "from": float(x[i]), "to": float(hi[i])} for i in best[1]], "answer": float(self._f(hi)[0]), "patient": hi}

    # --- What rule is it following? --------------------------------------------------------------------------------
    def rules(self, x=None, depth=3):
        """Rule extraction with a surrogate tree (after Craven and Shavlik 1996). Read `agrees` before you trust it."""
        if self._tree is None or self._tree[0] != depth:
            r = np.random.default_rng(self.seed); p = r.permutation(len(self.all_)); a, b = p[: len(p) * 7 // 10], p[len(p) * 7 // 10:]; y = self._f(self.all_)
            t = DecisionTreeRegressor(max_depth=depth, min_samples_leaf=max(5, len(a) // 50), random_state=0).fit(self.all_[a], y[a]); q = t.predict(self.all_[b])
            self._tree = (depth, t, float(((q >= self.line) == (y[b] >= self.line)).mean()), float(abs(q - y[b]).mean()))
        _, t, agrees, off = self._tree; out = {"agrees": agrees, "average_gap": off, "tree": t}
        if x is not None:
            x = np.asarray(x, float).ravel(); T = t.tree_; n = 0; path = {}
            while T.children_left[n] >= 0:
                i, c = int(T.feature[n]), float(T.threshold[n]); left = x[i] <= c; lo, hi = path.get(i, (None, None)); path[i] = (lo, c) if left else (c, hi); n = T.children_left[n] if left else T.children_right[n]
            out["path"] = [{"name": self.names[i], "over": lo, "up_to": hi} for i, (lo, hi) in path.items()]; out["answer"] = float(T.value[n].ravel()[0])
        return out

    # --- Who is it like? -------------------------------------------------------------------------------------------
    def similar(self, x, k=20, outcomes=None):
        """Nearest past patients, weighting each fact by how much the model cares about it for this patient."""
        w = abs(self.shap(x)["values"]); w = w / (w.max() or 1); d = np.sqrt((((self.all_ - np.asarray(x, float).ravel()) / self.sd_ * w) ** 2).sum(1)); i = np.argsort(d)[:k]
        out = {"rows": i, "distance": d[i]}
        if outcomes is not None: out["had_it"] = int(np.asarray(outcomes)[i].sum())
        return out

    # --- The whole model -------------------------------------------------------------------------------------------
    def importance(self, X, y, loss=None, repeats=5):
        """Permutation importance: how much worse the model gets when one column is shuffled. Use patients it has not seen."""
        X, y = np.asarray(X, float), np.asarray(y, float); loss = loss or (lambda y, p: float(((y - p) ** 2).mean())); r = np.random.default_rng(self.seed); base = loss(y, self._f(X)); out = {}
        for i, n in enumerate(self.names):
            s = []
            for _ in range(repeats): Z = X.copy(); Z[:, i] = r.permutation(Z[:, i]); s.append(loss(y, self._f(Z)) - base)
            out[n] = float(np.mean(s))
        return dict(sorted(out.items(), key=lambda t: -t[1]))

    def curve(self, name, bins=20):
        """Accumulated local effects (Apley 2020): the shape of one fact's effect. Safer than partial dependence when facts move together."""
        i = self.names.index(name); v = self.all_[:, i]; e = np.unique(np.quantile(v, np.linspace(0, 1, bins + 1))); step = []; size = []
        for a, b in zip(e[:-1], e[1:]):
            k = (v > a) & (v <= b) if a > e[0] else (v >= a) & (v <= b); L, H = self.all_[k].copy(), self.all_[k].copy(); L[:, i], H[:, i] = a, b
            step.append(float((self._f(H) - self._f(L)).mean()) if k.any() else 0.); size.append(int(k.sum()))
        y = np.r_[0, np.cumsum(step)]; mid = (y[1:] + y[:-1]) / 2; return {"at": e, "effect": y - np.average(mid, weights=size)}

    # --- Into words ------------------------------------------------------------------------------------------------
    def statements(self, x, top=3, past=None):
        """The explanations as checked plain sentences, ready for the language layer."""
        x = np.asarray(x, float).ravel(); out = translate.from_attributions(self.shap(x)["values"], self.names, x.round(1), self.units, top)
        c = self.counterfactual(x)
        if c:
            u = lambda n: " " + self.units[n] if self.units.get(n) else ""; side = "below" if self._f(x)[0] >= self.line else "above"
            t = " and ".join(f"the {q['name']} were {q['to']:.1f}{u(q['name'])} instead of {q['from']:.1f}{u(q['name'])}" for q in c["changes"])
            out.append(translate._s("counterfactual", f"If {t}, the model would put the risk {side} {100 * self.line:g}%. This describes the model, not a treatment.", [q["name"] for q in c["changes"]] + ["model", side]))
        if past is not None:
            s = self.similar(x, 20, past); out.append(translate._s("similar patients", f"Of the 20 most similar past patients, {s['had_it']} had the condition.", ["similar"]))
        return out


def occlusion_map(score, image, patch=8, fill=None):
    """Which part of an image matters: cover each square in turn, and see how far the score falls (Zeiler and Fergus 2014).

    score: image -> number. Turn the map into words with translate.from_saliency_map().
    """
    I = np.asarray(image, float); fill = I.mean() if fill is None else fill; base = float(score(I)); H = np.zeros(I.shape[:2]); N = np.zeros(I.shape[:2]); s = max(1, patch // 2)
    for a in range(0, I.shape[0], s):
        for b in range(0, I.shape[1], s):
            Z = I.copy(); Z[a:a + patch, b:b + patch] = fill; d = base - float(score(Z)); H[a:a + patch, b:b + patch] += d; N[a:a + patch, b:b + patch] += 1
    return H / N


def concept_test(with_idea, without_idea, head, activations, random_sets=20, seed=0):
    """TCAV (Kim 2018): does an idea doctors use, such as "swelling", push a neural network's answer up?

    with_idea, without_idea: the network's inner numbers for examples that do and don't show the idea.
    head: inner numbers -> answer. activations: inner numbers for the patients of interest.
    Returns how hard the idea pushes, the share of patients pushed up, and whether it beats directions made from shuffled labels.
    Look at `real` first: with a simple network even a meaningless direction can push everyone the same way.
    """
    A, B, P = (np.asarray(v, float) for v in (with_idea, without_idea, activations)); r = np.random.default_rng(seed); X = np.vstack([A, B]); y = np.r_[np.ones(len(A)), np.zeros(len(B))]; f = lambda Z: np.asarray(head(Z), float).ravel()
    def push(lab):
        v = LogisticRegression(max_iter=2000).fit(X, lab).coef_[0]; v = v / np.linalg.norm(v); h = 1e-3 * P.std(); return (f(P + h * v) - f(P - h * v)) / (2 * h), v
    d, v = push(y); chance = max(abs(push(r.permutation(y))[0].mean()) for _ in range(random_sets))
    return {"push": float(d.mean()), "share_pushed_up": float((d > 0).mean()), "by_chance_up_to": float(chance), "real": bool(abs(d.mean()) > chance), "direction": v}

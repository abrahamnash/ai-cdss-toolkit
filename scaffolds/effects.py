"""What would happen under each option? The engine shared by `choose` and `time`.

People who got option A are rarely like those who got B, so a plain comparison misleads. This corrects for it twice: once with a model of who
got what, once with a model of what happened. If either model is right, so is the average ("doubly robust", Robins 1994; cross-fitted,
Chernozhukov 2018). It can only correct for facts in the table. A reason nobody wrote down stays hidden.
"""
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from .core import bootstrap

lr = lambda c=.5: make_pipeline(StandardScaler(), LogisticRegression(C=c, max_iter=2000))


class Constant:
    """Stands in when everyone in a group had the same outcome."""
    def __init__(self, v): self.v = v
    def predict_proba(self, X): return np.tile([1 - self.v, self.v], (len(X), 1))

def outcome_model(X, y): return lr().fit(X, y) if 0 < y.sum() < len(y) else Constant((y.sum() + .5) / (len(y) + 1))
p1 = lambda m, X: m.predict_proba(X)[:, 1]


class Effects:
    def __init__(self, k, draws=40, seed=0, by_chance=False): self.k, self.draws, self.seed, self.by_chance = k, draws, seed, by_chance   # by_chance: a trial picked the option, so how likely each was is known

    def scores(self, X, a, y, groups):
        """For each row, the corrected chance of the bad outcome under every option. Also how likely each option was for that row."""
        S = np.zeros((len(y), self.k)); E = np.zeros_like(S)
        for tr, te in GroupKFold(min(5, len(set(groups)))).split(X, a, groups):
            e = E[te] = self.who(self.learn_who(X[tr], a[tr]), X[te]); c = np.clip(e, .03, 1)
            for j in range(self.k):
                mu = p1(outcome_model(X[tr][a[tr] == j], y[tr][a[tr] == j]), X[te]); S[te, j] = mu + (a[te] == j) * (y[te] - mu) / c[:, j]
        return S, E

    def learn_who(self, X, a): return np.bincount(a, minlength=self.k) / len(a) if self.by_chance else lr().fit(X, a) if len(set(a.tolist())) > 1 else np.eye(self.k)[a[0]]

    def who(self, m, X):
        """How likely each option was for each row."""
        if isinstance(m, np.ndarray): return np.tile(np.maximum(m, 1e-3), (len(X), 1))
        e = np.full((len(X), self.k), 1e-3); e[:, m.classes_.astype(int)] = m.predict_proba(X); return e

    def held(self, X, a, y):
        """The same scores for people it never learned from, using only what it learned in training. Steady even when few are held back."""
        E = self.who(self.who_, X); S = self.risk(X); i = np.arange(len(y)); S[i, a] += (y - S[i, a]) / np.clip(E[i, a], .03, 1); return S, E

    def fit(self, X, a, y, groups=None):
        g = np.arange(len(y)) if groups is None else np.unique(np.asarray(groups, str), return_inverse=True)[1]; self.S_, self.E_ = self.scores(X, a, y, g); self.who_ = self.learn_who(X, a); rng = np.random.default_rng(self.seed); ids = np.arange(g.max() + 1); where = [np.where(g == i)[0] for i in ids]; self.M_ = []
        for b in range(self.draws + 1):
            i = np.arange(len(y)) if b == 0 else np.concatenate([where[k] for k in rng.choice(ids, len(ids))]); self.M_.append([outcome_model(X[i][a[i] == j], y[i][a[i] == j]) if (a[i] == j).any() else Constant(y.mean()) for j in range(self.k)])
        self.average_ = self.S_.mean(0); self.best_ = int(self.average_.argmin()); self.W_ = np.array([[self.line(m, X.shape[1]) for m in ms] for ms in self.M_]); return self

    @staticmethod
    def line(m, d):
        """A fitted model as plain weights and a starting point, so thousands of what-ifs take no time."""
        if isinstance(m, Constant): return np.r_[np.zeros(d), np.log(m.v / (1 - m.v))]
        s, l = m[0], m[-1]; w = l.coef_[0] / s.scale_; return np.r_[w, l.intercept_[0] - w @ s.mean_]

    def risk(self, X): X = np.atleast_2d(X); return 1 / (1 + np.exp(-(X @ self.W_[0][:, :-1].T + self.W_[0][:, -1])))

    def spread(self, x):
        """The chance of the bad outcome under each option, redrawn many times: draws x options."""
        return 1 / (1 + np.exp(-(self.W_[1:, :, :-1] @ x + self.W_[1:, :, -1])))

    def value(self, X, a, y, groups, pick, instead=None):
        """How many bad outcomes would be avoided per 100 people if everyone got `pick`, compared with one option for all (the best one, unless `instead` names another)."""
        S, _ = self.held(X, a, y); return bootstrap(100 * (S[:, self.best_ if instead is None else instead] - S[np.arange(len(y)), pick]), groups)

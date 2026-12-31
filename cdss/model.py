"""Layer 1, statistics. A weighted checklist (logistic regression) with calibrated risk and a "not sure" answer."""
from dataclasses import dataclass, field
import numpy as np
from sklearn.linear_model import LogisticRegression

@dataclass
class RiskModel:
    outcome: str                 # what is being predicted, in plain words
    features: dict               # column name -> plain-language name, in column order
    units: dict = field(default_factory=dict)
    alpha: float = 0.1           # the prediction set should miss the true answer at most this often

    def fit(self, X, y, X_cal, y_cal):
        """Learn on (X, y). Set the "not sure" limit on separate patients (X_cal, y_cal)."""
        X, y, X_cal, y_cal = map(np.asarray, (X, y, X_cal, y_cal))
        self.mean_, self.sd_ = X.mean(0), X.std(0)
        self.sd_[self.sd_ == 0] = 1
        self.lo_, self.hi_ = np.percentile(X, 0.5, axis=0), np.percentile(X, 99.5, axis=0)
        self.clf_ = LogisticRegression(C=1.0, max_iter=1000).fit(self._z(X), y)
        # Class-by-class conformal limits, so the promise holds for the rare group too.
        p = self.risk(X_cal)
        self.limit_ = {}
        for c in (0, 1):
            s = np.sort(1 - np.where(c == 1, p, 1 - p)[y_cal == c])
            k = int(np.ceil((len(s) + 1) * (1 - self.alpha)))
            self.limit_[c] = float(s[k - 1]) if k <= len(s) else 1.0
        return self

    def _z(self, X):
        return (np.atleast_2d(np.asarray(X, float)) - self.mean_) / self.sd_

    def risk(self, X):
        return self.clf_.predict_proba(self._z(X))[:, 1]

    def answer(self, x):
        """'yes', 'no' or 'not sure': the answers that can't be ruled out at the chosen error rate."""
        p = float(self.risk(x)[0])
        ok = [c for c in (0, 1) if 1 - (p if c else 1 - p) <= self.limit_[c]]
        return {(1,): "yes", (0,): "no"}.get(tuple(ok), "not sure")

    def contributions(self, x):
        """Log-odds each fact adds, compared with the average patient. They add up exactly to the score."""
        return dict(zip(self.features, (self._z(x)[0] * self.clf_.coef_[0]).tolist()))

    def unusual(self, x):
        """Facts outside the range seen in training, where the model should not be trusted."""
        x = np.asarray(x, float).ravel()
        return [f for f, v, a, b in zip(self.features, x, self.lo_, self.hi_) if v < a or v > b]

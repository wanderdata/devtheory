"""Weighted regressions with Taylor-linearised standard errors for a stratified cluster sample."""
import numpy as np
import pandas as pd

Z90 = 1.6449


class Design:
    """All sampling units of the survey, so that units without observations in a domain still count."""

    def __init__(self, stratum, psu):
        u = pd.DataFrame({"h": np.asarray(stratum), "c": np.asarray(psu)}).drop_duplicates().reset_index(drop=True)
        if u["c"].duplicated().any():
            raise ValueError("a sampling unit appears in two strata")
        self.index = pd.Series(np.arange(len(u)), index=u["c"])
        self.h = pd.factorize(u["h"])[0]
        self.n = np.bincount(self.h)

    def variance(self, psu, S):
        """Variance of the total of the rows of S (influence values, n x k)."""
        i = self.index.reindex(psu).to_numpy()
        T = np.zeros((len(self.h), S.shape[1]))
        for k in range(S.shape[1]):
            T[:, k] = np.bincount(i, S[:, k], len(self.h))
        m = np.stack([np.bincount(self.h, T[:, k]) for k in range(T.shape[1])], 1) / self.n[:, None]
        one = self.n[self.h] == 1                                # strata with a single unit: deviation from zero
        c = np.where(one[:, None], T, T - m[self.h])
        f = np.where(one, 1.0, self.n[self.h] / np.maximum(self.n[self.h] - 1, 1))
        return (c * f[:, None]).T @ c


def wls(y, X, w, psu, design):
    """Coefficients and covariance of a weighted regression. Collinear columns get minimum-norm values."""
    y, X, w = np.asarray(y, float), np.asarray(X, float), np.asarray(w, float)
    A = np.linalg.pinv(X.T @ (w[:, None] * X))
    b = A @ (X.T @ (w * y))
    return b, design.variance(psu, ((w * (y - X @ b))[:, None] * X) @ A)


def mean(y, w, psu, design):
    b, V = wls(y, np.ones((len(y), 1)), w, psu, design)
    return b[0], float(np.sqrt(V[0, 0]))


def line(c, b, V):
    """Estimate, standard error and 90% interval of a linear combination."""
    e, s = float(c @ b), float(np.sqrt(c @ V @ c))
    return {"est": e, "se": s, "lo": e - Z90 * s, "hi": e + Z90 * s}

"""Staggered-entry estimators on a city x quarter panel (WP11).

Imputation estimator of Borusyak, Jaravel and Spiess (2024): city and quarter effects are fitted on
untreated observations only, the fitted untreated outcome is subtracted from treated observations,
and the differences are averaged. Inference: bootstrap over cities, stratified by whether a city is
ever treated in the sample, and randomisation inference that reassigns entry dates between cities.
"""
import numpy as np


def fit_fe(Y, M, X):
    """Weighted two-way regression on a city x quarter grid. Y: outcome; M: weights, zero where an
    observation is not used; X: city x quarter x k covariates (k may be 0). City effects are
    eliminated from the normal equations and the remaining system in quarter effects and slopes is
    solved by minimum-norm least squares. Returns (city effects, quarter effects, slopes), with NaN
    for a city or quarter without observations."""
    nt, k = Y.shape[1], X.shape[2]
    Y = np.where(M > 0, Y, 0.0)
    wc, wt = M.sum(1), M.sum(0)
    ic = np.where(wc > 0, 1 / np.where(wc > 0, wc, 1), 0.0)
    MX = M[:, :, None] * X
    C = np.concatenate([M, MX.sum(1)], axis=1)                # city block against quarters and X
    A = np.zeros((nt + k, nt + k))
    A[np.arange(nt), np.arange(nt)] = wt
    A[:nt, nt:] = MX.sum(0)
    A[nt:, :nt] = A[:nt, nt:].T
    A[nt:, nt:] = np.einsum("ctk,ctl->kl", MX, X)
    r = np.concatenate([(M * Y).sum(0), np.einsum("ctk,ct->k", MX, Y)])
    yc = (M * Y).sum(1)
    A -= C.T @ (ic[:, None] * C)
    r -= C.T @ (ic * yc)
    sol = np.linalg.lstsq(A, r, rcond=1e-10)[0]
    a = ic * (yc - C @ sol)
    g = np.where(wt > 0, sol[:nt], np.nan)
    return np.where(wc > 0, a, np.nan), g, sol[nt:]


class Panel:
    """Arrays city x quarter. Y: outcome (NaN if missing); E: event time in quarters (NaN if never
    treated in the sample); use: observation kept; w: weights (default one)."""

    def __init__(self, Y, E, use=None, w=None, X=None):
        self.Y, self.E = np.asarray(Y, float), np.asarray(E, float)
        self.use = np.isfinite(self.Y) if use is None else (np.asarray(use, bool) & np.isfinite(self.Y))
        self.w = np.ones_like(self.Y) if w is None else np.asarray(w, float)
        self.X = X                                   # city x quarter x k covariates
        self.nc, self.nt = self.Y.shape

    def tau(self, lead_bins=None):
        """City x quarter treatment effects (NaN where not treated or not identified). With
        lead_bins [(a, b), ...] also returns coefficients on event times a..b before entry,
        estimated on untreated observations."""
        E = np.nan_to_num(self.E, nan=-9999.0)
        treated = E >= 0
        M = np.where(self.use & ~treated, self.w, 0.0)
        X = np.zeros((self.nc, self.nt, 0)) if self.X is None else self.X
        a, g, s = fit_fe(self.Y, M, X)
        T = np.where(treated & self.use, self.Y - (a[:, None] + g[None, :] + X @ s), np.nan)
        if lead_bins is None:
            return T
        L = np.stack([((E >= lo) & (E <= hi)).astype(float) for lo, hi in lead_bins], axis=2)
        return T, fit_fe(self.Y, M, np.concatenate([L, X], axis=2))[2][:L.shape[2]]


def average(T, E, w, lo, hi):
    m = np.isfinite(T) & (np.nan_to_num(E, nan=-999) >= lo) & (np.nan_to_num(E, nan=-999) <= hi)
    return np.nan if not m.any() else float((T[m] * w[m]).sum() / w[m].sum())


WINDOWS = {"main": (1, 12), "year1": (1, 4), "year2": (5, 8), "year3": (9, 12)}
LEADS = [(-4, -1), (-8, -5)]


def statistics(p):
    T, leads = p.tau(LEADS)
    r = {k: average(T, p.E, p.w, *v) for k, v in WINDOWS.items()}
    r["lead_4_1"], r["lead_8_5"] = leads
    return r


def subset(p, idx):
    return Panel(p.Y[idx], p.E[idx], p.use[idx], p.w[idx], None if p.X is None else p.X[idx])


def bootstrap(p, reps, seed, extra=None):
    """City bootstrap. Returns {statistic: array of draws}. `extra`: list of other panels on the
    same cities, resampled with the same draws (for ratios); then a list of dicts is returned."""
    rng = np.random.default_rng(seed)
    ev = np.isfinite(p.E).any(1)
    A, B = np.flatnonzero(ev), np.flatnonzero(~ev)
    panels = [p] + list(extra or [])
    out = [[] for _ in panels]
    while len(out[0]) < reps:
        idx = np.concatenate([rng.choice(A, len(A)), rng.choice(B, len(B))])
        for k, q in enumerate(panels):
            out[k].append(statistics(subset(q, idx)))
    draws = [{s: np.array([d[s] for d in o]) for s in o[0]} for o in out]
    return draws if extra else draws[0]


def randomisation(Y, w, entry, build, reps, seed):
    """p-value (two-sided) of the main estimate when the vector of entry records is reassigned at
    random between cities. build(entry) returns the event-time and use arrays."""
    rng = np.random.default_rng(seed)

    def main(en):
        E, use = build(en)
        p = Panel(Y, E, use, w)
        return average(p.tau(), p.E, p.w, *WINDOWS["main"])
    obs = main(entry)
    null = np.array([main([entry[i] for i in rng.permutation(len(entry))]) for _ in range(reps)])
    null = null[np.isfinite(null)]
    return obs, null, (1 + (np.abs(null) >= abs(obs) - 1e-15).sum()) / (1 + len(null))


def interval(d, level=0.90):
    d = d[np.isfinite(d)]
    return tuple(np.quantile(d, [(1 - level) / 2, (1 + level) / 2]))

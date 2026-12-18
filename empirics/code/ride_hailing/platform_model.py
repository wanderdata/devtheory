"""Static general equilibrium of a small open dual economy with a ride-hailing platform (WP11).

The tradable good is the numeraire. The working-age population has mass 1. Each person chooses one
activity: non-employment (H), formal wage work (F), informal services (I), licensed taxi driving
(T) or platform driving (P). Tastes over activities follow a three-level nested logit (work or not;
formal or self-directed work; services, taxi or platform) in units of real consumption, so labour
surplus is money-metric and adds to lump-sum income. Equations are in
papers/WP11_ride_hailing/01_theory.md, which uses the same symbols.

Pre-entry prices of services, taxi rides and the perceived formal wage are normalised to 1, and the
remaining technology and taste parameters are solved from observed employment shares and relative
earnings (calibrate()). The platform enters through a taste weight omega_P that is chosen so that
platform employment equals a stated share of the working-age population (solve_entry()).
"""
from __future__ import annotations

import copy
import math

import numpy as np

DEFAULTS = {
    # pre-entry targets (replaced by the ENOE values in calibration.csv)
    "L_F": 0.28, "L_I": 0.26, "L_T": 0.011,   # shares of population 15+
    "x_share": 0.35,                          # share of formal employment in tradables
    "y_I": 0.62, "y_T": 0.80,                 # earnings relative to the formal wage incl. valued benefits
    # technology
    "alpha": 0.65,        # labour exponent of formal firms (specific factor fixed), as in WP04
    "c_T": 0.45, "c_P": 0.55,  # vehicle, fuel and insurance per driver, units of the formal wage
    "rent0": 0.15,        # licence rent per taxi before entry, units of the formal wage
    "util": 1.30,         # paid rides per hour, platform relative to taxi
    # preferences
    "eps": 1.1,           # elasticity of demand for point-to-point rides
    "sigma": 2.5,         # substitution between taxi and platform rides
    "e_part": 0.25,       # elasticity of the employment rate to a proportional rise in real earnings
    "e_mid": 1.5,         # elasticity of formal relative to self-directed employment to formal earnings
    "e_low": 5.0,         # elasticity of relative employment within self-directed work to earnings
    "psi": 0.40,          # tradable share of non-ride spending
    # fiscal
    "tau": 0.20,          # labour taxes and contributions, share of formal labour cost
    "beta": 0.5,          # share of them that workers value as benefits
    "t_P": 0.0,           # taxes withheld on platform fares: none before 2020, about 0.08 since (D-097)
    "ss_P": 0.0,          # social security contribution on platform drivers' earnings
    "t_pi": 0.20,         # effective tax on formal profits, used for the foreign plant comparison
    # platform
    "fee": 0.25,          # commission, share of the fare
    "fee_cost": 0.80,     # resource cost of intermediation, share of the fee
    "dom_spend": 0.15,    # part of that cost bought from domestic services, share of the fee
    "foreign": True,      # owner of the profit (fee less resource cost): foreign or domestic
    # learning (WP04: theta_X*(1-A)/A at A = 0.35)
    "learn": 0.371, "share_N": 0.15,
}


def params(**kw):
    p = copy.deepcopy(DEFAULTS)
    unknown = set(kw) - set(p)
    if unknown:
        raise KeyError(unknown)
    p.update(kw)
    return p


# --------------------------------------------------------------------------- preferences

def price_index(p, P, pT, pP, wP, m_weight):
    """Consumer price index and expenditure shares (tradables, services, taxi, platform)."""
    s, e = p["sigma"], p["eps"]
    tT = pT ** (1 - s)
    tP = wP * pP ** (1 - s) if wP > 0 else 0.0
    pM = (tT + tP) ** (1 / (1 - s))
    pO = P ** (1 - p["psi"])                      # composite of tradables (price 1) and services
    a, b = (1 - m_weight) * pO ** (1 - e), m_weight * pM ** (1 - e)
    PC = (a + b) ** (1 / (1 - e))
    sM = b / (a + b)
    return PC, {"X": (1 - sM) * p["psi"], "N": (1 - sM) * (1 - p["psi"]),
                "T": sM * tT / (tT + tP), "P": sM * tP / (tT + tP)}


def supply(c, v):
    """Nested logit shares and surplus. v: real earnings by activity (P may be absent)."""
    k1, k2, k3, a = c["k1"], c["k2"], c["k3"], c["a"]
    S = {j: math.exp(k3 * (v[j] + a[j])) for j in ("I", "T", "P") if j in v}
    D = sum(S.values())
    eF, eS = math.exp(k2 * (v["F"] + a["F"])), D ** (k2 / k3)
    W = (eF + eS) ** (k1 / k2)
    E = W / (1 + W)
    L = {"H": 1 - E, "F": E * eF / (eF + eS), "P": 0.0}
    L.update({j: E * eS / (eF + eS) * x / D for j, x in S.items()})
    return L, math.log(1 + W) / k1


# --------------------------------------------------------------------------- calibration

def calibrate(p):
    """Solve technology and taste parameters so that the pre-entry equilibrium reproduces the
    targets with P = pT = v_F = 1 and a clearing services market."""
    LF, LI, LT = p["L_F"], p["L_I"], p["L_T"]
    LH = 1 - LF - LI - LT
    te = p["tau"] * (1 - p["beta"])               # net tax wedge on formal labour cost
    W = 1 / (1 - te)
    LX, LN = p["x_share"] * LF, (1 - p["x_share"]) * LF
    al = p["alpha"]
    c = {"p": p, "te": te, "W0": W, "Lbar": LT}
    c["AX"], c["AN"] = W / (al * LX ** (al - 1)), W / (al * LN ** (al - 1))
    c["aI"] = p["y_I"]
    c["eT"] = p["y_T"] + p["c_T"] + p["rent0"]     # rides per taxi driver at price 1
    c["eP"] = p["util"] * c["eT"]
    income = LF * W / al + LI * c["aI"] + LT * (p["y_T"] + p["rent0"])
    c["m"] = LT * c["eT"] / income                 # at unit prices the ride share is the CES weight
    nonride = (1 - c["m"]) * income
    YN = c["AN"] * LN ** al + c["aI"] * LI
    p["psi"] = 1 - YN / nonride                    # services market clears at P = 1
    if not 0.05 < p["psi"] < 0.95:
        raise ValueError(f"targets imply a tradable spending share of {p['psi']:.2f}")
    E, LS = 1 - LH, LI + LT
    vbar = (LF + LI * p["y_I"] + LT * p["y_T"]) / E
    k1, k2, k3 = p["e_part"] / (vbar * LH), p["e_mid"], p["e_low"] / p["y_I"]
    if not k1 <= k2 <= k3:
        raise ValueError("nesting violates utility maximisation: need k1 <= k2 <= k3")
    c["k1"], c["k2"], c["k3"] = k1, k2, k3
    ivW = math.log(E / LH) / k1                    # inclusive value of work that gives employment E
    ivS = ivW + math.log(LS / E) / k2
    c["a"] = {"F": ivW + math.log(LF / E) / k2 - 1.0,
              "I": ivS + math.log(LI / LS) / k3 - p["y_I"],
              "T": ivS + math.log(LT / LS) / k3 - p["y_T"]}
    c["a"]["P"] = c["a"]["T"]                      # platform driving valued like taxi driving
    return c


# --------------------------------------------------------------------------- equilibrium

def evaluate(c, x, wP, LZ=0.0, AXf=1.0, binding=True):
    """All quantities at prices x = (log W, log P, log pT, log pP, yT) and the five residuals.
    binding: all licences are used (the rent adjusts); otherwise the rent is zero and the number of
    taxis adjusts."""
    p = c["p"]
    W, P, pT, pP = (math.exp(v) for v in x[:4])
    yT, al = x[4], p["alpha"]
    vF = W * (1 - c["te"])
    yI = P * c["aI"]
    gross = pP * c["eP"]
    net = (1 - p["fee"] - p["t_P"]) * gross - p["c_P"]
    yP = net * (1 - p["ss_P"] * (1 - p["beta"]))     # perceived earnings after contributions
    PC, sh = price_index(p, P, pT, pP, wP, c["m"])
    v = {"F": vF / PC, "I": yI / PC, "T": yT / PC}
    if wP > 0:
        v["P"] = yP / PC
    L, S = supply(c, v)
    LX = (al * c["AX"] * AXf / W) ** (1 / (1 - al))
    LN = (al * c["AN"] * AXf * P / W) ** (1 / (1 - al))
    YX, YNF = c["AX"] * AXf * LX ** al, c["AN"] * AXf * LN ** al
    prof = (1 - al) * (YX + P * YNF)
    R = pT * c["eT"] - p["c_T"] - yT
    LP = L["P"]
    fares = LP * gross
    fee = p["fee"] * fares
    cost = p["fee_cost"] * fee
    bought = p["dom_spend"] * fee                    # domestic services used by the platform
    fee_dom = 0.0 if p["foreign"] else fee - cost    # profit, if the owner is domestic
    fee_out = fee - bought - fee_dom                 # imported inputs and, if foreign, profit
    plant_va = LZ * W / al                           # foreign formal plant, same labour share
    plant_pi = plant_va - LZ * W
    tax = {"payroll": c["te"] * W * L["F"], "platform": p["t_P"] * fares,
           "ss": p["ss_P"] * (1 - p["beta"]) * net * LP, "plant": p["t_pi"] * plant_pi}
    T = sum(tax.values())
    lump = prof + R * L["T"] + fee_dom + T
    I = vF * L["F"] + yI * L["I"] + yT * L["T"] + yP * LP + lump
    res = np.array([(LX + LN + LZ) / L["F"] - 1,
                    (P * YNF + yI * L["I"]) / (sh["N"] * I + bought) - 1,
                    pT * c["eT"] * L["T"] / (sh["T"] * I) - 1,
                    (fares / (sh["P"] * I) - 1) if wP > 0 else x[3],
                    L["T"] / c["Lbar"] - 1 if binding else R])
    out = dict(W=W, P=P, pT=pT, pP=pP, yT=yT, yP=yP if wP > 0 else np.nan, vF=vF, yI=yI, PC=PC, S=S,
               LX=LX, LN=LN, LZ=LZ, YX=YX, YNF=YNF, prof=prof, R=R, fares=fares, fee=fee, cost=cost,
               fee_dom=fee_dom, fee_out=fee_out, T=T, I=I, plant_va=plant_va, plant_pi=plant_pi,
               sh=sh, **{f"L_{j}": L[j] for j in ("H", "F", "I", "T", "P")},
               **{f"tax_{k}": t for k, t in tax.items()})
    out["vehicles"] = p["c_T"] * L["T"] + p["c_P"] * LP
    # GNI = domestic incomes + taxes = absorption. GDP is higher by the profit of a foreign platform
    # when a resident affiliate books it, and by the after-tax profit of the foreign plant. If rides
    # are intermediated from abroad the whole fee is a services import and the platform adds nothing.
    out["GNI"] = I
    out["GDP_crossborder"] = I + plant_pi * (1 - p["t_pi"])
    out["GDP_affiliate"] = out["GDP_crossborder"] + (fee - cost if p["foreign"] else 0.0)
    lab_v = vF * L["F"] + yI * L["I"] + yT * L["T"] + (yP * LP if wP > 0 else 0)
    out["lump"], out["lab"] = lump, lab_v
    out["welfare"] = lump / PC + S
    # tradables: output plus plant, less consumption, vehicles and what leaves the country
    out["walras"] = (YX + plant_va) - sh["X"] * I - out["vehicles"] - fee_out - plant_pi * (1 - p["t_pi"])
    out["tradable_emp"] = LX + LZ
    return res, out


def _root(f, z, what):
    """Newton's method with a finite-difference Jacobian and step halving; every unknown is a log
    or of order one, so the system is well scaled."""
    z = np.asarray(z, float).copy()
    r = f(z)
    for _ in range(80):
        n = np.abs(r).max()
        if n < 1e-15:
            break
        J = np.empty((len(z), len(z)))
        for j in range(len(z)):
            h = 1e-6
            d = np.zeros(len(z))
            d[j] = h
            J[:, j] = (f(z + d) - f(z - d)) / (2 * h)
        step = np.linalg.solve(J, -r)
        step *= min(1.0, 0.5 / max(np.abs(step).max(), 1e-12))
        a = 1.0
        while a > 1e-6:
            rn = f(z + a * step)
            if np.all(np.isfinite(rn)) and np.abs(rn).max() < n:
                break
            a = a / 2 if n > 1e-12 else 0.0      # converged: stop when a full step no longer improves
        else:
            break
        z, r = z + a * step, rn
    if np.abs(r).max() > 1e-8:
        raise RuntimeError(f"no equilibrium ({what}): {np.abs(r).max():.1e}")
    return z


def _regimes(solve_one):
    """Try the regime in which every licence is used; if the rent would be negative, let the number
    of taxis adjust at a zero rent."""
    try:
        out = solve_one(True)
    except RuntimeError:         # no root with every licence used: the rent has reached zero (D-111)
        return solve_one(False)
    return out if out["R"] >= -1e-10 else solve_one(False)


def solve(c, wP=0.0, LZ=0.0, AXf=1.0, guess=None):
    """Equilibrium for a given platform taste weight wP (0 = no platform)."""
    p = c["p"]
    g = guess if guess is not None else [math.log(c["W0"]), 0.0, 0.0, 0.0, p["y_T"]]

    def one(binding):
        x = _root(lambda z: evaluate(c, z, wP, LZ, AXf, binding)[0], g, f"omega_P={wP:.3g}")
        out = evaluate(c, x, wP, LZ, AXf, binding)[1]
        out.update(x=x, omega_P=wP, licences_bind=binding)
        return out
    return _regimes(one)


def solve_entry(c, target, steps=5):
    """Equilibrium with platform employment equal to `target` (share of population 15+). The taste
    weight omega_P that delivers it is part of the solution."""
    base = solve(c)
    if target <= 0:
        return base
    p = c["p"]
    keep, ss = 1 - p["fee"] - p["t_P"], 1 - p["ss_P"] * (1 - p["beta"])
    k = c["k3"]
    t0 = min(1e-3, target)
    yP = (p["y_T"] + c["a"]["T"] - c["a"]["P"] + math.log(t0 / c["Lbar"]) / k) / ss
    pP = (yP + p["c_P"]) / (keep * c["eP"])
    w = t0 * c["eP"] * pP / (c["Lbar"] * c["eT"]) * pP ** (p["sigma"] - 1)
    z0 = np.append(base["x"], math.log(w))
    z0[3] = math.log(pP)

    def one(binding):
        z = z0
        for t in (np.geomspace(t0, target, steps) if target > t0 else [target]):
            def f(y):
                res, o = evaluate(c, y[:5], math.exp(y[5]), binding=binding)
                return np.append(res, o["L_P"] / t - 1)
            z = _root(f, z, f"L_P={t:.4g}")
        out = evaluate(c, z[:5], math.exp(z[5]), binding=binding)[1]
        out.update(x=z[:5], omega_P=math.exp(z[5]), licences_bind=binding)
        return out
    return _regimes(one)


# --------------------------------------------------------------------------- welfare

def incidence(c, b, e):
    """Exact split of the welfare change between equilibria b and e, in pre-entry consumption units.

    rides: consumer gain from cheaper or better point-to-point rides; services: consumer gain from
    the fall in the price of other services; earnings: change in labour surplus from nominal
    earnings, which are partly the other side of the services price; and the nominal income of
    licence holders, owners of formal firms, domestic recipients of the fee, and the treasury."""
    p, m = c["p"], c["m"]
    wb, we = b["omega_P"], e["omega_P"]
    pc = lambda P, o, w: price_index(p, P, o["pT"], o["pP"], w, m)[0]
    d00, d11 = 1 / b["PC"], 1 / e["PC"]
    d01, d10 = 1 / pc(b["P"], e, we), 1 / pc(e["P"], b, wb)     # only rides change; only services change
    d_rides = 0.5 * ((d01 - d00) + (d11 - d10))
    d_serv = 0.5 * ((d10 - d00) + (d11 - d01))
    base = 0.5 * (b["lump"] + e["lump"]) + 0.5 * (b["lab"] + e["lab"])
    q = 0.5 * (d00 + d11)
    g = {"rides": base * d_rides, "services_prices": base * d_serv,
         "earnings": e["S"] - b["S"] - 0.5 * (b["lab"] + e["lab"]) * (d11 - d00),
         "licence_holders": (e["R"] * e["L_T"] - b["R"] * b["L_T"]) * q,
         "formal_profits": (e["prof"] - b["prof"]) * q,
         "domestic_fee_income": (e["fee_dom"] - b["fee_dom"]) * q,
         "treasury": (e["T"] - b["T"]) * q}
    g["total"] = e["welfare"] - b["welfare"]
    return g


def wedge_formula(c, b, e):
    """Proposition 1 without the direct ride-quality term: the welfare change between two nearby
    equilibria with the same technology and tastes, from quantity changes valued at wedges
    (trapezoid rule), in pre-entry consumption units."""
    p = c["p"]
    avg = lambda k: 0.5 * (b[k] + e[k])
    rides = lambda o: o["L_P"] * c["eP"]
    w_ride = lambda o: (o["tax_platform"] + o["tax_ss"] + o["fee_dom"]) / rides(o)
    per = lambda o: (o["fee"] - o["fee_dom"]) / rides(o)        # resource and foreign cost per ride
    q = 0.5 * (1 / b["PC"] + 1 / e["PC"])
    terms = {"formal_labour": c["te"] * avg("W") * (e["L_F"] - b["L_F"]),
             "licences": avg("R") * (e["L_T"] - b["L_T"]),
             "platform_rides": 0.5 * (w_ride(b) + w_ride(e)) * (rides(e) - rides(b)),
             "fee_per_ride": -0.5 * (rides(b) + rides(e)) * (per(e) - per(b)),
             # the platform's purchases of domestic services are a fixed value, so sellers gain from P
             "sales_to_platform": p["dom_spend"] * avg("fee") * math.log(e["P"] / b["P"])}
    return {k: v * q for k, v in terms.items()}


def growth_path(c, e, b, years=20):
    """Productivity of formal firms relative to the no-entry path when learning depends on
    tradable employment (and, with weight share_N, on other formal employment), as in WP04."""
    p = c["p"]
    d = (e["tradable_emp"] - b["tradable_emp"]) + p["share_N"] * (e["LN"] - b["LN"])
    g = p["learn"] * d
    return g, [(1 + g) ** t - 1 for t in range(years + 1)]

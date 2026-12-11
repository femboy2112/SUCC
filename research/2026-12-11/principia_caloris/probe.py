"""PRINCIPIA CALORIS -- symbolic receipts for QS-01..QS-07.

Standard library + SymPy only.  Every check is an exact symbolic identity (or an
exact rational evaluation); nothing here is floating point.  The script prints a
deterministic JSON receipt; a failed check raises.

Conventions: signature (-,+); base metric g = -F dt^2 + dx^2/F; R = -F''.
Null coordinates u = t - s, v = t + s with ds = dx/F, so g = -F du dv.
hbar is written `hb`; one real massless conformal scalar (multiply by N for N).
"""
import json
import sympy as sp

CHECKS = []


def check(name, expr):
    """Record that `expr` simplifies to exactly zero."""
    val = sp.simplify(expr)
    if val != 0:
        val = sp.simplify(sp.together(sp.expand(val)))
    if val != 0:
        raise AssertionError(f"{name}: residual {val}")
    CHECKS.append(name)


def truth(name, cond):
    if cond is not True and cond != sp.true:
        raise AssertionError(f"{name}: {cond}")
    CHECKS.append(name)


def christoffel(g, X):
    n = len(X)
    gi = g.inv()
    return [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b])
                              - sp.diff(g[b, c], X[d])) for d in range(n)) / 2
              for c in range(n)] for b in range(n)] for a in range(n)]


def ricci(g, X):
    n = len(X)
    G = christoffel(g, X)
    Ric = sp.zeros(n, n)
    for b in range(n):
        for c in range(n):
            Ric[b, c] = sum(sp.diff(G[a][b][c], X[a]) - sp.diff(G[a][b][a], X[c])
                            + sum(G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a]
                                  for d in range(n)) for a in range(n))
    return Ric


t, x, hb, ks, Gn, lam = sp.symbols('t x hbar kappa_s G lambda', positive=True)

# ---------------------------------------------------------------- QS-01
# Arbitrary static lapse F(x): the anomaly-induced stress is conserved and has
# trace hbar R / (24 pi).  (Christensen-Fulling / Davies-Fulling-Unruh form.)
F = sp.Function('F')(x)
A = hb / (96 * sp.pi) * (F * F.diff(x, 2) - F.diff(x) ** 2 / 2) + hb * ks ** 2 / (48 * sp.pi)
B = hb / (96 * sp.pi) * F * F.diff(x, 2)
g2 = sp.diag(-F, 1 / F)
X2 = (t, x)
T2 = sp.diag(2 * A + 2 * B, (2 * A - 2 * B) / F ** 2)   # T_tt, T_xx ; T_tx = 0
Gam = christoffel(g2, X2)
g2i = g2.inv()
R2 = sp.simplify(sum(g2i[a, b] * ricci(g2, X2)[a, b] for a in range(2) for b in range(2)))
check("QS01 scalar curvature R = -F''", R2 + F.diff(x, 2))
check("QS01 trace = hbar R/(24 pi)",
      sum(g2i[a, a] * T2[a, a] for a in range(2)) - hb * R2 / (24 * sp.pi))
for b in range(2):
    div = 0
    for a in range(2):
        for c in range(2):
            cov = sp.diff(T2[a, b], X2[c]) \
                - sum(Gam[d][c][a] * T2[d, b] for d in range(2)) \
                - sum(Gam[d][c][b] * T2[a, d] for d in range(2))
            div += g2i[c, a] * cov
    check(f"QS01 conservation component {b}", div)

# Horizon numerator N = F F'' - F'^2/2 + 2 kappa_s^2 has N' = F F'''.
Nnum = F * F.diff(x, 2) - F.diff(x) ** 2 / 2 + 2 * ks ** 2
check("QS01 N' = F F'''", Nnum.diff(x) - F * F.diff(x, 3))

# Calibration control: the same formulas on the 2D Schwarzschild lapse must give
# the textbook static-vacuum and horizon-regular values.
M = sp.symbols('M', positive=True)
Fs = 1 - 2 * M / x
As = lambda k: hb / (96 * sp.pi) * (Fs * Fs.diff(x, 2) - Fs.diff(x) ** 2 / 2) + hb * k ** 2 / (48 * sp.pi)
check("QS01 control: Schwarzschild static vacuum T_uu",
      As(0) - hb / (24 * sp.pi) * (-M / x ** 3 + sp.Rational(3, 2) * M ** 2 / x ** 4))
check("QS01 control: Schwarzschild T_uv",
      hb / (96 * sp.pi) * Fs * Fs.diff(x, 2) + hb / (24 * sp.pi) * (1 - 2 * M / x) * M / x ** 3)
check("QS01 control: Schwarzschild regular state",
      As(1 / (4 * M)) - hb / (768 * sp.pi * M ** 2) * (1 - 2 * M / x) ** 2
      * (1 + 4 * M / x + 12 * M ** 2 / x ** 2))

# ---------------------------------------------------------------- QS-02 / QS-03
# Native base (CJ-01): c = r(r-1), h = r - 1/2, D = y^2 - c, F = 2(y-h),
# dx/dy = sqrt(D)/y.  x-derivatives are (y/sqrt(D)) d/dy.
y, r = sp.symbols('y r', positive=True)
c = r * (r - 1)
h = r - sp.Rational(1, 2)
D = y ** 2 - c
sD = sp.sqrt(D)


def dx(e):
    return sp.diff(e, y) * y / sD


Fn = 2 * (y - h)
F1 = dx(Fn)
F2 = dx(F1)
F3 = dx(F2)
check("QS02 h^2 - c = 1/4", h ** 2 - c - sp.Rational(1, 4))
check("QS02 F' = 2y/sqrt(D)", F1 - 2 * y / sD)
check("QS02 F'' = -2cy/D^2", F2 + 2 * c * y / D ** 2)
check("QS02 surface gravity F'(horizon)/2 = 2h", (F1 / 2).subs(y, h) ** 2 - (2 * h) ** 2)
truth("QS02 kappa_infinity = lim F'/2 = 1", sp.limit(F1 / 2, y, sp.oo) == 1)

Tuv = hb / (96 * sp.pi) * Fn * F2
Tuu = lambda k: hb / (96 * sp.pi) * (Fn * F2 - F1 ** 2 / 2) + hb * k ** 2 / (48 * sp.pi)
THH = Tuu(2 * h)
closed = hb * c / (48 * sp.pi) * Fn ** 2 * (y ** 2 + 2 * h * y + c) / D ** 2
check("QS02 closed form of horizon-regular T_uu", THH - closed)
check("QS02 T_uv closed form", Tuv + hb * c * y * Fn / (48 * sp.pi * D ** 2))
check("QS02 quartic factorization",
      4 * D ** 2 - D - 2 * y ** 2 + 2 * h * y - (y - h) ** 2 * (4 * y ** 2 + 8 * h * y + 4 * c))
check("QS02 strict upper bound identity",
      (y - h) ** 2 * (y ** 2 + 2 * h * y + c) - D ** 2 + (3 * y ** 2 - 2 * h * y - c) / 4)
check("QS02 bound polynomial at the horizon", (3 * y ** 2 - 2 * h * y - c).subs(y, h) - sp.Rational(1, 4))
check("QS02 regular horizon value of T_uu/F^2",
      (closed / Fn ** 2).subs(y, h) - hb * c * (3 * h ** 2 + c) / (3 * sp.pi))
# general thermal parameter: T_uu(kappa_s) - T_uu(2h) is the constant below
check("QS02 thermal offset", Tuu(ks) - THH - hb * (ks ** 2 - 4 * h ** 2) / (48 * sp.pi))
check("QS02 Boulware horizon value", Tuu(0).subs(y, h) + hb * h ** 2 / (12 * sp.pi))
truth("QS03 Boulware limit at infinity = -hbar/(48 pi)",
      sp.simplify(sp.limit(Tuu(0), y, sp.oo) + hb / (48 * sp.pi)) == 0)
truth("QS03 horizon-regular limit at infinity = hbar c/(12 pi)",
      sp.simplify(sp.limit(THH, y, sp.oo) - hb * c / (12 * sp.pi)) == 0)
check("QS03 kappa_H^2 - kappa_inf^2 = 4c", (2 * h) ** 2 - 1 - 4 * c)
# static-frame energy density rho = T_tt/F = (2A+2B)/F for the regular state
rho = sp.simplify((2 * closed + 2 * Tuv) / Fn)
check("QS03 static energy density closed form",
      rho - hb * c / (24 * sp.pi * D ** 2) * (2 * (y - h) * (y ** 2 + 2 * h * y + c) - y))
check("QS03 static energy density at horizon", rho.subs(y, h) + 2 * hb * c * h / (3 * sp.pi))

# ---------------------------------------------------------------- QS-04
# Independent replay of the classical radial null contraction on the CJ-02 lift
# G4 = -F dt^2 + (D/(y^2 F)) dy^2 + beta y dOmega^2, and the s-wave ratio.
beta, kap, th, ph = sp.symbols('beta kappa_star theta phi', positive=True)
X4 = (t, y, th, ph)
g4 = sp.diag(-Fn, D / (y ** 2 * Fn), beta * y, beta * y * sp.sin(th) ** 2)
Ric4 = ricci(g4, X4)
ell = [1 / sp.sqrt(Fn), sp.sqrt(Fn) * y / sD, 0, 0]          # e_t + e_x
Rll = sp.simplify(sum(Ric4[a, b] * ell[a] * ell[b] for a in range(4) for b in range(4)))
check("QS04 Ric(l,l) = F (y^2+c)/(2 D^2)", Rll - Fn * (y ** 2 + c) / (2 * D ** 2))
Tcl = Fn ** 2 * (y ** 2 + c) / (8 * kap * D ** 2)             # classical T_uu = F Ric(l,l)/(4 kappa)
Tq4 = closed / (4 * sp.pi * beta * y)                         # s-wave lift of the 2D flux
eps = sp.simplify(Tq4 / Tcl)
gfun = (y ** 2 + 2 * h * y + c) / (y * (y ** 2 + c))
check("QS04 ratio closed form", eps - hb * kap * c / (24 * sp.pi ** 2 * beta) * gfun)
num = sp.together(sp.diff(gfun, y)).as_numer_denom()[0]
den = sp.together(sp.diff(gfun, y)).as_numer_denom()[1]
check("QS04 monotonicity numerator",
      sp.expand(num / sp.expand(den) * (y * (y ** 2 + c)) ** 2)
      + (y ** 4 + 4 * h * y ** 3 + 2 * c * y ** 2 + c ** 2))
check("QS04 horizon value of g", gfun.subs(y, h) - (3 * h ** 2 + c) / (h * (h ** 2 + c)))

# ---------------------------------------------------------------- QS-05
# Dilaton gravity (Phi R + V(Phi))/(2G) + Polyakov matter, static sector.
f = sp.Function('f')(x)
Phi = sp.Function('Phi')(x)
V = sp.Function('V')
gs = sp.diag(-f, 1 / f)
Gs = christoffel(gs, X2)
gsi = gs.inv()
dPhi = [0, Phi.diff(x)]
Hess = sp.Matrix(2, 2, lambda a, b: sp.diff(dPhi[b], X2[a]) - sum(Gs[d][a][b] * dPhi[d] for d in range(2)))
box = sum(gsi[a, a] * Hess[a, a] for a in range(2))
Af = hb / (96 * sp.pi) * (f * f.diff(x, 2) - f.diff(x) ** 2 / 2) + hb * ks ** 2 / (48 * sp.pi)
Bf = hb / (96 * sp.pi) * f * f.diff(x, 2)
Ts = sp.diag(2 * Af + 2 * Bf, (2 * Af - 2 * Bf) / f ** 2)
E = sp.Matrix(2, 2, lambda a, b: Hess[a, b] - gs[a, b] * box + gs[a, b] * V(Phi) / 2 + Gn * Ts[a, b])
Euu = (E[0, 0] + f ** 2 * E[1, 1]) / 4
Euv = (E[0, 0] - f ** 2 * E[1, 1]) / 4
check("QS05 uu equation: f^2 Phi''/4 + G T_uu", Euu - (f ** 2 * Phi.diff(x, 2) / 4 + Gn * Af))
check("QS05 uv equation: (f/4)[(f Phi')' - V] + G T_uv",
      Euv - (f / 4 * ((f * Phi.diff(x)).diff(x) - V(Phi)) + Gn * Bf))
# first order in lambda = G hbar/(24 pi): Phi = x + lam p, f = F + lam q, V = F'
p = sp.Function('p')(x)
Nn = F * F.diff(x, 2) - F.diff(x) ** 2 / 2 + 2 * ks ** 2
p2 = -Nn / F ** 2                                            # p'' from the uu equation
q1 = F.diff(x, 2) * (p - 1) - (F * p.diff(x)).diff(x)        # q' from the uv equation
resid = q1.diff(x) - F.diff(x, 3) * p                        # must vanish: q'' = V''(x) p
resid = resid.subs(p.diff(x, 3), p2.diff(x)).subs(p.diff(x, 2), p2)
check("QS05 first-order compatibility (Bianchi) for every kappa_s", resid)

# native first-order dilaton: p'' = -S,  S = 2c (y^2+2hy+c)/D^2 at kappa_s = 2h
S = (Fn * F2 - F1 ** 2 / 2 + 8 * h ** 2) / Fn ** 2
check("QS05 native source S", S - 2 * c * (y ** 2 + 2 * h * y + c) / D ** 2)
p1 = 4 * (c + h * y) / sD + 2 * sp.sqrt(c) * sp.asec(y / sp.sqrt(c))
check("QS05 closed first integral p' (up to a constant)", dx(p1) + S)
check("QS05 p' at the horizon", p1.subs(y, h) - (8 * (c + h ** 2) + 2 * sp.sqrt(c) * sp.asec(h / sp.sqrt(c))))
truth("QS05 p' at infinity", sp.simplify(sp.limit(p1, y, sp.oo) - (4 * h + sp.pi * sp.sqrt(c))) == 0)
truth("QS05 logarithmic tail coefficient 2c",
      sp.simplify(sp.limit(S * y ** 2, y, sp.oo) - 2 * c) == 0)
# Boulware (kappa_s = 0) source has a double pole with coefficient -1/2 at the horizon
SB = (Fn * F2 - F1 ** 2 / 2) / Fn ** 2
truth("QS05 static vacuum: F^2 * source -> -8h^2 at the horizon (double pole)",
      sp.simplify(sp.limit(SB * Fn ** 2, y, h) + 8 * h ** 2) == 0)

# ---------------------------------------------------------------- QS-09
# Mass family of the HO-04 realization: f = F - m, Phi = x, horizon at y_H = h + m/2.
yH = sp.symbols('y_H', positive=True)
DH = yH ** 2 - c
xclosed = sp.sqrt(D) - sp.sqrt(c) * sp.asec(y / sp.sqrt(c))          # antiderivative of sqrt(D)/y
check("QS09 x(y) antiderivative", sp.diff(xclosed, y) - sD / y)
kapH = (F1 / 2).subs(y, yH)                                           # surface gravity of f = F - m
check("QS09 kappa_H^2 - kappa_inf^2 = c/D_H", kapH ** 2 - 1 - c / DH)
check("QS09 native point D_H = 1/4 gives 4c", (c / DH).subs(yH, h) - 4 * c)
Temp = kapH / (2 * sp.pi)
Sent = 2 * sp.pi * xclosed.subs(y, yH) / Gn                           # 2 pi Phi_H / G up to a constant
Mass = 2 * (yH - h) / (2 * Gn)                                        # M = m/(2G), m = 2(y_H - h)
check("QS09 first law dM = T dS", sp.diff(Mass, yH) - Temp * sp.diff(Sent, yH))
check("QS09 dT/dy_H = -c/(2 pi D_H^(3/2))", sp.diff(Temp, yH) + c / (2 * sp.pi * DH ** sp.Rational(3, 2)))
fm = Fn - 2 * (yH - h)
Tm = hb / (96 * sp.pi) * (fm * F2 - F1 ** 2 / 2) + hb * kapH ** 2 / (48 * sp.pi)
check("QS09 regular flux of the family vanishes at its horizon", Tm.subs(y, yH))
check("QS09 ... to second order", dx(Tm).subs(y, yH))
truth("QS09 asymptotic flux of the family = hbar c/(48 pi D_H)",
      sp.simplify(sp.limit(Tm, y, sp.oo) - hb * c / (48 * sp.pi * DH)) == 0)

# ---------------------------------------------------------------- QS-06 exact rational spot values
spot = {}
for rr in (2, 3, 5):
    cc, hh = sp.Integer(rr * (rr - 1)), sp.Rational(2 * rr - 1, 2)
    row = {}
    for yy in (hh, hh + 1, 3 * hh, sp.Integer(100)):
        val = (closed / hb * 48 * sp.pi).subs({r: rr, y: yy})
        valB = ((Tuu(0)) / hb * 48 * sp.pi).subs({r: rr, y: yy})
        truth(f"QS06 regular flux nonnegative r={rr} y={yy}", sp.simplify(val) >= 0)
        row[str(yy)] = {"48pi_Tuu_regular_over_hbar": str(sp.nsimplify(sp.simplify(val))),
                        "48pi_Tuu_static_vacuum_over_hbar": str(sp.nsimplify(sp.simplify(valB)))}
    row["asymptotic_48pi_Tuu_regular_over_hbar"] = str(4 * cc)
    row["g_horizon"] = str(sp.nsimplify(gfun.subs({r: rr, y: hh})))
    row["eps_horizon_lower_bound_over_hbar_kappa"] = str(sp.nsimplify(
        (cc * gfun.subs({r: rr, y: hh}) * (16 * cc * hh ** 2 + 2)) ))  # divide by 24 pi^2
    spot[f"r={rr}"] = row

print(json.dumps({
    "packet": "principia_caloris",
    "sympy": sp.__version__,
    "checks_passed": len(CHECKS),
    "checks": CHECKS,
    "spot_values": spot,
    "scope": {
        "field": "one real massless conformally coupled scalar on the 2D native base",
        "four_dimensional_statement": "s-wave anomaly approximation only",
        "pi_normality_claimed": False,
        "quantum_gravity_claimed": False,
        "general_ER_EPR_claimed": False,
    },
}, indent=2, sort_keys=True))

#!/usr/bin/env python3
"""XP probe for the PONTIS gravitational-flywheel track (delayed reservoir / return mechanism).

Sections (every number printed or stored is produced by this script; nothing is typed in by hand):
  S1  symbolic: radial reduction of the KG equation, the native potential V_l, strict monotonicity,
      asymptotics, tortoise inequalities, Pruefer equation, Wronskian/dwell identity, m-function delay.
  S2  method A (Pruefer angle + variational eta, adaptive DOP853 in the tortoise coordinate s):
      calibration on the exactly solvable exponential wall V = lam^2 e^{2s}.
  S3  native PONTIS delta_l, tau_l grid, zero-energy intercept s_*, low-frequency law tau(0+) = 2 s_*.
  S4  turning-point bounds on delta (theorem XP-05a), band-averaged delay bounds, pointwise lower
      bound on tau (theorem XP-05b) with explicit constants, WKB comparison.
  S5  high-frequency table tau - 2 log(2k/lam) (conjecture XP-C1), tolerance-convergence check.
  S6  massless control: threshold cusp tau ~ a w_th / kappa', leak 1-|R|^2 ~ 2 a nu (theorem XP-03b).
  S7  method C: finite-difference time-domain packet return on the native potential, compared with
      the packet return-delay law <v>_g = <u>_f + <tau>_w and the dispersion identity (XP-04).
  S8  KMS / FDR: coth floor inequalities, oscillator flywheel floor and inertia bound (XP-08).
  S9  exact controls in rational arithmetic / sympy (XP-10, XP-11): all-pass echo series,
      DC SNR invariance, averaging floor, beat (difference-frequency) stress noise, rectification,
      displaced-thermal energy noise (Fock check), state whitening versus energy-noise whitening.
  S10 preserved failed attempt F2 (start point too close to the turning point).
  S11 (revision 2, audit response) incident-return interference at a free-region point probe: native
      Var with R, with -R, mirror closed form; single-channel SNR invariance; spatial mean = 2 (XP-13).
  S12 (revision 2) lossy passive two-port at the reference temperature, exact rationals and a two-mode
      Gaussian beamsplitter: thermal invariance, excess contraction/export, SNR monotonicity (XP-12).
  S13 (revision 2) explicit M^{-2/3} rate for the asymptotic sharpness of the inertia bound (XP-08(iii)).
  S14 (revision 2, audit-1 B1) spectral separation: a low-pass with H(0)=1 raises the total-record SNR
      against non-DC excess, while every all-pass leaves it unchanged (exact rationals).
Writes receipt_python.json next to this file.  Status of floating-point results: NUMERICAL.
"""
import hashlib
import json
import math
import pathlib
import platform
import sys
import time
from fractions import Fraction as Fr

import mpmath as mp
import numpy as np
import scipy
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import expm

HERE = pathlib.Path(__file__).resolve().parent
T_START = time.time()
mp.mp.dps = 30
CHECKS = []
RES = {}


def _j(v):
    if isinstance(v, (bool, np.bool_)):
        return bool(v)
    if isinstance(v, (int, np.integer)):
        return int(v)
    if isinstance(v, (float, np.floating)):
        return float(v)
    if isinstance(v, (mp.mpf,)):
        return float(v)
    if isinstance(v, Fr):
        return str(v)
    if isinstance(v, (list, tuple)):
        return [_j(x) for x in v]
    if isinstance(v, dict):
        return {str(k): _j(x) for k, x in v.items()}
    if isinstance(v, (sp.Basic,)):
        return str(v)
    return v


def check(name, ok, **detail):
    rec = {'name': name, 'pass': bool(ok)}
    rec.update({k: _j(v) for k, v in detail.items()})
    CHECKS.append(rec)
    print(('PASS ' if ok else 'FAIL ') + name + '  ' + json.dumps(rec)[:400], flush=True)


def section(t):
    print('\n' + '=' * 100 + '\n' + t + '\n' + '=' * 100, flush=True)


# ============================================================================================
section('S1 symbolic')
# (a) radial reduction for g = -F dt^2 + dx^2/F + R^2 dOmega^2, Phi = psi(t,x)/R(x) * Y_lm
tt, xx = sp.symbols('t x', real=True)
muS, LS = sp.symbols('mu L', positive=True)  # L = l(l+1)
Ff = sp.Function('F')(xx)
Rf = sp.Function('R')(xx)
psif = sp.Function('psi')(tt, xx)
Phi = psif / Rf
box = -sp.diff(Phi, tt, 2) / Ff + sp.diff(Rf**2 * Ff * sp.diff(Phi, xx), xx) / Rf**2 - LS * Phi / Rf**2
lhs = sp.expand(Ff * Rf * (box - muS**2 * Phi))
Ds = lambda e: Ff * sp.diff(e, xx)  # d/ds with ds = dx/F
Vgen = Ff * (muS**2 + LS / Rf**2) + Ds(Ds(Rf)) / Rf
rhs = sp.expand(-sp.diff(psif, tt, 2) + Ds(Ds(psif)) - Vgen * psif)
red_ok = sp.simplify(lhs - rhs) == 0
check('S1a radial reduction F(Box-mu^2)(psi/R)Y = (1/R)(-psi_tt+psi_ss-V psi)', red_ok)

# (b) native potential from F=2(y-h), R^2=beta y, dx/dy=sqrt(y^2-C)/y, C=h^2-1/4
y, h, w, beta, t_ = sp.symbols('y h w beta t', positive=True)
C = h**2 - sp.Rational(1, 4)
D = y**2 - C
dyds = 2 * (y - h) * y / sp.sqrt(D)  # = F dy/dx
dS = lambda e: dyds * sp.diff(e, y)
Rn = sp.sqrt(beta * y)
Fn = 2 * (y - h)
V_derived = Fn * (muS**2 + LS / Rn**2) + dS(dS(Rn)) / Rn
V_claim = 2 * (y - h) * (muS**2 + LS / (beta * y)) + (y - h)**2 / D + 2 * y * (y - h) * (h * y - C) / D**2
v_ok = sp.simplify(V_derived - V_claim) == 0
check('S1b native V_l(y) = 2(y-h)[mu^2+L/(beta y)] + (y-h)^2/D + 2y(y-h)(hy-C)/D^2', v_ok)

# (c) strict monotonicity: d/dy of the l=0, mu=0 part Vb, with y = h + w and h = 3/2 + t
Vb = (y - h)**2 / D + 2 * y * (y - h) * (h * y - C) / D**2
dVb = sp.together(sp.diff(Vb, y).subs(y, h + w))
num, den = sp.fraction(sp.factor(dVb))
num_poly = sp.Poly(sp.expand(num.subs(h, sp.Rational(3, 2) + t_)), w, t_)
coeffs = num_poly.coeffs()
den_s = sp.factor(den)
den_poly = sp.Poly(sp.expand(den.subs(h, sp.Rational(3, 2) + t_)), w, t_)
mono_ok = all(c > 0 for c in coeffs) and len(coeffs) > 0 and all(c > 0 for c in den_poly.coeffs())
check('S1c dVb/dy numerator has only positive coefficients in (w=y-h, t=h-3/2)', mono_ok,
      numerator=str(sp.factor(num)), denominator=str(den_s), n_coeffs=len(coeffs))
dVa = sp.simplify(sp.diff(2 * (y - h) * (muS**2 + LS / (beta * y)), y))
check('S1c dVa/dy = 2 mu^2 + 2 L h/(beta y^2) >= 0', sp.simplify(dVa - (2 * muS**2 + 2 * LS * h / (beta * y**2))) == 0,
      dVa=str(dVa))
# asymptotics
ser_h = sp.series(V_claim.subs(y, h + w), w, 0, 3).removeO()
eps = sp.symbols('epsilon', positive=True)
ser_inf = sp.series(Vb.subs(y, 1 / eps), eps, 0, 4).removeO()
check('S1d horizon slope dV/dy(h) = 2mu^2 + 2L/(beta h) + 8h',
      sp.simplify(sp.diff(V_claim, y).subs(y, h) - (2 * muS**2 + 2 * LS / (beta * h) + 8 * h)) == 0,
      series_at_horizon=str(sp.expand(ser_h)))
check('S1d massless l=0 part Vb = 1 - (h^2+C)/y^2 + O(y^-3)',
      sp.simplify(ser_inf.coeff(eps, 0) - 1) == 0 and sp.simplify(ser_inf.coeff(eps, 1)) == 0
      and sp.simplify(ser_inf.coeff(eps, 2) + (h**2 + C)) == 0, series_at_infinity=str(sp.expand(ser_inf)))
# (e) tortoise inequalities: ds/dy < 1/(2(y-h)) (<=> sqrt(D) < y) and ds/dy >= 1/(4h(y-h)) (<=> 4h^2 D - y^2 = (4h^2-1)(y^2-h^2))
ident = sp.simplify(4 * h**2 * D - y**2 - (4 * h**2 - 1) * (y**2 - h**2))
check('S1e 4h^2 D - y^2 = (4h^2-1)(y^2-h^2)  [gives ds/dy >= 1/(4h(y-h)), y - h <= 2h e^{4hs}]', ident == 0)
# Vb <= (8h + 1/(2h))(y-h) via (y-h)^2/D <= (y-h)/(2h) and (h+w)/D <= 4h, (1/4+hw)/D <= 1
Dw = sp.Rational(1, 4) + 2 * h * w + w**2
b1 = sp.expand(Dw - 2 * h * w)                      # >= 0  <=> w^2/D <= w/(2h)
b2 = sp.expand(4 * h * Dw - (h + w))                # >= 0  <=> (h+w)/D <= 4h
b3 = sp.expand(Dw - (sp.Rational(1, 4) + h * w))    # >= 0  <=> (1/4+hw)/D <= 1
b2p = sp.Poly(sp.expand(b2.subs(h, sp.Rational(3, 2) + t_)), w, t_)
check('S1e bounds used for J0: D-2hw=w^2+1/4, 4hD-(h+w) has positive coefficients (h>=3/2), D-(1/4+hw)=hw+w^2',
      sp.simplify(b1 - (w**2 + sp.Rational(1, 4))) == 0 and all(c > 0 for c in b2p.coeffs())
      and sp.simplify(b3 - (h * w + w**2)) == 0)
# (f) Pruefer equation and the Wronskian identity
s_ = sp.symbols('s', real=True)
kS, VS = sp.symbols('k V', positive=True)
rho, th, rp, thp = sp.symbols('rho theta rhop thetap', real=True)
eq1 = sp.Eq(rp * sp.sin(th) / kS + rho * sp.cos(th) * thp / kS, rho * sp.cos(th))
eq2 = sp.Eq(rp * sp.cos(th) - rho * sp.sin(th) * thp, (VS - kS**2) * rho * sp.sin(th) / kS)
solp = sp.solve([eq1, eq2], [rp, thp], dict=True)[0]
pr_ok = sp.simplify(solp[thp] - (kS - VS * sp.sin(th)**2 / kS)) == 0
check('S1f Pruefer: theta\' = k - (V/k) sin^2 theta', pr_ok, rho_prime=str(sp.simplify(solp[rp])))
kk = sp.symbols('kk', positive=True)
rk = sp.Function('rho')(kk)
tk = sp.Function('theta')(kk)
psiP = rk * sp.sin(tk) / kk
dpsiP = rk * sp.cos(tk)
dE = lambda e: sp.diff(e, kk) / (2 * kk)  # d/dE at fixed s, E = k^2
Wr = sp.simplify(psiP * dE(dpsiP) - dpsiP * dE(psiP))
Wr_claim = -rk**2 * sp.diff(tk, kk) / (2 * kk**2) + rk**2 * sp.sin(2 * tk) / (4 * kk**3)
check('S1f W(psi, d_E psi) = -rho^2 eta/(2k^2) + rho^2 sin(2 theta)/(4k^3)  [dwell identity]',
      sp.simplify(sp.expand_trig(Wr - Wr_claim)) == 0)
# (g) delay from a Herglotz m-function: delta = 2 w a + pi + 2 arg(i w - m(w^2)),  dm/dw = 2 w m_E
om, aa = sp.symbols('omega a', real=True)
mf = sp.Function('m')(om)
mE, mm = sp.symbols('m_E mm', real=True)
tau_m = sp.diff(2 * om * aa + 2 * sp.atan2(om, -mf), om)
tau_m2 = sp.simplify(tau_m.subs(sp.Derivative(mf, om), 2 * om * mE).subs(mf, mm))
claim_m = 2 * aa + (4 * om**2 * mE - 2 * mm) / (om**2 + mm**2)
check('S1g reservoir delay tau = 2a + (4 w^2 m_E - 2m)/(w^2+m^2)', sp.simplify(tau_m2 - claim_m) == 0,
      derived=str(tau_m2))
RES['symbolic'] = {'monotone_numerator': str(sp.factor(num)), 'monotone_denominator': str(den_s),
                   'V_series_horizon': str(sp.expand(ser_h)), 'Vb_series_infinity': str(sp.expand(ser_inf))}


# ============================================================================================
class Geo:
    """Native PONTIS exterior (PO-07): C=d(d-1), h=d-1/2, F=2(y-h), R^2=beta y, beta=1/(16Ch^2+3)."""

    def __init__(self, d, mu, l):
        self.d, self.mu, self.l = d, float(mu), l
        self.h = d - 0.5
        self.C = float(d * (d - 1))
        self.sC = math.sqrt(self.C)
        self.beta = 1.0 / (16 * self.C * self.h**2 + 3)
        hm = mp.mpf(d) - mp.mpf(1) / 2
        Cm = mp.mpf(d * (d - 1))
        sCm = mp.sqrt(Cm)
        self.mh, self.mC = hm, Cm
        self.Ka_mp = mp.acosh(hm / sCm) / 2 + sCm * mp.acos(sCm / hm) / (2 * hm) + mp.log(4 * hm) / (4 * hm)
        Linf = mp.log(2 / sCm) / 2 + sCm * mp.pi / (4 * hm) - mp.log(hm + mp.mpf(1) / 2) / (4 * hm) - self.Ka_mp
        self.Linf = Linf
        self.ap = float(mp.e**(-2 * Linf))
        self.lam = self.mu * math.sqrt(2 * self.ap)
        self.cinf = 1 + 2 * l * (l + 1) / self.beta
        self.cm = 2 * self.mu**2 + 2 * l * (l + 1) / (self.beta * self.h) + 8 * self.h
        self.Ka = float(self.Ka_mp)
        self.J0 = 4 * self.h + 1 / (4 * self.h) + l * (l + 1) / (self.beta * self.h)

    # scalar float versions (w = log(y-h))
    def V(self, w):
        e = math.exp(w)
        yv = self.h + e
        Dv = 0.25 + 2 * self.h * e + e * e
        return 2 * e * (self.mu**2 + self.l * (self.l + 1) / (self.beta * yv)) + e * e / Dv + 2 * yv * e * (0.25 + self.h * e) / (Dv * Dv)

    def Vb_only(self, w):  # V minus the mass term
        e = math.exp(w)
        yv = self.h + e
        Dv = 0.25 + 2 * self.h * e + e * e
        return 2 * e * (self.l * (self.l + 1) / (self.beta * yv)) + e * e / Dv + 2 * yv * e * (0.25 + self.h * e) / (Dv * Dv)

    def dwds(self, w):
        e = math.exp(w)
        return 2 * (self.h + e) / math.sqrt(0.25 + 2 * self.h * e + e * e)

    # numpy versions
    def V_np(self, wv):
        e = np.exp(wv)
        yv = self.h + e
        Dv = 0.25 + 2 * self.h * e + e * e
        return 2 * e * (self.mu**2 + self.l * (self.l + 1) / (self.beta * yv)) + e * e / Dv + 2 * yv * e * (0.25 + self.h * e) / (Dv * Dv)

    def dsdw_np(self, wv):
        e = np.exp(wv)
        return np.sqrt(0.25 + 2 * self.h * e + e * e) / (2 * (self.h + e))

    def s_np(self, wv):
        hh, sC = self.h, self.sC
        e = np.exp(wv)
        yv = hh + e
        sq = np.sqrt(0.25 + 2 * hh * e + e * e)
        return (hh * np.arccosh(yv / sC) + sC * np.arccos(sC / yv) - 0.5 * (np.log(0.25 + hh * e + sq / 2) - wv)) / (2 * hh) - self.Ka

    # mpmath versions
    def V_mp(self, wv):
        e = mp.e**wv
        hh = self.mh
        yv = hh + e
        Dv = mp.mpf(1) / 4 + 2 * hh * e + e * e
        return 2 * e * (mp.mpf(self.mu)**2 + self.l * (self.l + 1) / (mp.mpf(self.beta) * yv)) + e * e / Dv + 2 * yv * e * (mp.mpf(1) / 4 + hh * e) / (Dv * Dv)

    def dsdw_mp(self, wv):
        e = mp.e**wv
        return mp.sqrt(mp.mpf(1) / 4 + 2 * self.mh * e + e * e) / (2 * (self.mh + e))

    def s_mp(self, wv):
        hh, Cm = self.mh, self.mC
        sC = mp.sqrt(Cm)
        wv = mp.mpf(wv)
        e = mp.e**wv
        yv = hh + e
        sq = mp.sqrt(mp.mpf(1) / 4 + 2 * hh * e + e * e)
        return (hh * mp.acosh(yv / sC) + sC * mp.acos(sC / yv) - (mp.log(mp.mpf(1) / 4 + hh * e + sq / 2) - wv) / 2) / (2 * hh) - self.Ka_mp

    def w_for_V(self, Vt):
        lo, hi = -400.0, 60.0
        for _ in range(300):
            m = 0.5 * (lo + hi)
            if self.V(m) < Vt:
                lo = m
            else:
                hi = m
        return 0.5 * (lo + hi)

    def w_of_s(self, s):
        s = np.asarray(s, float)
        wv = np.where(s < 0, 4 * self.h * s + math.log(2 * self.h), 2 * s + math.log(self.ap))
        for _ in range(200):
            f = self.s_np(wv) - s
            wn = wv - f / self.dsdw_np(wv)
            if np.max(np.abs(wn - wv)) < 1e-14:
                wv = wn
                break
            wv = wn
        return wv


def sL_of(G, VL=1e-20):
    return math.log(VL / (G.cm * 2 * G.h)) / (4 * G.h)


def solveA(G, k, rtol=1e-12, Q2=2500.0, VL=1e-20, kfac=4.0):
    """Method A: Pruefer angle theta and eta = d theta/dk integrated from the deep forbidden region
    (V = kfac*k^2+Q2, kfac=4 retained; kfac=1 is the preserved failed attempt F2) to the free region
    (V ~ VL); returns delta (branch delta(0+)=pi) and tau."""
    wR = G.w_for_V(kfac * k * k + Q2)
    sR = float(G.s_mp(wR))
    sL = sL_of(G, VL)
    q = math.sqrt(G.V(wR) - k * k)
    kk2 = k * k

    def rhs(s, Y):
        th_, eta, wv = Y
        Vv = G.V(wv)
        s2 = math.sin(th_)**2
        return [k - (Vv / k) * s2, 1 + (Vv / kk2) * s2 - (Vv / k) * math.sin(2 * th_) * eta, G.dwds(wv)]

    sol = solve_ivp(rhs, (sR, sL), [-math.atan(k / q), -1 / q, wR], method='DOP853', rtol=rtol, atol=rtol * 0.1)
    assert sol.success
    th_, eta, wv = sol.y[:, -1]
    geo = (math.exp(wv) - 2 * G.h * math.exp(4 * G.h * sL)) / (2 * G.h * math.exp(4 * G.h * sL))
    return math.pi - 2 * (th_ - k * sL), 2 * sL - 2 * eta, geo


def sstarA(G, Q2=2500.0, VL=1e-20):
    wR = G.w_for_V(Q2)
    sR = float(G.s_mp(wR))
    sL = sL_of(G, VL)

    def rhs(s, Y):
        p, dp, wv = Y
        return [dp, G.V(wv) * p, G.dwds(wv)]

    sol = solve_ivp(rhs, (sR, sL), [1.0, -math.sqrt(G.V(wR)), wR], method='DOP853', rtol=1e-12, atol=1e-14)
    p, dp, wv = sol.y[:, -1]
    return sL - p / dp


# ============================================================================================
section('S2 method A calibration on the exponential wall V = lam^2 e^{2s}')
calib = []
lam0 = 1.0
for k in [0.05, 0.3, 1.0, 3.0, 10.0, 30.0]:
    sR = math.log(math.sqrt(4 * k * k + 2500) / lam0)
    sLc = -25.0
    q = math.sqrt(lam0**2 * math.exp(2 * sR) - k * k)

    def rhs_e(s, Y, k=k):
        th_, eta = Y
        Vv = lam0**2 * math.exp(2 * s)
        s2 = math.sin(th_)**2
        return [k - (Vv / k) * s2, 1 + (Vv / (k * k)) * s2 - (Vv / k) * math.sin(2 * th_) * eta]

    sol = solve_ivp(rhs_e, (sR, sLc), [-math.atan(k / q), -1 / q], method='DOP853', rtol=1e-12, atol=1e-13)
    th_, eta = sol.y[:, -1]
    dA = math.pi - 2 * (th_ - k * sLc)
    tA = 2 * sLc - 2 * eta
    dex = float(2 * mp.im(mp.loggamma(1j * k)) - 2 * k * mp.log(lam0 / 2))
    tex = float(2 * mp.re(mp.digamma(1j * k)) - 2 * mp.log(lam0 / 2))
    calib.append({'k': k, 'delta': dA, 'delta_exact_principal': dex, 'winding': (dA - dex) / (2 * math.pi),
                  'tau': tA, 'tau_exact': tex, 'tau_err': tA - tex})
    print(f'k={k:6.2f} delta={dA:.12f} exact(principal)={dex:.12f} winding={(dA - dex) / (2 * math.pi):.12f} tau={tA:.12f} exact={tex:.12f}')
werr = max(abs(c['winding'] - 1) for c in calib)
terr = max(abs(c['tau_err']) for c in calib)
check('S2 method A exp-wall: delta = exact + 2pi (branch delta(0+)=pi), |tau err| small', werr < 1e-9 and terr < 1e-8,
      max_winding_dev=werr, max_tau_err=terr)
RES['calibration_A'] = calib


# ============================================================================================
section('S3 native grid (method A)')
KGRID = [0.01, 0.05, 0.2, 0.5, 1, 2, 5, 10, 20, 40]
native = []
GEOS = {}
for d in [2, 3, 5]:
    for mu in [0.3, 1.0]:
        for l in [0, 1]:
            G = Geo(d, mu, l)
            GEOS[(d, mu, l)] = G
            ss = sstarA(G)
            rows = []
            for k in KGRID:
                dl, ta, ge = solveA(G, k)
                rows.append({'k': k, 'delta': dl, 'tau': ta, 'geo_err': ge})
            native.append({'d': d, 'mu': mu, 'l': l, 'beta': G.beta, 'cinf': G.cinf, 'a_plus': G.ap, 'lam': G.lam,
                           'sstar': ss, 'rows': rows})
            print(f'd={d} mu={mu} l={l} a+={G.ap:.10f} lam={G.lam:.10f} cinf={G.cinf:.1f} s*={ss:.10f}')
            for r in rows:
                print(f"   k={r['k']:7.3f} delta={r['delta']:16.10f} tau={r['tau']:14.10f} geo={r['geo_err']:.1e}")
RES['native_A'] = native
geomax = max(abs(r['geo_err']) for b in native for r in b['rows'])
check('S3 tortoise closed form vs integrated geometry ODE (relative mismatch at s_L)', geomax < 1e-10, max_rel=geomax)
# low-frequency law: tau(0+) = 2 s_*, delta = pi + 2 s_* k + O(k^3)
lf = []
for b in native:
    r1 = b['rows'][0]
    r2 = b['rows'][1]
    c3_1 = (r1['delta'] - math.pi - 2 * b['sstar'] * r1['k']) / r1['k']**3
    c3_2 = (r2['delta'] - math.pi - 2 * b['sstar'] * r2['k']) / r2['k']**3
    lf.append({'d': b['d'], 'mu': b['mu'], 'l': b['l'], 'tau(0.01)-2s*': r1['tau'] - 2 * b['sstar'],
               'c3(k=0.01)': c3_1, 'c3(k=0.05)': c3_2})
lf_ok = all(abs(x['tau(0.01)-2s*']) < 1e-3 and abs(x['c3(k=0.01)'] - x['c3(k=0.05)']) < 0.05 * max(1.0, abs(x['c3(k=0.01)'])) for x in lf)
check('S3 low-frequency law tau(0+)=2s_*, (delta-pi-2s_*k)/k^3 ~ const', lf_ok, rows=lf)
RES['low_frequency'] = lf


# ============================================================================================
section('S4 turning-point bounds, band averages, pointwise lower bound, WKB delay')


def turning(G, k):
    wt = G.w_for_V(k * k)
    st = G.s_mp(wt)
    It = mp.quad(lambda wv: G.V_mp(wv) * G.dsdw_mp(wv), [-400, -60, -20, min(wt, 0) - 1 if wt > -19 else wt, wt]) if wt > -19 else \
        mp.quad(lambda wv: G.V_mp(wv) * G.dsdw_mp(wv), [-400, wt])
    return float(st), float(It), wt


def int_V_to(G, wb):
    pts = [-400, -60, -20]
    pts = [p for p in pts if p < wb] + [wb]
    return float(mp.quad(lambda wv: G.V_mp(wv) * G.dsdw_mp(wv), pts))


tp_rows = []
DELTA_CACHE = {}
for b in native:
    G = GEOS[(b['d'], b['mu'], b['l'])]
    for r in b['rows']:
        k = r['k']
        st, It, wt = turning(G, k)
        lo = math.pi + 2 * k * st - 2 * It / k
        hi = 2 * math.pi + 2 * k * st
        tp_rows.append({'d': b['d'], 'mu': b['mu'], 'l': b['l'], 'k': k, 'lower': lo, 'delta': r['delta'], 'upper': hi,
                        'ok': lo < r['delta'] < hi})
tp_ok = all(x['ok'] for x in tp_rows)
check('S4 XP-05a turning-point bounds pi+2ks_t-2I_t/k < delta < 2pi+2ks_t on the whole native grid', tp_ok,
      n=len(tp_rows), min_margin_low=min(x['delta'] - x['lower'] for x in tp_rows),
      min_margin_up=min(x['upper'] - x['delta'] for x in tp_rows))
RES['turning_point_bounds'] = tp_rows

# high-frequency set (d=2, all mu,l) shared by band averages, pointwise bound and the conjecture table
HK = [5, 10, 20, 40, 80, 160, 320, 640, 1280]
hf = {}
for mu in [0.3, 1.0]:
    for l in [0, 1]:
        G = GEOS[(2, mu, l)]
        for k in HK:
            t0 = time.time()
            dl, ta, ge = solveA(G, k)
            hf[(mu, l, k)] = (dl, ta)
            print(f'hf mu={mu} l={l} k={k} delta={dl:.10f} tau={ta:.10f} tau-2log(2k/lam)={ta - 2 * math.log(2 * k / G.lam):+.3e} ({time.time() - t0:.1f}s)', flush=True)

band = []
for mu in [0.3, 1.0]:
    for l in [0, 1]:
        G = GEOS[(2, mu, l)]
        for K in HK[:-1]:
            d1, _ = hf[(mu, l, K)]
            d2, _ = hf[(mu, l, 2 * K)]
            avg = (d2 - d1) / K
            st1, It1, _ = turning(G, K)
            st2, It2, _ = turning(G, 2 * K)
            # exact finite-K consequence of XP-05a at K and 2K
            lo_ex = ((math.pi + 2 * (2 * K) * st2 - 2 * It2 / (2 * K)) - (2 * math.pi + 2 * K * st1)) / K
            hi_ex = ((2 * math.pi + 2 * (2 * K) * st2) - (math.pi + 2 * K * st1 - 2 * It1 / K)) / K
            base = 2 * math.log(K / G.lam) + 4 * math.log(2)
            band.append({'mu': mu, 'l': l, 'K': K, 'avg_tau': avg, 'exact_lower': lo_ex, 'exact_upper': hi_ex,
                         'theta': avg - base, 'ok': lo_ex < avg < hi_ex})
band_ok = all(x['ok'] for x in band)
check('S4 band-averaged delay inside the exact XP-05a interval for K=5..640', band_ok,
      thetas=[(x['mu'], x['l'], x['K'], round(x['theta'], 6)) for x in band])
th_large = [x['theta'] for x in band if x['K'] >= 80]
check('S4 asymptotic band constant theta = <tau>_[K,2K] - 2log(K/lam) - 4log2 in (-2,1) for K>=80',
      all(-2 < t < 1 for t in th_large), thetas=th_large, wall_value=6 * math.log(2) - 2 - 4 * math.log(2))
RES['band_average'] = band

pw = []
for mu in [0.3, 1.0]:
    for l in [0, 1]:
        G = GEOS[(2, mu, l)]
        for k in HK:
            if k * k * 0.5 <= G.cinf + 1:
                continue
            ta = hf[(mu, l, k)][1]
            for eta in [0.5, 0.25, 1.0 / k]:
                if k * k * (1 - eta) <= G.cinf:
                    continue
                wb = G.w_for_V(k * k * (1 - eta))
                bpos = float(G.s_mp(wb))
                IV = int_V_to(G, wb)
                rhs_ex = 2 * bpos - 2 * IV / (k * k) - 1 / math.sqrt(k * k - G.V(wb))
                explicit = math.log((k * k * (1 - eta) - G.cinf) / G.lam**2) - (1 - eta) - 2 * (G.J0 + G.cinf * max(bpos, 0)) / (k * k) - 1 / (k * math.sqrt(eta))
                pw.append({'mu': mu, 'l': l, 'k': k, 'eta': eta, 'tau': ta, 'bound_exact': rhs_ex, 'bound_explicit': explicit,
                           'tau-2log(k/lam)': ta - 2 * math.log(k / G.lam), 'ok': ta >= rhs_ex >= explicit})
pw_ok = all(x['ok'] for x in pw)
check('S4 XP-05b pointwise lower bound tau >= 2b - (2/k^2)int V - 1/sqrt(k^2-V(b)) >= explicit-constant form', pw_ok,
      n=len(pw), min_gap=min(x['tau'] - x['bound_exact'] for x in pw))
RES['pointwise_lower_bound'] = pw
# J0 and tortoise inequalities used in the proof, checked on the actual geometries
j0rows = []
for key, G in GEOS.items():
    w0 = float(mp.findroot(lambda wv: G.s_mp(wv), 0.0))
    lhsJ = float(mp.quad(lambda wv: (G.V_mp(wv) - 2 * mp.mpf(G.mu)**2 * mp.e**wv) * G.dsdw_mp(wv), [-400, -60, -20, w0]))
    ws = np.linspace(-30, 25, 2001)
    sv = G.s_np(ws)
    ineq_lo = np.all(2 * sv >= np.log(np.exp(ws) / G.ap) - 1e-12)
    ineq_hz = np.all(np.exp(ws) <= 2 * G.h * np.exp(4 * G.h * sv) * (1 + 1e-12))
    j0rows.append({'geo': key, 'int_{-inf}^0 (V - mass term) ds': lhsJ, 'J0_bound': G.J0, 'ok': lhsJ <= G.J0 and ineq_lo and ineq_hz})
check('S4 proof ingredients: int_{-inf}^0 (V-2mu^2(y-h)) ds <= J0, 2s >= log((y-h)/a+), y-h <= 2h e^{4hs}',
      all(x['ok'] for x in j0rows), rows=j0rows)


def tau_wkb(G, k):
    """WKB delay 2 s_t + 2 int_{-inf}^{s_t} (k/sqrt(k^2-V) - 1) ds; endpoint singularity removed by w = w_t - u^2."""
    kk_ = mp.mpf(k)
    wt = mp.findroot(lambda wv: G.V_mp(wv) - kk_**2, mp.mpf(G.w_for_V(k * k)))
    st = G.s_mp(wt)
    Vp = mp.diff(G.V_mp, wt)

    def f(wv):
        return (kk_ / mp.sqrt(kk_**2 - G.V_mp(wv)) - 1) * G.dsdw_mp(wv)

    def g(u):
        wv = wt - u * u
        gap = kk_**2 - G.V_mp(wv)
        if gap <= 0:
            return 2 * kk_ * G.dsdw_mp(wt) / mp.sqrt(Vp)
        return 2 * u * (kk_ / mp.sqrt(gap) - 1) * G.dsdw_mp(wv)

    pts = [p for p in [-400, -60, -20] if p < wt - 1] + [wt - 1]
    total = mp.quad(f, pts) + mp.quad(g, [0, 1])
    return float(2 * st + 2 * mp.re(total))


wkb = []
for mu in [0.3, 1.0]:
    for l in [0, 1]:
        G = GEOS[(2, mu, l)]
        for k in [40, 160, 640]:
            tw = tau_wkb(G, k)
            wkb.append({'mu': mu, 'l': l, 'k': k, 'tau': hf[(mu, l, k)][1], 'tau_wkb': tw, 'diff': hf[(mu, l, k)][1] - tw,
                        'k2_times_diff': k * k * (hf[(mu, l, k)][1] - tw),
                        'wkb-2log(2k/lam)': tw - 2 * math.log(2 * k / G.lam)})
            print(f'WKB mu={mu} l={l} k={k} tau={hf[(mu, l, k)][1]:.8f} tau_wkb={tw:.8f}')
RES['wkb'] = wkb


# ============================================================================================
section('S5 high-frequency conjecture table and tolerance convergence')
hft = []
for mu in [0.3, 1.0]:
    for l in [0, 1]:
        G = GEOS[(2, mu, l)]
        for k in HK:
            dl, ta = hf[(mu, l, k)]
            wall = float(2 * mp.re(mp.digamma(1j * k)) - 2 * mp.log(G.lam / 2))
            hft.append({'d': 2, 'mu': mu, 'l': l, 'k': k, 'tau': ta, 'resid_log': ta - 2 * math.log(2 * k / G.lam), 'resid_wall': ta - wall})
for d in [3, 5]:
    for mu in [0.3, 1.0]:
        G = GEOS[(d, mu, 0)]
        for k in [40, 160]:
            dl, ta, ge = solveA(G, k)
            hft.append({'d': d, 'mu': mu, 'l': 0, 'k': k, 'tau': ta, 'resid_log': ta - 2 * math.log(2 * k / G.lam), 'resid_wall': None})
for x in hft:
    print(f"d={x['d']} mu={x['mu']} l={x['l']} k={x['k']:5d} tau={x['tau']:.10f} tau-2log(2k/lam)={x['resid_log']:+.4e}")
RES['high_frequency'] = hft
expo = []
for mu in [0.3, 1.0]:
    for l in [0, 1]:
        r320 = [x for x in hft if x['d'] == 2 and x['mu'] == mu and x['l'] == l and x['k'] == 320][0]['resid_log']
        r1280 = [x for x in hft if x['d'] == 2 and x['mu'] == mu and x['l'] == l and x['k'] == 1280][0]['resid_log']
        expo.append({'mu': mu, 'l': l, 'resid_320': r320, 'resid_1280': r1280, 'decay_exponent': math.log(abs(r320 / r1280)) / math.log(4)})
check('S5 conjecture XP-C1 evidence: |tau-2log(2k/lam)| decreasing, <2e-3 at k=1280 (all four d=2 configs)',
      all(abs(e['resid_1280']) < 2e-3 and abs(e['resid_1280']) < abs(e['resid_320']) for e in expo), rows=expo)
conv = []
for mu in [0.3, 1.0]:
    for l in [0, 1]:
        G = GEOS[(2, mu, l)]
        for k in [640, 1280]:
            dl10, ta10, _ = solveA(G, k, rtol=1e-10)
            conv.append({'mu': mu, 'l': l, 'k': k, 'd_delta': dl10 - hf[(mu, l, k)][0], 'd_tau': ta10 - hf[(mu, l, k)][1]})
check('S5 rtol 1e-10 vs 1e-12 agreement at k=640,1280', all(abs(c['d_tau']) < 1e-5 and abs(c['d_delta']) < 1e-5 for c in conv), rows=conv)
RES['tolerance_convergence'] = conv


# ============================================================================================
section('S6 massless threshold control')


def threshold_scan(d, l, nu2s, s1=18.0):
    G = Geo(d, 0.0, l)
    cinf = G.cinf
    wth = math.sqrt(cinf)
    w1 = float(G.w_of_s(np.array([s1]))[0])
    V1 = G.V(w1)
    sL = sL_of(G)
    below, above = [], []
    for nu2 in nu2s:
        k = math.sqrt(cinf - nu2)
        q = math.sqrt(V1 - k * k)

        def rhs(s, Y, k=k):
            th_, eta, wv = Y
            Vv = G.V(wv)
            s2 = math.sin(th_)**2
            return [k - (Vv / k) * s2, 1 + (Vv / (k * k)) * s2 - (Vv / k) * math.sin(2 * th_) * eta, G.dwds(wv)]

        sol = solve_ivp(rhs, (s1, sL), [-math.atan(k / q), -1 / q, w1], method='DOP853', rtol=1e-12, atol=1e-13)
        th_, eta, wv = sol.y[:, -1]
        tau = 2 * sL - 2 * eta
        below.append({'nu2': nu2, 'kappa': math.sqrt(nu2), 'tau': tau, 'tau*kappa': tau * math.sqrt(nu2)})
        k = math.sqrt(cinf + nu2)
        nu = math.sqrt(nu2)

        def rhs2(s, Y, k=k):
            pr, pi_, dr, di, wv = Y
            Vv = G.V(wv)
            return [dr, di, (Vv - k * k) * pr, (Vv - k * k) * pi_, G.dwds(wv)]

        p0 = complex(math.cos(nu * s1), math.sin(nu * s1))
        d0 = 1j * nu * p0
        sol = solve_ivp(rhs2, (s1, sL), [p0.real, p0.imag, d0.real, d0.imag, w1], method='DOP853', rtol=1e-12, atol=1e-14)
        pr, pi_, dr, di, wv = sol.y[:, -1]
        p = pr + 1j * pi_
        dp = dr + 1j * di
        A = (p + dp / (1j * k)) / 2 * np.exp(-1j * k * sL)
        B = (p - dp / (1j * k)) / 2 * np.exp(1j * k * sL)
        R = B / A
        T = 1 / A
        above.append({'nu2': nu2, 'nu': nu, 'absR': abs(R), 'leak/nu': (1 - abs(R)**2) / nu, 'flux_identity_minus_1': abs(R)**2 + (nu / k) * abs(T)**2 - 1})
    xb = np.array([r['kappa'] for r in below[-3:]])
    yb = np.array([r['tau*kappa'] for r in below[-3:]])
    xa = np.array([r['nu'] for r in above[-3:]])
    ya = np.array([r['leak/nu'] for r in above[-3:]])
    Lb = np.polyfit(xb, yb, 2)[-1]
    La = np.polyfit(xa, ya, 2)[-1]
    return {'d': d, 'l': l, 'cinf': cinf, 'w_th': wth, 'V(s1)-cinf': V1 - cinf, 'below': below, 'above': above,
            'lim_tau_kappa': Lb, 'lim_leak_over_nu': La, 'ratio': La / Lb, 'predicted_ratio': 2 / wth,
            'lim_leak_over_nu/(2pi)-1': La / (2 * math.pi) - 1}


NU2 = [1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7]
thr = [threshold_scan(2, 0, NU2), threshold_scan(2, 1, NU2), threshold_scan(3, 0, NU2)]
for T in thr:
    print(f"d={T['d']} l={T['l']} w_th={T['w_th']:.6f} lim tau*kappa={T['lim_tau_kappa']:.8f} lim (1-|R|^2)/nu={T['lim_leak_over_nu']:.8f} ratio={T['ratio']:.8f} predicted 2/w_th={T['predicted_ratio']:.8f}")
    for bb, aa_ in zip(T['below'], T['above']):
        print(f"   nu2={bb['nu2']:.0e} tau*kappa={bb['tau*kappa']:.8f} |R|_above={aa_['absR']:.10f} leak/nu={aa_['leak/nu']:.8f} flux-1={aa_['flux_identity_minus_1']:.1e}")
check('S6 XP-03b threshold reciprocity lim (1-|R|^2)/nu = (2/w_th) lim tau*kappa (d=2 l=0,1; d=3 l=0)',
      all(abs(T['ratio'] / T['predicted_ratio'] - 1) < 2e-3 for T in thr),
      rows=[(T['d'], T['l'], T['ratio'], T['predicted_ratio']) for T in thr])
check('S6 flux identity |R|^2 + (nu/k)|T|^2 = 1 above threshold', all(abs(a['flux_identity_minus_1']) < 1e-9 for T in thr for a in T['above']))
RES['threshold'] = thr


# ============================================================================================
section('S7 method C: FDTD packet return on the native potential (d=2, mu=1, l=0)')
GC = GEOS[(2, 1.0, 0)]
om0, sig, u0, s_c = 4.0, 3.0, 25.0, -45.0
s_min, s_max, t_end, t_gate = -75.0, 5.5, 95.0, 50.0
Fpk = lambda u: np.exp(-(u - u0)**2 / (2 * sig**2)) * np.cos(om0 * (u - u0))


def fdtd(dx, ratio=0.5):
    n = int(round((s_max - s_min) / dx))
    sg = s_min + dx * np.arange(n + 1)
    Vg = GC.V_np(GC.w_of_s(sg))
    dt = ratio * dx
    nst = int(round(t_end / dt))
    a = Fpk(-sg)
    b = Fpk(dt - sg)
    a[0] = a[-1] = b[0] = b[-1] = 0.0
    c = np.zeros_like(b)
    c2 = (dt / dx)**2
    coef = 2.0 - 2.0 * c2 - Vg[1:-1] * dt * dt
    jc = int(round((s_c - s_min) / dx))
    rec = np.empty(nst + 1)
    rec[0], rec[1] = a[jc], b[jc]
    for i in range(1, nst):
        np.multiply(coef, b[1:-1], out=c[1:-1])
        c[1:-1] += c2 * (b[2:] + b[:-2])
        c[1:-1] -= a[1:-1]
        a, b, c = b, c, a
        rec[i + 1] = b[jc]
    tg = dt * np.arange(nst + 1)
    m = tg >= t_gate
    G2 = rec[m]**2
    tm = tg[m]
    E = np.trapezoid(G2, tm)
    cen = np.trapezoid(tm * G2, tm) / E
    var = np.trapezoid((tm - cen)**2 * G2, tm) / E
    return {'dx': dx, 'dt': dt, 'centroid_t': cen, 'var': var, 'energy': E, 'pre_gate_max': float(np.max(np.abs(rec[~m])))}


fd = []
for dx in [0.01, 0.005, 0.0025]:
    t0 = time.time()
    r = fdtd(dx)
    fd.append(r)
    print(f"FDTD dx={dx} centroid={r['centroid_t']:.8f} var={r['var']:.8f} energy={r['energy']:.10f} pre_gate_max={r['pre_gate_max']:.1e} ({time.time() - t0:.1f}s)", flush=True)


def rich(vals):
    r1 = (4 * vals[1] - vals[0]) / 3
    r2 = (4 * vals[2] - vals[1]) / 3
    return (16 * r2 - r1) / 15, abs(r2 - r1)


cen_ex, cen_err = rich([r['centroid_t'] for r in fd])
var_ex, var_err = rich([r['var'] for r in fd])
en_ex, _ = rich([r['energy'] for r in fd])
# prediction from method A
omg = om0 + (np.arange(141) - 70) * (7.0 / sig) / 70
taus = np.array([solveA(GC, float(o))[1] for o in omg])
wts = np.exp(-sig**2 * (omg - om0)**2)


def simpson(f, x):
    hstep = x[1] - x[0]
    return hstep / 3 * (f[0] + f[-1] + 4 * f[1:-1:2].sum() + 2 * f[2:-1:2].sum())


mean_tau = simpson(taus * wts, omg) / simpson(wts, omg)
var_tau = simpson((taus - mean_tau)**2 * wts, omg) / simpson(wts, omg)
ug = np.linspace(u0 - 40, u0 + 40, 400001)
F2 = Fpk(ug)**2
E_in = np.trapezoid(F2, ug)
var_F = np.trapezoid((ug - u0)**2 * F2, ug) / E_in
cen_pred = u0 + mean_tau - s_c
var_pred = var_F + var_tau
RES['fdtd'] = {'runs': fd, 'centroid_extrapolated': cen_ex, 'centroid_richardson_spread': cen_err, 'var_extrapolated': var_ex,
               'energy_extrapolated': en_ex, 'energy_in': E_in, 'mean_tau_w': mean_tau, 'var_tau_w': var_tau, 'var_F': var_F,
               'centroid_pred': cen_pred, 'var_pred': var_pred,
               'params': {'d': 2, 'mu': 1.0, 'l': 0, 'omega0': om0, 'sigma': sig, 'u0': u0, 's_c': s_c, 's_min': s_min, 's_max': s_max}}
print(f'centroid FDTD(extrap)={cen_ex:.8f} predicted u0+<tau>_w-s_c={cen_pred:.8f} diff={cen_ex - cen_pred:.2e}')
print(f'variance FDTD(extrap)={var_ex:.8f} predicted Var_F+Var_w(tau)={var_pred:.8f} diff={var_ex - var_pred:.2e}')
print(f'energy FDTD(extrap)={en_ex:.10f} incident={E_in:.10f}')
check('S7 XP-04 mean-delay law: FDTD centroid = u0 + <tau>_w - s_c', abs(cen_ex - cen_pred) < 1e-3,
      fdtd=cen_ex, predicted=cen_pred, diff=cen_ex - cen_pred, mean_tau=mean_tau)
check('S7 XP-04 dispersion identity: FDTD variance = Var_F + Var_w(tau)', abs(var_ex - var_pred) < 1e-3,
      fdtd=var_ex, predicted=var_pred, diff=var_ex - var_pred, var_tau=var_tau)
check('S7 energy return (|R|=1): returned L2 energy = incident', abs(en_ex / E_in - 1) < 1e-4, ratio=en_ex / E_in)


# ============================================================================================
section('S8 KMS / FDR floors')
# coth(y) - 1/y in [0, min(1, y/3)]
ys = [mp.mpf(10)**e for e in np.linspace(-6, 3, 400)]
cg = [mp.coth(yv) - 1 / yv for yv in ys]
ok_c = all(0 <= c <= min(1, yv / 3) for c, yv in zip(cg, ys))
check('S8 0 <= coth(y)-1/y <= min(1,y/3) on a log grid (proved analytically; numerical spot check)', ok_c)
# classical integrals I0 = pi/(gamma k), I2 = pi/(gamma M) (standard; mpmath check)
ints = []
for (Mv, gv, kv) in [(1, 1, 1), (mp.mpf(3) / 7, mp.mpf(2) / 5, mp.mpf(5) / 3), (10, mp.mpf(1) / 2, 2)]:
    Mv, gv, kv = mp.mpf(Mv), mp.mpf(gv), mp.mpf(kv)
    w0 = mp.sqrt(kv / Mv)
    I0 = 2 * mp.quad(lambda x: 1 / ((kv - Mv * x * x)**2 + gv * gv * x * x), [0, w0 / 2, w0, 2 * w0, mp.inf])
    I2 = 2 * mp.quad(lambda x: x * x / ((kv - Mv * x * x)**2 + gv * gv * x * x), [0, w0 / 2, w0, 2 * w0, mp.inf])
    ints.append({'M': Mv, 'gamma': gv, 'k': kv, 'I0*gamma*k/pi-1': I0 * gv * kv / mp.pi - 1, 'I2*gamma*M/pi-1': I2 * gv * Mv / mp.pi - 1})
check('S8 int dw/|k-Mw^2-i g w|^2 = pi/(g k), int w^2 dw/|.|^2 = pi/(g M)', all(abs(x['I0*gamma*k/pi-1']) < 1e-20 and abs(x['I2*gamma*M/pi-1']) < 1e-20 for x in ints), rows=ints)
# oscillator flywheel in the HHI KMS environment (hbar = k_B = 1), T = T_H(d=2) = h/pi
TH = 1.5 / math.pi
betaH = 1 / TH
osc = []
for Mv in [0.01, 0.1, 1.0, 10.0, 100.0, 1000.0]:
    kv, gv = mp.mpf(1), mp.mpf('0.5')
    Mm = mp.mpf(Mv)
    w0 = mp.sqrt(kv / Mm)
    f = lambda x: mp.coth(betaH * x / 2) * gv * x / ((kv - Mm * x * x)**2 + gv * gv * x * x)
    var = mp.quad(f, [0, w0 / 100, w0 / 10, w0, 10 * w0, 100 * w0, mp.inf]) / mp.pi
    floor = TH / kv
    upper = floor + betaH / (12 * Mm)
    osc.append({'M': Mv, 'Var_h': var, 'floor_T/k': floor, 'upper_T/k+beta/(12M)': upper, 'ok': floor <= var <= upper,
                'excess_over_bound': (var - floor) / (upper - floor)})
    print(f'M={Mv:8.2f} Var(h)={float(var):.10f} floor={float(floor):.10f} upper={float(upper):.10f}')
check('S8 XP-08c oscillator flywheel: T/k <= Var(h) <= T/k + beta hbar^2/(12M) for all M', all(o['ok'] for o in osc), rows=osc)
RES['oscillator_flywheel'] = osc


# ============================================================================================
section('S9 exact controls')
# C1 Gires-Tournois all-pass echo series R(z) = (z - r)/(1 - r z)
r_ = Fr(1, 3)
a0 = -r_
an = lambda n: (1 - r_ * r_) * r_**(n - 1)
geo_inv = 1 / (1 - r_ * r_)
ac = [a0 * a0 + (1 - r_ * r_)**2 * geo_inv] + [a0 * an(m) + (1 - r_ * r_)**2 * r_**m * geo_inv for m in range(1, 11)]
zz, thS = sp.symbols('z theta', real=True)
rS = sp.Rational(1, 3)
Rz = (sp.exp(sp.I * thS) - rS) / (1 - rS * sp.exp(sp.I * thS))
modsq = sp.simplify(sp.expand_complex(Rz * sp.conjugate(Rz)))
window = [sum((an(n)**2 for n in range(1, N + 1)), a0 * a0) for N in range(0, 6)]
window_claim = [1 - (1 - r_ * r_) * r_**(2 * N) for N in range(0, 6)]
check('S9-C1 echo all-pass: impulse autocorrelation = delta exactly, |R|^2=1, transient window variance 1-(1-r^2)r^{2N}',
      ac[0] == 1 and all(x == 0 for x in ac[1:]) and modsq == 1 and window == window_claim,
      autocorr=[str(x) for x in ac], window=[str(x) for x in window])
# C2 DC SNR invariance under FIR filters
m_q, v_q, v_e = Fr(2), Fr(1, 3), Fr(1)
filters = {'lowpass(1/4,1/2,1/4)': [Fr(1, 4), Fr(1, 2), Fr(1, 4)], 'average8': [Fr(1, 8)] * 8, 'delay3': [Fr(0), Fr(0), Fr(0), Fr(1)],
           'sign_flip(R(0)=-1)': [Fr(-1)], 'highpass(1/2,-1/2)': [Fr(1, 2), Fr(-1, 2)]}
c2rows = []
for name, hh in filters.items():
    H0 = sum(hh)
    mean_out = H0 * m_q
    dcvar = H0 * H0 * v_q
    wvar = v_e * sum(x * x for x in hh)
    snr = (mean_out**2 / dcvar) if dcvar != 0 else None
    c2rows.append({'filter': name, 'H(0)': str(H0), 'mean': str(mean_out), 'dc_var': str(dcvar), 'white_var': str(wvar), 'snr_dc': str(snr)})
check('S9-C2 DC SNR (H(0)m)^2/(H(0)^2 v_q) = m^2/v_q = 12 for every filter with H(0)!=0; high-pass kills both',
      all((r['snr_dc'] == '12') if r['H(0)'] != '0' else (r['mean'] == '0' and r['dc_var'] == '0') for r in c2rows), rows=c2rows)
# C3 averaging floor
Tsym, vq, vn, uS = sp.symbols('T v_q v_n u', positive=True)
var_avg = vq + 2 * vn / Tsym**2 * sp.integrate((Tsym - uS) * sp.exp(-uS), (uS, 0, Tsym))
lim_avg = sp.limit(var_avg, Tsym, sp.oo)
check('S9-C3 time-average of q + OU noise: Var = v_q + 2 v_n (T-1+e^{-T})/T^2 -> v_q',
      sp.simplify(var_avg - (vq + 2 * vn * (Tsym - 1 + sp.exp(-Tsym)) / Tsym**2)) == 0 and sp.simplify(lim_avg - vq) == 0,
      var=str(sp.simplify(var_avg)), limit=str(lim_avg))
# C4 beat: field PSD = 1 on |w| in [a,b]; stress (phi^2) PSD = (1/pi)(S*S)(Omega)
aF, bF = Fr(10), Fr(11)
bands = [(-bF, -aF), (aF, bF)]


def inter_len(I, J):
    lo, hi = max(I[0], J[0]), min(I[1], J[1])
    return hi - lo if hi > lo else Fr(0)


def conv_SS(Om):
    tot = Fr(0)
    for I in bands:
        for J in bands:
            tot += inter_len(I, (Om - J[1], Om - J[0]))
    return tot


beat = {str(Om): str(conv_SS(Om)) for Om in [Fr(0), Fr(1, 2), Fr(1), Fr(3, 2), Fr(19), Fr(20), Fr(21), Fr(22), Fr(23)]}
check('S9-C4 beat: field noise only at |w| in [10,11] gives stress noise (1/pi)*2 at Omega=0, support |Omega|<=1 and [20,22]',
      conv_SS(Fr(0)) == 2 and conv_SS(Fr(3, 2)) == 0 and conv_SS(Fr(19)) == 0 and conv_SS(Fr(21)) == 1 and conv_SS(Fr(1, 2)) == Fr(1),
      SS_conv=beat)
# C5 rectification (PV-06 two-ray) and all-pass invariance of the first-order variance
aR, bR = Fr(1, 2), Fr(3, 2)
rect = []
for lamR in [Fr(1, 2), Fr(1), Fr(5, 4)]:
    ETh = -(aR / (1 - aR * lamR / 2) + bR / (1 - bR * lamR / 2)) / 2
    mR = (aR + bR) / 2
    thd = -mR / (1 - mR * lamR / 2)
    rect.append({'lambda': str(lamR), 'E_Theta': str(ETh), 'theta_det': str(thd), 'd': str(ETh - thd), 'neg': (ETh - thd) < 0})
omS = sp.symbols('omega', real=True)
Psd = 2 / (1 + omS**2)
Hap = (1 - sp.I * omS) / (1 + sp.I * omS)
Tl = sp.symbols('T_l', positive=True)
Hlp = 1 / (1 + sp.I * omS * Tl)
v_in = sp.integrate(Psd, (omS, -sp.oo, sp.oo)) / (2 * sp.pi)
v_ap = sp.integrate(sp.simplify(sp.expand_complex(Hap * sp.conjugate(Hap))) * Psd, (omS, -sp.oo, sp.oo)) / (2 * sp.pi)
v_lp = sp.simplify(sp.integrate(sp.simplify(sp.expand_complex(Hlp * sp.conjugate(Hlp))) * Psd, (omS, -sp.oo, sp.oo)) / (2 * sp.pi))
check('S9-C5 rectification: two-ray mean focusing d<0 exact; all-pass keeps Var=1, lossy low-pass gives 1/(1+T)',
      all(r['neg'] for r in rect) and sp.simplify(v_in - 1) == 0 and sp.simplify(v_ap - 1) == 0 and sp.simplify(v_lp - 1 / (1 + Tl)) == 0,
      rows=rect, v_in=str(v_in), v_allpass=str(v_ap), v_lowpass=str(v_lp))
# C6 displaced-thermal single mode: Var(N) = n(n+1) + |alpha|^2(2n+1) (Fock-space check), excess Var(H) >= 2 T E
nb, alpha, cut = 0.4, 0.8 + 0.3j, 160
aop = np.diag(np.sqrt(np.arange(1, cut)), 1)
pth = (1 / (1 + nb)) * (nb / (1 + nb))**np.arange(cut)
rho_th = np.diag(pth)
Dop = expm(alpha * aop.conj().T - np.conj(alpha) * aop)
rho = Dop @ rho_th @ Dop.conj().T
Nop = np.diag(np.arange(cut).astype(float))
mN = np.trace(rho @ Nop).real
vN = np.trace(rho @ Nop @ Nop).real - mN**2
vN_claim = nb * (nb + 1) + abs(alpha)**2 * (2 * nb + 1)
omega_mode = 1.0
T_mode = omega_mode / math.log(1 + 1 / nb)
excess = omega_mode**2 * abs(alpha)**2 * (2 * nb + 1)
E_ex = omega_mode * abs(alpha)**2
check('S9-C6 displaced thermal mode: Var(N) formula (Fock, cutoff 160) and excess Var(H) >= 2 T E',
      abs(vN - vN_claim) < 1e-10 and excess >= 2 * T_mode * E_ex, var_fock=vN, var_formula=vN_claim, excess=excess, floor_2TE=2 * T_mode * E_ex)
# C7 state whitening vs energy-noise whitening (PC-08 mixture on a thermal reference)


def gfun(x):
    x = mp.mpf(x)
    return (x + 1) * mp.log(x + 1) - (x * mp.log(x) if x > 0 else 0)


wh = []
Etot = mp.mpf(1)
for Om in [1, 10]:
    for N in [1, 10, 100, 1000]:
        Srel = mp.mpf(0)
        dvar = mp.mpf(0)
        taylor2 = mp.mpf(0)
        c_over_n = mp.mpf(0)
        for j in range(N):
            wj = mp.mpf(Om) * (1 + (mp.mpf(j) / (N - 1) if N > 1 else 0))
            nj = 1 / (mp.e**(wj / TH) - 1)
            c2_ = Etot / (N * wj)
            nu1 = mp.sqrt((nj + mp.mpf(1) / 2 + 2 * c2_) * (nj + mp.mpf(1) / 2))
            Srel += wj / TH * c2_ + gfun(nj) - gfun(nu1 - mp.mpf(1) / 2)
            # second-order Taylor term of the per-mode relative entropy in c = E/(N w_j)
            taylor2 += c2_**2 * (wj / TH / (2 * nj + 1) + 1 / (2 * nj * (nj + 1)))
            c_over_n = max(c_over_n, c2_ / nj)
            dvar += wj * (Etot / N) * mp.coth(wj / (2 * TH))
        dvar += 2 * Etot**2 / N
        wh.append({'Omega': Om, 'N': N, 'S_rel(mix||thermal)': Srel, 'trace_dist_pinsker_bound': mp.sqrt(Srel / 2),
                   'taylor2': taylor2, 'S_rel/taylor2': Srel / taylor2, 'max_j c_j/nbar_j': c_over_n,
                   'excess_Var_H': dvar, 'floor_2TE': 2 * TH * Etot, 'floor_E_Omega': Etot * Om})
        print(f'whitening Omega={Om} N={N} S_rel={float(Srel):.3e} D<={float(mp.sqrt(Srel / 2)):.3e} S_rel/taylor2={float(Srel / taylor2):.4e} '
              f'max c/nbar={float(c_over_n):.3e} dVar(H)={float(dvar):.6f} floors 2TE={2 * TH:.4f} E*Omega={Om}')
check('S9-C7 thermal-reference whitening: S_rel(mix||thermal) strictly decreasing in N; where max c/nbar < 0.05 '
      '(reached by N=1000 only for Omega=1) S_rel agrees with the 2nd-order 1/N formula to 2%; '
      'excess energy variance >= max(2TE, E Omega) for every row',
      all(x['excess_Var_H'] >= max(x['floor_2TE'], x['floor_E_Omega']) for x in wh)
      and all(wh[i + 1]['S_rel(mix||thermal)'] < wh[i]['S_rel(mix||thermal)'] for i in [0, 1, 2, 4, 5, 6])
      and all(abs(x['S_rel/taylor2'] - 1) < 0.02 for x in wh if x['max_j c_j/nbar_j'] < 0.05)
      and any(x['max_j c_j/nbar_j'] < 0.05 for x in wh), rows=wh)
RES['controls'] = {'echo_autocorr': [str(x) for x in ac], 'dc_snr': c2rows, 'beat': beat, 'rectification': rect, 'whitening': wh}


# ============================================================================================
section('S10 preserved failed attempt F2 (start point too close to the turning point)')
f2 = []
GF = GEOS[(2, 0.3, 0)]
for k in [320, 640]:
    dl1, ta1, _ = solveA(GF, k, kfac=1.0)
    ta4 = hf[(0.3, 0, k)][1]
    f2.append({'d': 2, 'mu': 0.3, 'l': 0, 'k': k, 'tau_start_k2+2500': ta1, 'tau_start_4k2+2500': ta4,
               'resid_old_start': ta1 - 2 * math.log(2 * k / GF.lam), 'resid_retained': ta4 - 2 * math.log(2 * k / GF.lam)})
    print(f"F2 k={k} start V=k^2+2500: tau-2log(2k/lam)={f2[-1]['resid_old_start']:+.4e}; retained start V=4k^2+2500: {f2[-1]['resid_retained']:+.4e}")
check('S10 failed attempt F2 reproduced: start at V=k^2+2500 leaves an O(1e-2..1e-1) residual drift; retained start does not',
      all(abs(x['resid_old_start']) > 10 * abs(x['resid_retained']) for x in f2), rows=f2)
RES['failed_attempt_F2'] = f2


# ============================================================================================
section('S11 incident-return interference at a free-region point probe (XP-13; audit-2 countermodel reproduced)')
# Field at a free-region point s_c: phi^(om) = n^(om) (e^{i om s_c} + R(om) e^{-i om s_c}); PSD_X = N |1 + R e^{-2i om s_c}|^2.
# Incident noise: stationary, spectral density N(om) ∝ exp(-om^2/(2 sig^2)), Var = 1 without a return.
# Since R(-om) = conj R(om), Var_X = 2 + 2 E_w[cos(delta(om) - 2 om s_c)] with w the half-Gaussian on om >= 0.
GI = GEOS[(2, 0.3, 0)]
ssI = [b for b in native if (b['d'], b['mu'], b['l']) == (2, 0.3, 0)][0]['sstar']
sigI, scI, wmaxI = 0.05, -3.0, 0.4
xg, wg = np.polynomial.legendre.leggauss(48)
omsI = 0.5 * wmaxI * (xg + 1)
wtsI = 0.5 * wmaxI * wg * np.exp(-omsI**2 / (2 * sigI**2))
ZI = float(wtsI.sum())
delsI = [solveA(GI, float(om))[0] for om in omsI]
EcosI = float(sum(w * math.cos(dl - 2 * om * scI) for w, dl, om in zip(wtsI, delsI, omsI)) / ZI)
var_R = 2 + 2 * EcosI
var_mR = 2 - 2 * EcosI
DeltaI = ssI - scI
var_mirror = 2 * (1 - math.exp(-2 * sigI**2 * DeltaI**2))
# symbolic: half-Gaussian cosine average (mirror return R = -e^{2 i om s_*})
omP, sgP, DlP = sp.symbols('omega sigma Delta', positive=True)
num_ = sp.integrate(sp.exp(-omP**2 / (2 * sgP**2)) * sp.cos(2 * omP * DlP), (omP, 0, sp.oo))
den_ = sp.integrate(sp.exp(-omP**2 / (2 * sgP**2)), (omP, 0, sp.oo))
mirror_sym_ok = sp.simplify(num_ / den_ - sp.exp(-2 * sgP**2 * DlP**2)) == 0
# per-frequency single-channel SNR invariance: a common scalar transfer F (F != 0) multiplies signal power and noise PSD alike
Fs, Ps, Ns = sp.symbols('F P N', positive=True)
snr_inv_ok = sp.simplify((Fs * Ps) / (Fs * Ns) - Ps / Ns) == 0
# spatial redistribution: mean over one period in s_c of |1 + R e^{-2 i om s_c}|^2 equals 1 + |R|^2 = 2
om0 = 0.05
d0 = solveA(GI, om0)[0]
per = math.pi / om0
scs = np.linspace(-per, 0.0, 4001)[:-1]
prof = 2 + 2 * np.cos(d0 - 2 * om0 * scs)
spatial_mean = float(prof.mean())
node_min = float(prof.min())
interf = {'d': 2, 'mu': 0.3, 'l': 0, 'sigma': sigI, 's_c': scI, 'sstar': ssI, 'nodes': 48, 'om_max': wmaxI,
          'Var_no_return': 1.0, 'Var_with_R': var_R, 'Var_with_minus_R': var_mR, 'Var_mirror_closed_form': var_mirror,
          'ratio_no_return_over_with_R': 1.0 / var_R, 'ratio_minus_R_over_R': var_mR / var_R,
          'spatial_mean_profile_om0.05': spatial_mean, 'min_profile_om0.05': node_min}
print(json.dumps(interf))
check('S11 interference: native point-probe Var with R below no-return value 1, R vs -R differ, mirror closed form '
      '2(1-exp(-2 sig^2 (s_*-s_c)^2)) within 1e-3 (symbolic half-Gaussian identity exact)',
      var_R < 1 and var_mR > 1 and abs(var_R + var_mR - 4) < 1e-12 and abs(var_R - var_mirror) < 1e-3 and mirror_sym_ok,
      **interf)
check('S11 single-channel per-frequency SNR invariant under any common scalar transfer F != 0 (symbolic); '
      'spatial mean of |1+R e^{-2i om s_c}|^2 over a period = 2 (redistribution, not reduction)',
      snr_inv_ok and abs(spatial_mean - 2) < 1e-12 and node_min < 1e-6, spatial_mean=spatial_mean, node_min=node_min)
RES['interference'] = interf


# ============================================================================================
section('S12 lossy passive coupling at the reference temperature (XP-12), exact rational arithmetic')
lossy = []
for (omr, Tr_, Sth, dS, Pw) in [(sp.Rational(1, 2), 1, sp.Rational(3, 2), 2, 1), (1, 1, sp.Rational(3, 2), 2, 1),
                                (3, sp.Rational(1, 3), 5, sp.Rational(1, 3), 7), (2, 5, sp.Rational(1, 10), 4, 1),
                                (0, 3, 2, 1, 1)]:
    Hs = 1 / (1 + sp.I * omr * Tr_)
    Ks = sp.I * omr * Tr_ / (1 + sp.I * omr * Tr_)
    U = sp.Matrix([[Hs, Ks], [-sp.conjugate(Ks), sp.conjugate(Hs)]])
    unit_ok = sp.simplify(U * U.H - sp.eye(2)) == sp.zeros(2, 2)
    a2 = sp.nsimplify(sp.simplify(sp.Abs(Hs)**2))
    b2 = sp.nsimplify(sp.simplify(sp.Abs(Ks)**2))
    in_cov = sp.diag(Sth + dS, Sth)            # port 1: thermal + excess; port 2 (bath): thermal only
    out_cov = sp.simplify(U * in_cov * U.H)
    th_out = sp.simplify(U * sp.diag(Sth, Sth) * U.H)
    ex1, ex2 = sp.simplify(out_cov[0, 0] - Sth), sp.simplify(out_cov[1, 1] - Sth)
    snr_in = sp.Rational(Pw) / (Sth + dS)
    snr_out = sp.simplify(a2 * Pw / out_cov[0, 0])
    lossy.append({'omega': str(omr), 'T': str(Tr_), '|H|^2': str(a2), '|K|^2': str(b2), 'unitary': unit_ok,
                  'thermal_invariant': th_out == sp.diag(Sth, Sth), 'excess_out_port1': str(ex1), 'excess_out_bath': str(ex2),
                  'excess_in': str(dS), 'SNR_in': str(snr_in), 'SNR_out': str(snr_out),
                  'ok': bool(unit_ok and th_out == sp.diag(Sth, Sth) and sp.simplify(ex1 - a2 * dS) == 0
                             and sp.simplify(ex2 - b2 * dS) == 0 and sp.simplify(ex1 + ex2 - dS) == 0
                             and (snr_out <= snr_in) and ((snr_out == snr_in) == (a2 == 1)))})
    print(lossy[-1])
# two-mode bosonic Gaussian version: passive beamsplitter (orthogonal symplectic), thermal reference (nbar+1/2) I_4
cB, sB, nbB = sp.Rational(3, 5), sp.Rational(4, 5), sp.Rational(2, 5)
I2 = sp.eye(2)
SB = sp.Matrix(sp.BlockMatrix([[cB * I2, sB * I2], [-sB * I2, cB * I2]]))
Jm = sp.Matrix([[0, 1], [-1, 0]])
JJ = sp.Matrix(sp.BlockMatrix([[Jm, sp.zeros(2)], [sp.zeros(2), Jm]]))
symp_ok = SB * JJ * SB.T == JJ and SB * SB.T == sp.eye(4)
Gth = (nbB + sp.Rational(1, 2)) * sp.eye(4)
dG = sp.Matrix([[sp.Rational(2, 7) + sp.Rational(1, 3), sp.Rational(1, 5)], [sp.Rational(1, 5), sp.Rational(1, 2)]])
dG4 = sp.Matrix(sp.BlockMatrix([[dG, sp.zeros(2)], [sp.zeros(2), sp.zeros(2)]]))
out4 = SB * (Gth + dG4) * SB.T
dout = out4 - Gth
gauss_ok = (symp_ok and SB * Gth * SB.T == Gth and dout[:2, :2] == cB**2 * dG and dout[2:, 2:] == sB**2 * dG
            and dout.trace() == dG.trace())
lossy_gauss = {'symplectic_orthogonal': symp_ok, 'thermal_invariant': SB * Gth * SB.T == Gth,
               'mode_a_excess': str(dout[:2, :2]), 'mode_b_excess': str(dout[2:, 2:]), 'cross': str(dout[:2, 2:]),
               'trace_in': str(dG.trace()), 'trace_out': str(dout.trace())}
print(lossy_gauss)
check('S12 XP-12 lossy two-port at the reference temperature: thermal part invariant, excess contracted by |H|^2 and exported '
      '(1-|H|^2) to the bath (total conserved), single-channel SNR_out <= SNR_in with equality iff |H|=1; two-mode Gaussian version',
      all(x['ok'] for x in lossy) and gauss_ok, rows=lossy, gaussian=lossy_gauss)
RES['lossy_coupling'] = {'scalar': lossy, 'gaussian_two_mode': lossy_gauss}


# ============================================================================================
section('S13 XP-08(iii) asymptotic sharpness of the inertia bound with explicit rate (proved in MANUSCRIPT)')
osc_more = []
for Mv in [1e4, 1e5]:
    kv, gv = mp.mpf(1), mp.mpf('0.5')
    Mm = mp.mpf(Mv)
    w0 = mp.sqrt(kv / Mm)
    wd = gv / Mm
    f = lambda x: mp.coth(betaH * x / 2) * gv * x / ((kv - Mm * x * x)**2 + gv * gv * x * x)
    var = mp.quad(f, [0, w0 / 100, w0 / 10, w0 - 10 * wd, w0 - wd, w0, w0 + wd, w0 + 10 * wd, 10 * w0, 100 * w0, mp.inf]) / mp.pi
    floor = TH / kv
    upper = floor + betaH / (12 * Mm)
    osc_more.append({'M': Mv, 'Var_h': var, 'floor_T/k': floor, 'upper_T/k+beta/(12M)': upper, 'ok': floor <= var <= upper,
                     'excess_over_bound': (var - floor) / (upper - floor)})
rate_rows = []
for o in osc + osc_more:
    if o['M'] >= 8:  # M >= 8 k^3 with k = 1
        bound = (betaH**2 / 60 + 8 * 0.5 / math.pi) * o['M']**(-2.0 / 3.0)
        rate_rows.append({'M': o['M'], '1-ratio': 1 - o['excess_over_bound'], 'rate_bound': bound,
                          'ok': 0 <= 1 - o['excess_over_bound'] <= bound})
        print(rate_rows[-1])
check('S13 oscillator: 0 <= 1 - (Var h - T/k)/(beta/(12M)) <= (beta^2/60 + 8 gamma/pi) M^{-2/3} for M >= 8k^3 (M=10..1e5)',
      all(r['ok'] for r in rate_rows) and all(o['ok'] for o in osc_more), rows=rate_rows)
RES['oscillator_rate'] = {'extra_rows': osc_more, 'rate_rows': rate_rows}


# ============================================================================================
section('S14 spectral separation (audit-1 B1): an LTI low-pass with H(0)=1 raises total-record SNR against non-DC excess; '
        'every all-pass leaves it unchanged (exact rationals)')
# Stationary discrete record Y_t = Q + xi (-1)^t + e_t: DC atom Q (mean m, var v_Q), Nyquist atom xi (var v_xi), white e (var v_e).
# A filter h acts by Var_out = |H(0)|^2 v_Q + |H(pi)|^2 v_xi + v_e sum h^2, mean_out = H(0) m.  Total-record SNR := mean^2/Var.
m14, vQ14, vxi14, ve14 = Fr(2), Fr(1, 3), Fr(1), Fr(1)
rGT = Fr(1, 3)
gt_sumsq = rGT * rGT + (1 - rGT * rGT)**2 / (1 - rGT * rGT)        # GT all-pass impulse energy (exact series)
gt_H0, gt_Hpi = (1 - rGT) / (1 - rGT), (-1 - rGT) / (1 + rGT)         # R(z) = (z - r)/(1 - r z) at z = 1, -1
filt14 = {
    'identity': (Fr(1), Fr(1), Fr(1)),
    'lowpass(1/4,1/2,1/4)': (Fr(1), Fr(1, 4) - Fr(1, 2) + Fr(1, 4), Fr(1, 16) + Fr(1, 4) + Fr(1, 16)),
    'sign_flip(R(0)=-1, all-pass)': (Fr(-1), Fr(-1), Fr(1)),
    'Gires-Tournois all-pass r=1/3': (gt_H0, gt_Hpi, gt_sumsq),
}
rows14 = []
for nm, (H0, Hpi, ss) in filt14.items():
    var_out = H0 * H0 * vQ14 + Hpi * Hpi * vxi14 + ve14 * ss
    mean_out = H0 * m14
    rows14.append({'filter': nm, 'H(0)': str(H0), 'H(pi)': str(Hpi), 'sum_h^2': str(ss), 'Var_out': str(var_out),
                   'total_SNR': str(mean_out**2 / var_out), 'DC_SNR': str((mean_out**2) / (H0 * H0 * vQ14))})
    print(rows14[-1])
snr14 = {r['filter']: Fr(r['total_SNR']) for r in rows14}
ok14 = (snr14['lowpass(1/4,1/2,1/4)'] > snr14['identity']
        and snr14['sign_flip(R(0)=-1, all-pass)'] == snr14['identity'] == snr14['Gires-Tournois all-pass r=1/3']
        and gt_sumsq == 1 and abs(gt_Hpi) == 1 and all(r['DC_SNR'] == '12' for r in rows14))
check('S14 spectral separation: low-pass H(0)=1 raises total SNR (12/7 -> 96/17) against non-DC excess; all-pass filters '
      '(sign flip, Gires-Tournois) leave it exactly 12/7; DC SNR = 12 for all', ok14, rows=rows14)
RES['spectral_separation'] = rows14


# ============================================================================================
section('receipt')
src = pathlib.Path(__file__).read_bytes()
receipt = {
    'script': 'xp_flywheel_probe.py',
    'sha256': hashlib.sha256(src).hexdigest(),
    'python': sys.version.split()[0], 'platform': platform.platform(),
    'numpy': np.__version__, 'scipy': scipy.__version__, 'mpmath': mp.__version__, 'sympy': sp.__version__,
    'seconds': time.time() - T_START,
    'conventions': 'psi ~ e^{iks} + R e^{-iks} (s->-inf), R=e^{i delta}, delta(0+)=pi, tau=d delta/dk; Kruskal tortoise origin y-h ~ 2h e^{4hs}; beta=1/(16Ch^2+3); hbar=k_B=1',
    'status_floating': 'NUMERICAL (IEEE double / mpmath 30 digits, no interval bounds)',
    'checks': CHECKS,
    'n_checks': len(CHECKS), 'n_pass': sum(c['pass'] for c in CHECKS),
    'results': _j(RES),
}
(HERE / 'receipt_python.json').write_text(json.dumps(receipt, indent=1))
print(f"checks: {receipt['n_pass']}/{receipt['n_checks']} pass; seconds={receipt['seconds']:.1f}; sha256={receipt['sha256']}")
sys.exit(0 if receipt['n_pass'] == receipt['n_checks'] else 1)

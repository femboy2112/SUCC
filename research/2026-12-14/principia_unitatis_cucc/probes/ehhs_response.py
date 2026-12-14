"""UR-01 through UR-09. Exact algebraic tests only. Run with ordinary Python."""
import json
import sympy as sp

results = {}


def same(name, actual, expected=0):
    residual = sp.factor(actual - expected)
    if residual != 0:
        raise ArithmeticError((name, residual))
    results[name] = str(residual)


def different(name, actual, expected=0):
    residual = sp.factor(actual - expected)
    if residual == 0:
        raise ArithmeticError(name)
    results[name] = str(residual)


# Independent 4D contraction for time-dependent polar areal metric.
t, r, theta, phi = coordinates = sp.symbols("t r theta phi", real=True)
f, A = (sp.Function(j)(t, r) for j in ("f", "A"))
metric = [-A**2 * f, 1 / f, r**2, r**2 * sp.sin(theta)**2]
idx = range(4)


def g(i, j):
    return metric[i] if i == j else sp.S.Zero


def d(z, j):
    return z.diff(coordinates[j])


gamma = {(k, i, j): sp.cancel(
    (d(g(k, i), j) + d(g(k, j), i) - d(g(i, j), k)) / (2 * metric[k]))
    for k in idx for i in idx for j in idx}


def ricci(i, j):
    return sp.factor(sum(
        d(gamma[k, i, j], k) - d(gamma[k, i, k], j)
        + sum(gamma[k, i, j]*gamma[m, k, m] - gamma[m, i, k]*gamma[k, j, m]
              for m in idx)
        for k in idx))


def einstein_tests():
    diagonal = [sp.trigsimp(ricci(i, i)/metric[i]) for i in idx]
    mass = r*(1-f)/2
    same("Gtt_mixed", sp.trigsimp(diagonal[0] - sum(diagonal)/2),
         -2*mass.diff(r)/r**2)
    same("Grt_mixed", f*ricci(1, 0), 2*mass.diff(t)/r**2)
    same("Grr_minus_Gtt", diagonal[1]-diagonal[0], 2*f*A.diff(r)/(A*r))


einstein_tests()
# Native CJ action. z is independent of y when differentiating at fixed r.
y, c, h, beta, k, z = sp.symbols("y c h beta kappa z", positive=True)
D = y**2-c
R = sp.sqrt(beta*y)
F = 2*(y-h)
A0 = 2*sp.sqrt(D)/R
f0 = F*R**2/(4*D)
B = F/A0
K = (z**2+c)/(2*k*z**2*(z**2-c))
b2 = 2*(y**2+c)/(k*D*R**2)
U = (1/(2*beta*z) - c*h/(2*(z**2-c)**2) - z*(z**2-2*c)/(z**2-c)**2
     + (beta*z-beta**2*c*h*z**2/(z**2-c)**2)/(2*R**4))/k


def dr(expr):
    return expr.diff(y)*2*y/R


def ds(expr):
    return B*dr(expr)


def hessian(expr):
    return sp.factor(((expr.diff(z, 2)-K.diff(z)/(2*K)*expr.diff(z))/K).subs(z, y))


same("native_lapse", dr(A0)/A0, k*R*b2/2)
same("native_tortoise", A0*f0, B)
same("static_scalar", dr(B*R**2) + B*R**2*dr(b2)/(2*b2),
     A0*R**2 * U.diff(z).subs(z, y) * R/(2*y*K.subs(z, y)))
V = sp.factor(B*dr(B)/R + A0*B*hessian(U) + k*B/R**2*dr(B*R**3*b2))
u, a = c/y**2, h/y
P4 = 1+6*u+20*u**2+34*u**3+3*u**4 + a*(1-18*u-20*u**2-22*u**3-5*u**4)
same("V_polynomial", V, (1-a)*(4*(1-u)/(beta*(1+u))+P4/((1-u)**3*(1+u)**2)))
w2 = R**4*b2
wlog = ds(w2)/(2*w2)
P = 4*(1-a)*((1-u)**2/beta-u*a)/((1-u)*(1+u))
same("square_completion", V-ds(wlog)-wlog**2, P)
same("right_threshold", sp.limit(V, y, sp.oo), 1+4/beta)
same("surface_gravity", (A0*dr(f0)/2).subs({y:h}).subs(c, h*h-sp.Rational(1, 4)), 2*h)
point = {y: sp.Rational(38, 25), h: sp.Rational(3, 2), c: 2, beta: sp.Rational(1, 100)}
for key, expr, sign in [("negative_well", V, -1), ("positive_deformation", P, 1)]:
    value = sp.factor(expr.subs(point))
    if sp.sign(value) != sign:
        raise ArithmeticError((key, value))
    results[key] = str(value)

# A covariant magnetic mutation vanishes to first order on the background.
extra = (1/R**4 - 1/(beta*z)**2)**2
same("mutation_value", extra.subs(z, y))
same("mutation_gradient", extra.diff(z).subs(z, y))
different("mutation_delta_V", F*hessian(extra))
same("mutation_formula", F*hessian(extra), 32*k*D*(y-h)/(beta**4*y**4*(y**2+c)))
# Generic stationary spectator virial and physical dwell boundary term.
s, frequency, mu = sp.symbols("s frequency mu")
wave, grad, redshift = [sp.Function(name)(s) for name in ("wave", "grad", "redshift")]
potential = grad.diff(s) + grad**2 + mu**2*redshift
stationary = {wave.diff(s, 2): (potential-frequency**2)*wave}
bracket = wave.diff(s)**2 + (frequency**2-potential)*wave**2
same("virial", bracket.diff(s).subs(stationary), -potential.diff(s)*wave**2)
spatial = (wave.diff(s)-grad*wave)**2 + mu**2*redshift*wave**2
same("dwell", spatial-frequency**2*wave**2,
     (wave*(wave.diff(s)-grad*wave)).diff(s).subs(stationary))
different("frozen_metric_error", (k*B/R**2*dr(B*R**3*b2)).subs(point))

# Generic jet elimination. Primes below differentiate in the polar radius.
B, b, n, p, Q, psi, H, cut = [
    sp.Function(j)(r) for j in ("B", "b", "n", "p", "Q", "psi", "H", "cut")]
rho, pressure, Uc = sp.symbols("rho pressure Uc")
D = k*B*r**2*b/2
nprime = k*r**2*(B/A*b*p.diff(r)+Uc*p+rho)/2 - A.diff(r)/A*n
same("mass_charge", (A*n).diff(r).subs(n.diff(r), nprime)
     - (k*A*r**2*Uc*p/2 + D*p.diff(r)), k*A*r**2*rho/2)
lp = k*r*b*p.diff(r) + k*r*A*(rho+pressure)/(2*B)
qp = k*A*r**2*rho/2
coupling = B*r**2*b*lp - (2*r*b*(Q+D*p)).diff(r).subs(Q.diff(r), qp)
same("master_constraint_elimination", coupling,
     -(k*B*r**3*b**2).diff(r)*p - 2*(r*b).diff(r)*Q + k*A*r**3*b*(pressure-rho)/2)
same("rescaling", B/r*(B*r**2*(psi/r).diff(r)).diff(r),
     B*(B*psi.diff(r)).diff(r) - B*B.diff(r)/r*psi)
# Integration by parts checked as an equality modulo displayed total derivatives.
obs = -cut.diff(r)*(Q+D*p) - H*lp/(k*r*b)
target = cut*qp - H*A*(rho+pressure)/(2*B*b)
total = -(cut*Q+H*p).diff(r).subs({Q.diff(r):qp, H.diff(r):cut.diff(r)*D})
same("metric_only_compensation", obs-target, total)
different("omitted_ramp_term", -cut.diff(r)*(Q+D*p)-target, total)

v, RH, kh, stress = sp.symbols("V RH kh stress")
R1 = sp.Function("R1")(v)
charge = kh*RH*(R1-v*R1.diff(v))
same("horizon_flux", charge.diff(v).subs(R1.diff(v, 2), -k*RH*stress/2),
     k*kh*RH**2*v*stress/2)
same("homogeneous_affine_mode", charge.subs(R1, v).doit())
print(json.dumps({"sympy": sp.__version__, "exact_residuals_or_controls": results},
                 indent=2, sort_keys=True))

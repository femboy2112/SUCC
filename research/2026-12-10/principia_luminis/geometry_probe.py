"""Independent symbolic checks of the metric, detector and horizon normalizations."""
from collections import Counter
import json
import sympy as s

counts = Counter()


def verify(label, expr):
    if s.simplify(expr) != 0:
        raise AssertionError((label, expr))
    counts[label] += 1


u, v, x, y = coord = s.symbols("u v x y", real=True)
V, theta = s.Function("V")(u), s.Function("theta")(u)
g = s.Matrix([[-V*(x*x+y*y), -1, 0, 0], [-1, 0, 0, 0],
              [0, 0, 1, 0], [0, 0, 0, 1]])
I, d = g.inv(), range(4)
verify("metric determinant", g.det()+1)
Gamma = {(i, j, k): sum(I[i, h]*(g[h, k].diff(coord[j])+g[h, j].diff(coord[k])
                                  -g[j, k].diff(coord[h]))/2 for h in d)
         for i in d for j in d for k in d}
for j in d:
    for k in d:
        ric = sum(Gamma[i, j, k].diff(coord[i])-Gamma[i, i, j].diff(coord[k])+
                  sum(Gamma[i, i, h]*Gamma[h, j, k]-Gamma[i, k, h]*Gamma[h, i, j]
                      for h in d) for i in d)
        verify("Ricci", ric-(2*V if j == k == 0 else 0))
        verify("affine axis", Gamma[j, 0, 0].subs({x: 0, y: 0}))


def box(phi):
    return sum((I[i, j]*phi.diff(coord[j])).diff(coord[i]) for i in d for j in d)


for f in (s.cos(theta), s.sin(theta)):
    verify("characteristic scalar", box(f))
verify("stress", sum(f.diff(u)**2 for f in (s.cos(theta), s.sin(theta)))-theta.diff(u)**2)
m, t = s.symbols("m t", positive=True)
psi = s.Function("psi")(u, x, y)
phase = s.exp(-s.I*m*v)
expected = 2*s.I*m*psi.diff(u)+psi.diff(x, 2)+psi.diff(y, 2)-m*m*V*(x*x+y*y)*psi
verify("light front sign", box(phase*psi)/phase-expected)
verify("opposite frequency mutation", box(psi/phase)*phase-expected+4*s.I*m*psi.diff(u))
f = s.sqrt(45045)*t**4*(1-t)**4/2
for endpoint in (0, 1):
    for k in range(4):
        verify("return derivatives", f.diff(t, k).subs(t, endpoint))
verify("unit pulse energy", s.integrate(f.diff(t)**2, (t, 0, 1))-1)
peak = s.simplify(f.diff(t).subs(t, (1-1/s.sqrt(7))/2)**2)
verify("pulse peak", peak-s.Rational(4691115, 1882384))

# Only the |0> and |1> subspace is populated. No truncated commutator is used.
X = s.Matrix([[0, 1], [1, 0]])/s.sqrt(2)
P = s.Matrix([[0, -s.I], [s.I, 0]])/s.sqrt(2)
epr = s.Matrix([1, 0, 0, 1])/s.sqrt(2)
rho = epr*epr.H
mixed = s.diag(s.Rational(1, 2), 0, 0, s.Rational(1, 2))
C = s.zeros(2)
for i, a in enumerate([X, P]):
    for j, b in enumerate([X, P]):
        O = s.kronecker_product(a, b)
        C[i, j] = s.trace(rho*O)
        verify("dephasing", s.trace(mixed*O))
        verify("Bell covariance", C[i, j]-s.diag(1, -1)[i, j]/2)
lam, spec = s.symbols("lam spec", real=True)
red = lam*rho+(1-lam)*mixed
trans = s.Matrix(4, 4, lambda i, j: red[2*(i//2)+j%2, 2*(j//2)+i%2])
verify("seam partial transpose", (spec*s.eye(4)-trans).det()-
       (spec-s.Rational(1, 2))**2*(spec**2-lam**2/4))
for i, a in enumerate([X, P]):
    for j, b in enumerate([X, P]):
        verify("seam covariance", s.trace(red*s.kronecker_product(a, b))-lam*C[i, j])
A, B, Ap, Bp = s.symbols("A B Ap Bp")
M = s.Matrix([[A, B/m], [m*Ap, Bp]])
verify("Wronskian", M.det()-(A*Bp-Ap*B))
# Independent input/output readout at rational symplectic shears and rotations.
for i in range(1, 17):
    T = s.Matrix([[1, i], [0, 1]])
    U = s.Matrix([[1, 0], [-s.Rational(1, i+1), 1]])*T
    verify("relative kick", ((U*C)*(T*C).inv())[1, 0]+s.Rational(1, i+1))
    verify("area", U.det()-1)
    verify("sign", (-U*C*(T*C).inv())[1, 0]-s.Rational(1, i+1))

# Opposite-wedge spacelike interval. z is exp(rapidity).
z, a = s.symbols("z a", positive=True)
co, si = (z+1/z)/2, (z-1/z)/2
dist2 = s.factor((1+co)**2-si**2)
verify("boost interval", dist2-(1+z)**2/z)
verify("calibrated Hadamard coefficient", (4/dist2).subs(z, (2+a)/(2-a))-(1-a*a/4))
verify("nonzero boost attenuation", (4/dist2).subs(z, 2)-s.Rational(8, 9))
# Equal zero-offset response, different nonzero scans for opposite shifts.
verify("even at center", (4/dist2).subs(z, 2)-(4/dist2).subs(z, s.Rational(1, 2)))
verify("offset scan", (4/dist2).subs(z, 1)-(4/dist2).subs(z, 4)-s.Rational(9, 25))
# Native radial comparison from CJ-02, independently differentiated.
Y, c, beta, energy = s.symbols("Y c beta energy", positive=True)
D = Y**2-c
rate = energy*Y/s.sqrt(D)
rho = s.sqrt(beta*Y)
phi0prime = energy*s.sqrt(Y**2+c)/(2*D)
w = beta*Y*phi0prime
verify("native affine radial curvature",
       -s.diff(rho.diff(Y)*rate, Y)*rate/rho-phi0prime**2)
verify("native kinetic normalization",
       rate**2*(Y**2+c)/(4*Y**2*D)-phi0prime**2)
verify("native signed weight derivative",
       w.diff(Y)+beta*energy*c*(3*Y**2+c)/(2*D**2*s.sqrt(Y**2+c)))
verify("critical asymptotic", s.limit((Y/energy)**2*phi0prime**2, Y, s.oo)-s.Rational(1, 4))
radius = s.Function("r")(u)
ref = s.Function("rho")(u)
delta = s.Function("Delta")(u)
base = s.Function("phi0")(u)
zeta = ref**2*(radius.diff(u)/radius-ref.diff(u)/ref)
change = zeta.diff(u).subs({
    radius.diff(u, 2): -radius*((base.diff(u)+delta.diff(u))**2+V),
    ref.diff(u, 2): -ref*base.diff(u)**2})
verify("reacting Riccati identity", change+zeta**2/ref**2+
       ref**2*(delta.diff(u)**2+V+2*base.diff(u)*delta.diff(u)))
if s.simplify((change+zeta**2/ref**2+ref**2*(delta.diff(u)**2+V)).subs(
        {delta.diff(u): 1, base.diff(u): 1, ref: 1})) != -2:
    raise AssertionError("missing reaction should change the result")
counts["missing reaction mutation"] += 1
print(json.dumps({"checks": counts, "total": sum(counts.values()), "peak": str(peak),
                  "scope": "exact symbolic identities, no spacetime or quantum experiment"},
                 sort_keys=True, indent=2))

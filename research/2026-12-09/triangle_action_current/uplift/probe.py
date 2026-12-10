"""Exact symbolic checks for the circle extrusion and its vacuum obstruction.

Run from any directory. SymPy performs tensor contractions and symbolic
identities; this is not a proof-assistant kernel or numerical experiment.
"""
import json
import sympy as s


def curvature(metric, coords):
    dim = len(coords)
    inv = metric.inv()
    gamma = [[[s.simplify(sum(inv[i, l] * (
        s.diff(metric[l, k], coords[j])
        + s.diff(metric[l, j], coords[k])
        - s.diff(metric[j, k], coords[l])) / 2
        for l in range(dim))) for k in range(dim)]
        for j in range(dim)] for i in range(dim)]
    ric = s.zeros(dim)
    for i in range(dim):
        for j in range(dim):
            ric[i, j] = s.simplify(sum(
                s.diff(gamma[k][i][j], coords[k])
                - s.diff(gamma[k][i][k], coords[j])
                + sum(gamma[k][i][j] * gamma[l][k][l]
                      - gamma[l][i][k] * gamma[k][j][l]
                      for l in range(dim)) for k in range(dim)))
    scalar = s.simplify(sum(inv[i, j] * ric[i, j]
                            for i in range(dim) for j in range(dim)))
    return gamma, ric, scalar


checks = []


def equal(name, actual, expected=0):
    residual = s.factor(s.simplify(actual - expected))
    assert residual == 0, (name, residual)
    checks.append(name)


def unequal(name, actual, expected=0):
    residual = s.factor(s.simplify(actual - expected))
    assert residual != 0, name
    checks.append(name)


t, x, theta = s.symbols('t x theta', real=True)
f = s.Function('f')(x)
phi = s.Function('phi')(x)
a = s.Function('a')(x)
base = s.diag(-f, 1 / f)
_, ric2, scalar2 = curvature(base, (t, x))
equal('static base scalar', scalar2, -s.diff(f, x, 2))
for i in range(2):
    for j in range(2):
        equal(f'two dimensional Einstein identity {i}{j}',
              ric2[i, j], scalar2 * base[i, j] / 2)

tensor_scalars = {}
for eps in (-1, 1):
    metric = s.Matrix([
        [-f + eps * phi**2 * a**2, 0, eps * phi**2 * a],
        [0, 1 / f, 0],
        [eps * phi**2 * a, 0, eps * phi**2],
    ])
    _, ric3, scalar3 = curvature(metric, (t, x, theta))
    equal(f'determinant eps={eps}', metric.det(), -eps * phi**2)
    expected = -s.diff(f, x, 2) - 2 * s.diff(f * s.diff(phi, x), x) / phi
    expected += eps * phi**2 * s.diff(a, x)**2 / 2
    equal(f'charged scalar reduction eps={eps}', scalar3, expected)
    flat_connection = scalar3.subs(a, s.Integer(0)).doit()
    equal(f'uncharged scalar reduction eps={eps}', flat_connection,
          -s.diff(f, x, 2) - 2 * s.diff(f * s.diff(phi, x), x) / phi)
    equal(f'divergence payment eps={eps}',
          phi * flat_connection - phi * scalar2,
          -2 * s.diff(f * s.diff(phi, x), x))
    unequal(f'dropped radius derivative detected eps={eps}',
            phi * flat_connection, phi * scalar2)
    unequal(f'reversed Maxwell sign detected eps={eps}', scalar3,
            expected - eps * phi**2 * s.diff(a, x)**2)
    tensor_scalars[str(eps)] = str(s.factor(scalar3))

# Scalar and Maxwell Euler--Lagrange equations from the reduced action.
lam, q = s.symbols('Lambda q', real=True)
for eps in (-1, 1):
    lagrangian = phi * (-s.diff(f, x, 2) - 2 * lam)
    lagrangian += eps * phi**3 * s.diff(a, x)**2 / 2
    equal(f'phi equation eps={eps}', s.diff(lagrangian, phi),
          -s.diff(f, x, 2) - 2 * lam
          + 3 * eps * phi**2 * s.diff(a, x)**2 / 2)
    equal(f'conserved charge eps={eps}',
          s.diff(lagrangian, s.diff(a, x)), eps * phi**3 * s.diff(a, x))
    routhian = (lagrangian - eps * q * s.diff(a, x)).subs(
        s.diff(a, x), q / phi**3)
    equal(f'fixed charge Routhian sign eps={eps}', routhian,
          phi * (-s.diff(f, x, 2) - 2 * lam) - eps * q**2 / (2 * phi**3))

# The necessary inverse-fourth-power curvature law has an invariant zero.
alpha, beta, K = s.symbols('alpha beta K', nonzero=True, real=True)
vacuum_R = 2 * lam + K / (alpha * x + beta)**4
invariant = lambda R, D: s.factor(5 * D(R) * D(D(D(R))) - 6 * D(D(R))**2)
equal('vacuum curvature differential invariant', invariant(vacuum_R, lambda v: s.diff(v, x)))
equal('constant curvature null control', invariant(2 * lam, lambda v: s.diff(v, x)))
unequal('nonvacuum cubic inverse control', invariant(x**-3, lambda v: s.diff(v, x)))

# Original Oily Gamma-limit base. The radial coordinate satisfies dx/dy.
y, c = s.symbols('y c', positive=True)
R = 2 * c * y / (y**2 - c)**2
Dx = lambda v: s.simplify(s.diff(v, y) / s.sqrt(1 - c / y**2))
oily_I = invariant(R, Dx)
polynomial = -c**4 + 105*c**3*y**2 + 141*c**2*y**4 + 615*c*y**6 + 36*y**8
expected_I = 4*c**2*y**2*polynomial/(y**2-c)**10
equal('Oily obstruction polynomial', oily_I, expected_I)
equal('strictly decreasing native scalar', s.diff(R, y),
      -2*c*(3*y**2+c)/(y**2-c)**3)
# On y^2 > c > 0, positivity is certified by polynomial translation.
z = s.symbols('z', positive=True)
translated = s.Poly(s.expand(polynomial.subs(y**2, c+z)), c, z)
assert all(coefficient > 0 for coefficient in translated.coeffs())
checks.append('Oily obstruction positive coefficient certificate')
equal('flat c=0 null limit', expected_I.subs(c, 0), 0)

# Positive 3D vacuum controls, contracted directly (including charged case).
for eps in (-1, 1):
    f0 = -lam*x**2 + eps*q**2/(4*x**2) + 3
    a0 = -q/(2*x**2)
    G0 = s.Matrix([[-f0+eps*x**2*a0**2, 0, eps*x**2*a0],
                   [0, 1/f0, 0], [eps*x**2*a0, 0, eps*x**2]])
    _, ric0, _ = curvature(G0, (t, x, theta))
    for i in range(3):
        for j in range(3):
            equal(f'charged vacuum positive control eps={eps} {i}{j}',
                  ric0[i, j], 2*lam*G0[i, j])

print(json.dumps({
    'status': 'EXACT_SYMBOLIC_CHECKS_PASSED',
    'sympy_version': s.__version__,
    'check_count': len(checks),
    'checks': checks,
    'direct_tensor_scalar': tensor_scalars,
    'oily_invariant': str(expected_I),
    'positivity_certificate': str(translated.as_expr()),
    'boundary': 'Declared circle invariant 3D vacuum ansatz only; no physical GR or pi normality proof.',
}, indent=2, sort_keys=True))

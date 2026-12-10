"""Exact symbolic checks of the inverse Oily dilaton completion.

No numeric curvature fit, physical identification, or normality test.
Run from any working directory.  Requires SymPy.
"""
import json
import sympy as s


def geometry(metric, coordinates):
    """Compute connection and Ricci directly from the metric."""
    n = len(coordinates)
    inv = metric.inv()
    gamma = [[[s.simplify(sum(inv[a, d] * (
        s.diff(metric[d, c], coordinates[b])
        + s.diff(metric[d, b], coordinates[c])
        - s.diff(metric[b, c], coordinates[d])) / 2
        for d in range(n))) for c in range(n)] for b in range(n)]
        for a in range(n)]
    ricci = s.zeros(n)
    for b in range(n):
        for d in range(n):
            ricci[b, d] = s.simplify(sum(
                s.diff(gamma[a][d][b], coordinates[a])
                - s.diff(gamma[a][a][b], coordinates[d])
                + sum(gamma[a][a][j]*gamma[j][d][b]
                      - gamma[a][d][j]*gamma[j][a][b]
                      for j in range(n))
                for a in range(n)))
    scalar = s.simplify(sum(inv[a, b]*ricci[a, b]
                            for a in range(n) for b in range(n)))
    return inv, gamma, ricci, scalar


counts = {}


def check(label, expression):
    assert s.simplify(expression) == 0, (label, s.simplify(expression))
    counts[label] = counts.get(label, 0) + 1


def reject(label, expression):
    assert s.simplify(expression) != 0, label
    counts[label] = counts.get(label, 0) + 1


def main():
    t, x = s.symbols('t x', real=True)
    f = s.Function('f')(x)
    metric = s.diag(-f, 1/f)
    inv, gamma, ricci, scalar = geometry(metric, (t, x))
    check('generic_scalar', scalar+s.diff(f, x, 2))
    for a in range(2):
        for b in range(2):
            check('two_dimensional_einstein_zero', ricci[a, b]-scalar*metric[a, b]/2)
    hess = s.Matrix(2, 2, lambda a, b: -gamma[1][a][b])
    box = s.simplify(sum(inv[a, b]*hess[a, b]
                         for a in range(2) for b in range(2)))
    V = s.diff(f, x)
    check('generic_box', box-V)
    check('generic_dilaton_equation', scalar+s.diff(V, x))
    for a in range(2):
        for b in range(2):
            check('generic_metric_equations', metric[a, b]*box-hess[a, b]-metric[a, b]*V/2)
    alpha, beta = s.symbols('alpha beta', nonzero=True)
    check('flat_linear_control', scalar.subs(f, alpha*x+beta).doit())
    # A potential constant is invisible to the scalar equation; the tensor
    # equation must reject it.  This is a mutation control, not another proof.
    eta = s.symbols('eta', nonzero=True)
    check('constant_mutation_scalar_is_blind', scalar+s.diff(V+eta, x))
    for a in range(2):
        reject('constant_mutation_metric_rejected',
               metric[a, a]*box-hess[a, a]-metric[a, a]*(V+eta)/2)
        reject('sign_mutation_metric_rejected',
               metric[a, a]*box-hess[a, a]+metric[a, a]*V/2)

    # Independent coordinate calculation: do not call R=-f'' here.
    y, c, charge = s.symbols('y c charge', positive=True)
    Q = 1-c/y**2
    fy = 2*y-charge
    gy = s.diag(-fy, Q/fy)
    inv_y, gamma_y, ricci_y, scalar_y = geometry(gy, (t, y))
    expected = 2*c*y/(y*y-c)**2
    check('oily_direct_curvature', scalar_y-expected)
    # Phi=x(y), supplied by its independently differentiated first derivative.
    xp = s.sqrt(y*y-c)/y
    xpp = s.diff(xp, y)
    hess_y = s.Matrix(2, 2, lambda a, b:
                       (xpp if a == b == 1 else 0)-gamma_y[1][a][b]*xp)
    box_y = s.simplify(sum(inv_y[a, b]*hess_y[a, b]
                           for a in range(2) for b in range(2)))
    Vy = 2*y/s.sqrt(y*y-c)
    check('oily_box', box_y-Vy)
    check('oily_dilaton_equation', scalar_y+s.diff(Vy, y)/xp)
    for a in range(2):
        for b in range(2):
            check('oily_metric_equations', gy[a, b]*box_y-hess_y[a, b]-gy[a, b]*Vy/2)
            check('oily_einstein_zero', ricci_y[a, b]-scalar_y*gy[a, b]/2)
    norm_phi = s.simplify(inv_y[1, 1]*xp*xp)
    check('conserved_charge_value', 2*y-norm_phi-charge)
    check('conserved_charge_derivative', s.diff(2*y-norm_phi, y))
    # Primitive x(y): the domain y>sqrt(c) is declared, not inferred by a fit.
    primitive = s.sqrt(y*y-c)-s.sqrt(c)*s.acos(s.sqrt(c)/y)
    check('radial_primitive', s.diff(primitive, y)-xp)
    # Horizon family C=2y_H; all differentials parameterized by y_H.
    temperature = Vy/(4*s.pi)
    entropy_derivative = 2*s.pi*xp
    check('first_law_differential', temperature*entropy_derivative-1)
    r = s.symbols('r', integer=True, positive=True)
    native_y = (2*r-1)/2
    check('native_surface_gravity_squared',
          (y*y/(y*y-c)).subs({y:native_y,c:r*(r-1)})-(2*r-1)**2)
    check('native_horizon_discriminant', (2*r-1)**2-4*r*(r-1)-1)
    print(json.dumps({
        'status':'EXACT_SYMBOLIC_CHECKS_PASSED',
        'sympy_version':s.__version__,
        'counts':counts,
        'total_checks':sum(counts.values()),
        'metric_domain':'y > sqrt(r(r-1)), r >= 2; static chart excludes f=0',
        'action_status':'inverse-designed local 2D dilaton completion',
        'physical_identification':False,
        'pi_normality_proved':False,
    }, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()

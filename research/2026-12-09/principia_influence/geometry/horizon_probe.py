#!/usr/bin/env python3
"""Exact checks for the Oily Gamma-limit Killing horizon.

Run from any directory. Requires SymPy. Writes only JSON to stdout; the caller
may preserve it as horizon_receipt.json. This is symbolic/finite verification,
not a replacement for the proofs in HORIZON.md.
"""

import json
import platform

import sympy as s


def geometry(metric, coords):
    """Compute connection, Ricci and scalar directly from metric components."""
    n = len(coords)
    inverse = metric.inv().applyfunc(s.simplify)
    gamma = [
        [
            [
                s.simplify(sum(
                    inverse[a, d] * (
                        s.diff(metric[d, c], coords[b])
                        + s.diff(metric[d, b], coords[c])
                        - s.diff(metric[b, c], coords[d])
                    ) for d in range(n)
                ) / 2)
                for c in range(n)
            ] for b in range(n)
        ] for a in range(n)
    ]
    ricci = s.zeros(n)
    for b in range(n):
        for d in range(n):
            ricci[b, d] = s.simplify(sum(
                s.diff(gamma[a][b][d], coords[a])
                - s.diff(gamma[a][b][a], coords[d])
                + sum(
                    gamma[a][a][e] * gamma[e][b][d]
                    - gamma[a][d][e] * gamma[e][b][a]
                    for e in range(n)
                ) for a in range(n)
            ))
    scalar = s.factor(sum(inverse[a, b] * ricci[a, b]
                          for a in range(n) for b in range(n)))
    return inverse, gamma, ricci, scalar


def main():
    tau, y = s.symbols("tau y", real=True)
    r = s.symbols("r", positive=True)
    a = 2 * r - 1
    c = r * (r - 1)
    h = a / 2
    e = a - 2 * y
    f = 1 - (r - 1) / y
    g = (r - 1) / y**2
    metric = s.Matrix([[e, f], [f, g]])
    inv, gamma, ricci, scalar = geometry(metric, [tau, y])
    checks = {}

    def zero(name, expression):
        expression = s.simplify(expression)
        assert expression == 0, (name, expression)
        checks[name] = True

    def matrix_zero(name, expression):
        for v in expression:
            assert s.simplify(v) == 0, (name, v)
        checks[name] = True

    zero("determinant", metric.det() - (c / y**2 - 1))
    zero("horizon_gap_squared", h**2 - c - s.Rational(1, 4))
    zero("horizon_norm", e.subs(y, h))
    zero("horizon_normal_null", inv[1, 1].subs(y, h))
    zero("horizon_nondegenerate", metric.det().subs(y, h) + 1 / a**2)
    zero("horizon_dual_normal", f.subs(y, h) - 1 / a)
    zero("connection_surface_gravity", gamma[0][0][0].subs(y, h) - a)
    zero("horizon_geodesic", gamma[1][0][0].subs(y, h))
    matrix_zero("killing_equation", metric.diff(tau))

    expected_scalar = 2 * c * y / (c - y**2)**2
    zero("direct_scalar_curvature", scalar - expected_scalar)
    zero("finite_horizon_curvature", scalar.subs(y, h) - 16 * c * a)
    matrix_zero("two_dimensional_einstein_tensor", ricci - scalar * metric / 2)

    # Independent coordinate computation: eliminate cross term, introduce x,
    # and differentiate lapse E with respect to x (dx/dy = sqrt(-det g)).
    jac = s.Matrix([[1, -f/e], [0, 1]])
    matrix_zero("static_diagonalization", jac.T * metric * jac
                - s.diag(e, metric.det()/e))
    q = s.sqrt(y*y-c)
    dxdy = q/y
    lapse_x = s.diff(e, y)/dxdy
    lapse_xx = s.diff(lapse_x, y)/dxdy
    zero("static_curvature_crosscheck", lapse_xx - expected_scalar)
    # q(h)=1/2 for r>1, where h>0.
    zero("static_surface_gravity", (-lapse_x/2).subs(q, s.Rational(1, 2)).subs(y, h)-a)

    # Native first-order deformation. epsilon=e^{-tau}; d(epsilon)/d(tau)=-epsilon.
    eps, d, b = s.symbols("epsilon D b", real=True)
    native_e = e - 2*r*d*eps
    norm_curve = h-r*d*eps
    norm_curve_velocity = r*d*eps
    norm_tangent = (native_e+2*f*norm_curve_velocity+g*norm_curve_velocity**2).subs(y,norm_curve)
    zero("native_norm_zero_curve_not_null_coefficient",
         s.diff(norm_tangent, eps).subs(eps, 0)-2*r*d/a)
    null_curve = h-h*d*eps
    null_velocity = h*d*eps
    null_tangent = (native_e+2*f*null_velocity+g*null_velocity**2).subs(y,null_curve)
    zero("native_null_curve_first_order", s.diff(null_tangent, eps).subs(eps,0))
    generic_curve = h+b*eps
    generic_velocity = -b*eps
    residual = (native_e+2*f*generic_velocity+g*generic_velocity**2).subs(y,generic_curve)
    first = s.factor(s.diff(residual,eps).subs(eps,0))
    zero("unique_first_order_null_coefficient", s.solve(first,b)[0]+h*d)

    # An independently solvable finite-clock control: rho(v)=v^(r-1)e^(-Dv).
    # Translation M=N+D reduces it exactly to the Gamma metric. Its horizon
    # in the original y=Nv coordinates is H*N/(N+D), to all orders.
    n = s.symbols("N",positive=True)
    shifted_e = r*n*n/(n+d)**2-2*y+r-1
    shifted_horizon = h*n/(n+d)
    shifted_velocity = n*s.diff(shifted_horizon,n)
    zero("shifted_gamma_exact_null_curve",
         (shifted_e+2*f*shifted_velocity+g*shifted_velocity**2).subs(y,shifted_horizon))
    zero("shifted_gamma_first_displacement",
         s.limit(n*(shifted_horizon-h),n,s.oo)+h*d)
    shifted_norm_zero = (r*n*n/(n+d)**2+r-1)/2
    zero("shifted_gamma_norm_null_gap",
         s.limit(n*(shifted_horizon-shifted_norm_zero),n,s.oo)-d/2)

    # Positive controls at native lag orders. Fractions, not floating tolerances.
    cases = []
    for rr in range(2, 9):
        hh = h.subs(r,rr)
        det_h = s.factor(metric.det().subs({r:rr,y:hh}))
        curv_h = s.factor(scalar.subs({r:rr,y:hh}))
        assert det_h < 0 and curv_h > 0
        cases.append({"r":rr,"horizon_y":str(hh),
                      "det_at_horizon":str(det_h),"scalar_at_horizon":str(curv_h),
                      "surface_gravity":str(a.subs(r,rr))})

    # Null control: a regular Killing horizon can occur in a flat metric.
    flat = metric.subs(r,1)
    _, fg, _, fs = geometry(flat,[tau,y])
    zero("flat_control_curvature",fs)
    zero("flat_control_horizon",flat[0,0].subs(y,s.Rational(1,2)))
    zero("flat_control_surface_gravity",fg[0][0][0].subs(y,s.Rational(1,2))-1)

    # Mutation control: reversing the cross term reverses oriented surface
    # gravity. A verifier that merely squares kappa would miss this mutation.
    mutated = s.Matrix([[e,-f],[-f,g]])
    _, mg, _, _ = geometry(mutated,[tau,y])
    mutant_kappa = s.factor(mg[0][0][0].subs(y,h))
    zero("cross_term_mutation_has_opposite_orientation",mutant_kappa+a)
    assert s.simplify(mutant_kappa-a) != 0
    checks["cross_term_mutation_rejected_by_oriented_formula"] = True

    # The tempting seam=horizon identification is a wrong assertion, tested
    # here without using approximate square roots.
    assert s.simplify(h*h-c) != 0
    checks["seam_equals_horizon_mutation_rejected"] = True

    print(json.dumps({
        "status":"VERIFIED_FINITE / exact symbolic identities",
        "python":platform.python_version(),"sympy":s.__version__,
        "domain":"r>1; native r=m+2 with m>=0; y>sqrt(r(r-1))",
        "checks":checks,"check_count":len(checks),"positive_controls":cases,
        "native_first_order_null_coefficient":str(-h*d),
        "scope":"No numerical native-horizon solve, global event-horizon classification, physical field equations, thermodynamic entropy, or pi-normality proof. Terminal-ODE existence is an analytic argument in HORIZON.md."
    },indent=2,sort_keys=True))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact algebra plus explicitly non-certified numerical corner diagnostics.

Run from any directory. Only writes corner_receipt.json next to this script.
The manuscript supplies the universal proofs; this is not a proof assistant.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import mpmath as mp
import sympy as sp


HERE = Path(__file__).resolve().parent
CHECKS: list[dict[str, str]] = []


def zero(label, expr):
    value = sp.simplify(expr)
    if value != 0:
        raise AssertionError(f"{label}: {value}")
    CHECKS.append({"name": label, "result": "exact zero"})


def nonzero(label, expr):
    value = sp.simplify(expr)
    if value == 0:
        raise AssertionError(f"{label}: mutation survived")
    CHECKS.append({"name": label, "result": "exact nonzero", "residual": str(value)})


def ricci_scalar(g, coords):
    """Contract the defining connection, Riemann and Ricci formulae."""
    inv = g.inv()
    dim = len(coords)
    gamma = [
        [
            [
                sp.simplify(
                    sum(
                        inv[i, k]
                        * (
                            sp.diff(g[k, l], coords[j])
                            + sp.diff(g[k, j], coords[l])
                            - sp.diff(g[j, l], coords[k])
                        )
                        for k in range(dim)
                    )
                    / 2
                )
                for l in range(dim)
            ]
            for j in range(dim)
        ]
        for i in range(dim)
    ]
    ric = sp.zeros(dim)
    for j in range(dim):
        for l in range(dim):
            ric[j, l] = sp.simplify(
                sum(
                    sp.diff(gamma[i][l][j], coords[i])
                    - sp.diff(gamma[i][i][j], coords[l])
                    + sum(
                        gamma[i][i][k] * gamma[k][l][j]
                        - gamma[i][l][k] * gamma[k][i][j]
                        for k in range(dim)
                    )
                    for i in range(dim)
                )
            )
    scalar = sp.simplify(sum(inv[i, j] * ric[i, j] for i in range(dim) for j in range(dim)))
    return gamma, ric, scalar


def symbolic_checks():
    a, x, z = sp.symbols("a x z", positive=True)
    A, C = sp.Function("A")(a), sp.Function("C")(x)
    g = sp.Matrix([[A, 1], [1, C]])
    gamma, ric, scalar = ricci_scalar(g, (a, x))
    target = sp.diff(A, a) * sp.diff(C, x) / (2 * (A * C - 1) ** 2)
    zero("generic direct Ricci contraction", scalar - target)
    zero("generic Einstein tensor 00", ric[0, 0] - scalar * g[0, 0] / 2)
    zero("generic Einstein tensor 01", ric[0, 1] - scalar * g[0, 1] / 2)
    zero("generic Einstein tensor 11", ric[1, 1] - scalar * g[1, 1] / 2)
    zero("mixed Christoffel 0", gamma[0][0][1])
    zero("mixed Christoffel 1", gamma[1][0][1])
    flat_g = sp.Matrix([[0, 1], [1, C]])
    _, _, flat_scalar = ricci_scalar(flat_g, (a, x))
    zero("unnormalized flat metric control", flat_scalar)

    alpha = sp.atanh(sp.sqrt(1 - z))
    H = -2 * sp.log((1 + sp.sqrt(1 - z)) / 2)
    density = 1 / (2 * (1 - z) ** sp.Rational(3, 2))
    alpha_mixed = sp.diff(z * sp.diff(alpha, z), z)
    H_mixed = sp.diff(z * sp.diff(H, z), z)
    zero("rapidity density identity", -2 * alpha_mixed - density)
    zero("regular primitive density identity", H_mixed - density)
    nonzero("rapidity sign mutation rejected", 2 * alpha_mixed - density)
    nonzero("rapidity missing factor mutation rejected", -alpha_mixed - density)
    zero("primitive gauge differs only by log z", sp.diff(H + 2 * alpha + sp.log(z), z))

    phi = sp.Function("Phi")(a, x)
    h = sp.Function("H")(a, x)
    zero(
        "weighted action product-rule identity",
        phi * sp.diff(h, a, x)
        - sp.diff(phi * sp.diff(h, x), a)
        + sp.diff(sp.diff(phi, a) * h, x)
        - sp.diff(phi, a, x) * h,
    )
    uv, vv, wv = sp.symbols("u v w")
    fisher = sp.Matrix([[uv, vv], [vv, wv]])
    jac = sp.Matrix([[8, 8, -8], [0, 0, 1]])
    pulled = jac.T * fisher * jac
    zero("Fisher pullback determinant", pulled.det())
    for row in pulled * sp.Matrix([1, -1, 0]):
        zero("Fisher null extrusion component", row)
    zero("Fisher rank-two minor", pulled.extract([0, 2], [0, 2]).det() - 64 * fisher.det())

    # Direct, exact source reconstruction from the original pole data.
    R4 = 4 / a - 2 / (a + 3) - 1 / (a + 4) - 1 / (a + 5)
    R3 = sp.Rational(23, 6) / a - sp.Rational(1, 3) / (a + 3) - sp.Rational(7, 2) / (a + 4)
    zero("exact missing-pole rational source", R4 - R3 - 10 / (a * (a + 3) * (a + 4) * (a + 5)))
    Q4 = 4 - 2 * sp.exp(-3 * x) - sp.exp(-4 * x) - sp.exp(-5 * x)
    Q3 = sp.Rational(23, 6) - sp.exp(-3 * x) / 3 - sp.Rational(7, 2) * sp.exp(-4 * x)
    log_ratio_series = sp.series(sp.log(Q4 / Q3), x, 0, 4).removeO()
    zero("density ratio quadratic coefficient", log_ratio_series.coeff(x, 2) - sp.Rational(1, 9))
    zero("density ratio cubic coefficient", log_ratio_series.coeff(x, 3) + sp.Rational(31, 270))
    zero("source curvature C gap", sp.limit(-sp.diff(sp.log(Q4 / Q3), x, 2), x, 0) + sp.Rational(2, 9))
    variance_limits = []
    for j in range(3):
        r = j + 2
        Z4 = sum((-1) ** ell * sp.binomial(j, ell) * R4.subs(a, a + 8 * ell) for ell in range(j + 1))
        Z3 = sum((-1) ** ell * sp.binomial(j, ell) * R3.subs(a, a + 8 * ell) for ell in range(j + 1))
        Aj4 = sp.diff(sp.log(Z4), a, 2)
        Aj3 = sp.diff(sp.log(Z3), a, 2)
        leading = sp.limit(a**4 * (Aj4 - Aj3), a, sp.oo)
        zero(f"grade {j} exact variance-gap coefficient", leading - sp.Rational(2, 3) * r * (r + 1))
        variance_limits.append({"j": j, "a4_variance_gap_limit": str(leading)})

    r, y = sp.symbols("r y", positive=True)
    c = r * (r - 1)
    z_gap_coefficient = sp.Rational(2, 9) * r * (3 * (r**2 - 1) / y**2 - 1)
    alpha_derivative = -1 / (2 * (c / y**2) * sp.sqrt(1 - c / y**2))
    alpha_gap = (y**2 - 3 * (r**2 - 1)) / (9 * (r - 1) * sp.sqrt(1 - c / y**2))
    zero("rapidity-gap coefficient transport", z_gap_coefficient * alpha_derivative - alpha_gap)
    zero("blind-curve numerator", (y**2 - 3 * (r**2 - 1)).subs(y**2, 3 * (r**2 - 1)))
    nonzero("false zero source gap rejected", alpha_gap.subs({r: 3, y: 6}))
    nonzero("false seam equals blind curve rejected", (3 * (r**2 - 1) - c).subs(r, 3))

    # Exact counterchecks for the two overly simple dilaton choices.
    gamma_metric = sp.Matrix([[3 / a**2, 1], [1, 2 / x**2]])
    gg, _, RR = ricci_scalar(gamma_metric, (a, x))
    nonzero("clock-only Phi=a vacuum mutation", (-gg[0][1][1]).subs({a: 1, x: 3}))
    nonzero("Phi=S,V=2 scalar equation mutation", RR.subs({a: 1, x: 3}))

    # An exact Gamma cell tiling identity without transcendental evaluation.
    corners = sp.Matrix(3, 4, lambda i, j: sp.Symbol(f"b{i}{j}"))
    cells = sum(
        -(corners[i + 1, j + 1] - corners[i + 1, j] - corners[i, j + 1] + corners[i, j])
        for i in range(2)
        for j in range(3)
    )
    outside = -(corners[2, 3] - corners[2, 0] - corners[0, 3] + corners[0, 0])
    zero("six-cell exact corner cancellation", cells - outside)
    return {"variance_gap_exact_samples": variance_limits, "log_density_ratio_series": str(log_ratio_series)}


SOURCES = {
    4: [(0, (4, 1)), (3, (-2, 1)), (4, (-1, 1)), (5, (-1, 1))],
    3: [(0, (23, 6)), (3, (-1, 3)), (4, (-7, 2))],
}


def z_derivative(source, j, a, order):
    ans = mp.mpf("0")
    for ell in range(j + 1):
        for d, (num, den) in SOURCES[source]:
            ans += (-1) ** ell * mp.binomial(j, ell) * (mp.mpf(num) / den) / (a + 8 * ell + d) ** (order + 1)
    return ans * (-1) ** order * mp.factorial(order)


def avar(source, j, a):
    zs = [z_derivative(source, j, a, k) for k in range(4)]
    A = zs[2] / zs[0] - (zs[1] / zs[0]) ** 2
    Ap = zs[3] / zs[0] - 3 * zs[2] * zs[1] / zs[0] ** 2 + 2 * zs[1] ** 3 / zs[0] ** 3
    return A, Ap


def cshape(source, j, x):
    qs = []
    for k in range(4):
        qs.append(sum((mp.mpf(num) / den) * (-d) ** k * mp.exp(-d * x) for d, (num, den) in SOURCES[source]))
    C = (qs[1] / qs[0]) ** 2 - qs[2] / qs[0]
    Cp = 3 * qs[1] * qs[2] / qs[0] ** 2 - 2 * qs[1] ** 3 / qs[0] ** 3 - qs[3] / qs[0]
    ex = mp.exp(8 * x)
    em1 = mp.expm1(8 * x)
    C += j * 64 * ex / em1**2
    Cp -= j * 512 * ex * (ex + 1) / em1**3
    return C, Cp


def rapidity(source, j, a, x):
    A, _ = avar(source, j, a)
    C, _ = cshape(source, j, x)
    z = A * C
    if not 0 < z < 1:
        raise AssertionError(f"point outside Lorentzian patch: {z}")
    return mp.acosh(1 / mp.sqrt(z))


def numstr(x):
    return mp.nstr(x, 24)


def numerical_diagnostics():
    mp.mp.dps = 80
    nodes, weights = mp.gauss_quadrature(32, "legendre")
    diagnostics = {"arithmetic": "mpmath 80 decimal digits; 32 by 32 Gauss-Legendre cells; not interval-certified", "corner_cells": [], "source_gap_holdouts": []}
    for source, j in [(4, 0), (4, 2), (3, 1)]:
        a0, a1 = mp.mpf(9), mp.mpf(17)
        x0, x1 = mp.mpf("0.8"), mp.mpf("1.2")

        avec = [avar(source, j, (a0 + a1) / 2 + (a1 - a0) * n / 2) for n in nodes]
        cvec = [cshape(source, j, (x0 + x1) / 2 + (x1 - x0) * n / 2) for n in nodes]
        bulk = mp.mpf("0")
        for ii, (A, Ap) in enumerate(avec):
            for jj, (C, Cp) in enumerate(cvec):
                if not 0 < A * C < 1:
                    raise AssertionError("quadrature left declared domain")
                bulk += weights[ii] * weights[jj] * Ap * Cp / (4 * (1 - A * C) ** mp.mpf("1.5"))
        bulk *= (a1 - a0) * (x1 - x0) / 4
        corner = -(rapidity(source, j, a1, x1) - rapidity(source, j, a1, x0) - rapidity(source, j, a0, x1) + rapidity(source, j, a0, x0))
        residual = abs(bulk - corner)
        if residual > mp.mpf("1e-35"):
            raise AssertionError(f"corner quadrature mismatch: {residual}")
        diagnostics["corner_cells"].append({"source": source, "j": j, "a_interval": [9, 17], "x_interval": ["0.8", "1.2"], "bulk": numstr(bulk), "corner": numstr(corner), "absolute_residual": numstr(residual)})

    # Declared fresh regimes: j=0,1,3 and late clocks; no parameter fitting.
    for j in (0, 1, 3):
        r = j + 2
        seam = mp.sqrt(r * (r - 1))
        blind = mp.sqrt(3 * (r * r - 1))
        for kind, y in [("below_blind", (seam + blind) / 2), ("at_blind", blind), ("above_blind", blind + 1)]:
            predicted = (y**2 - 3 * (r * r - 1)) / (9 * (r - 1) * mp.sqrt(1 - r * (r - 1) / y**2))
            rows = []
            for aa in (256, 1024, 4096):
                a = mp.mpf(aa)
                scaled = a * a * (rapidity(4, j, a, y / a) - rapidity(3, j, a, y / a))
                rows.append({"a": aa, "a_squared_rapidity_gap": numstr(scaled), "residual_to_limit": numstr(scaled - predicted)})
            if kind != "at_blind":
                last = mp.mpf(rows[-1]["a_squared_rapidity_gap"])
                if mp.sign(last) != mp.sign(predicted):
                    raise AssertionError("off-blind sign control failed")
            if abs(mp.mpf(rows[-1]["residual_to_limit"])) >= abs(mp.mpf(rows[0]["residual_to_limit"])):
                raise AssertionError("late-clock convergence diagnostic failed")
            diagnostics["source_gap_holdouts"].append({"j": j, "position": kind, "y": numstr(y), "predicted_limit": numstr(predicted), "observations": rows})
    return diagnostics


def main():
    exact = symbolic_checks()
    print(f"Exact symbolic checks passed: {len(CHECKS)}", flush=True)
    numerical = numerical_diagnostics()
    receipt = {
        "status": "PASS",
        "scope": "Exact symbolic checks supplement manuscript proofs; numerical rows are diagnostics, not certified bounds.",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "sympy_version": sp.__version__,
        "mpmath_version": mp.__version__,
        "exact_check_count": len(CHECKS),
        "exact_checks": CHECKS,
        "exact_source_data": exact,
        "numerical_diagnostics": numerical,
    }
    output = HERE / "corner_receipt.json"
    output.write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps({"status": receipt["status"], "exact_check_count": len(CHECKS), "corner_cells": len(numerical["corner_cells"]), "source_gap_holdouts": len(numerical["source_gap_holdouts"]), "receipt": str(output), "script_sha256": receipt["script_sha256"]}, indent=2))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact three-sector Ward and 3D Einstein-matter checks.

All checks are symbolic/rational. The manuscript supplies the general proofs;
this script does not certify physical applicability or universal novelty.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
CHECKS = []


def zero(name, expr):
    result = sp.simplify(expr)
    if result != 0:
        raise AssertionError(f"{name}: {result}")
    CHECKS.append({"name": name, "result": "exact zero"})


def nonzero(name, expr):
    result = sp.simplify(expr)
    if result == 0:
        raise AssertionError(f"{name}: false mutation was not rejected")
    CHECKS.append({"name": name, "result": "exact nonzero", "residual": str(result)})


def connection(metric, coordinates):
    inv = sp.simplify(metric.inv())
    n = len(coordinates)
    gamma = [
        [
            [
                sp.simplify(
                    sum(
                        inv[i, ell]
                        * (
                            sp.diff(metric[ell, k], coordinates[j])
                            + sp.diff(metric[ell, j], coordinates[k])
                            - sp.diff(metric[j, k], coordinates[ell])
                        )
                        for ell in range(n)
                    )
                    / 2
                )
                for k in range(n)
            ]
            for j in range(n)
        ]
        for i in range(n)
    ]
    return inv, gamma


def ricci(metric, coordinates):
    inv, gamma = connection(metric, coordinates)
    n = len(coordinates)
    result = sp.zeros(n)
    for j in range(n):
        for k in range(n):
            result[j, k] = sp.simplify(
                sum(
                    sp.diff(gamma[i][j][k], coordinates[i])
                    - sp.diff(gamma[i][j][i], coordinates[k])
                    + sum(
                        gamma[i][i][ell] * gamma[ell][j][k]
                        - gamma[i][k][ell] * gamma[ell][j][i]
                        for ell in range(n)
                    )
                    for i in range(n)
                )
            )
    return inv, gamma, result


def ward_checks():
    tau, x = sp.symbols("tau x", real=True)
    ff = sp.Function("f")(x)
    metric = sp.diag(-ff, 1 / ff)
    coordinates = (tau, x)
    inv, gamma = connection(metric, coordinates)
    phi = [sp.Function(label)(tau, x) for label in ("O", "T", "R")]
    vals = sp.symbols("o s z")
    W = (vals[0] - vals[1]) ** 2 / 2 + (vals[1] - vals[2]) ** 2 / 2 + sp.prod(vals) ** 2 / 2
    replace = dict(zip(vals, phi))
    interaction = W.subs(replace)
    Wi = [sp.diff(W, v).subs(replace) for v in vals]

    def divergence(lower):
        mixed = inv * lower
        return [
            sp.simplify(
                sum(
                    sp.diff(mixed[a, b], coordinates[a])
                    + sum(gamma[a][a][d] * mixed[d, b] - gamma[d][a][b] * mixed[a, d] for d in range(2))
                    for a in range(2)
                )
            )
            for b in range(2)
        ]

    def box(field):
        return sp.simplify(
            sum(
                inv[a, b]
                * (sp.diff(field, coordinates[a], coordinates[b]) - sum(gamma[c][a][b] * sp.diff(field, coordinates[c]) for c in range(2)))
                for a in range(2)
                for b in range(2)
            )
        )

    stress = []
    euler = []
    for i, field in enumerate(phi):
        gradient = sp.Matrix([sp.diff(field, coordinate) for coordinate in coordinates])
        kinetic = (gradient.T * inv * gradient)[0]
        potential = sp.Rational(i + 1, 2) * field**2
        Ti = gradient * gradient.T - metric * (kinetic / 2 + potential)
        Ei = box(field) - (i + 1) * field - Wi[i]
        stress.append(Ti)
        euler.append(Ei)
        div = divergence(Ti)
        for b in range(2):
            zero(f"sector {i} off-shell curved Ward component {b}", div[b] - (Ei + Wi[i]) * gradient[b])
    total = sum(stress, sp.zeros(2)) - metric * interaction
    divtotal = divergence(total)
    for b in range(2):
        zero(f"total off-shell curved Ward component {b}", divtotal[b] - sum(euler[i] * sp.diff(phi[i], coordinates[b]) for i in range(3)))
    a0, a1 = sp.symbols("alpha_O alpha_T")
    allocated = [stress[i] - aa * metric * interaction for i, aa in enumerate((a0, a1, 1 - a0 - a1))]
    for i in range(2):
        for j in range(2):
            zero(f"interaction allocation total component {i}{j}", sum(v[i, j] for v in allocated) - total[i, j])

    # Exact instantaneous homogeneous test with a nonnegative coupling.
    o, s, z = vals
    W_chain = (o - s) ** 2 / 2 + (s - z) ** 2 / 2
    point = {o: 1, s: 0, z: 0}
    velocities = sp.Matrix([0, 1, 0])
    forces = sp.Matrix([-sp.diff(W_chain, v).subs(point) for v in vals])
    free_rates = sp.Matrix([velocities[i] * forces[i] for i in range(3)])
    Wdot = sum(sp.diff(W_chain, vals[i]).subs(point) * velocities[i] for i in range(3))
    zero("actual coupled energy conservation", sum(free_rates) + Wdot)
    nonzero("separate free energy conservation mutation", free_rates[1])
    nonzero("omitted interaction energy mutation", sum(free_rates))
    allocation_O = free_rates + sp.Matrix([Wdot, 0, 0])
    allocation_T = free_rates + sp.Matrix([0, Wdot, 0])
    zero("allocation O total conservation", sum(allocation_O))
    zero("allocation T total conservation", sum(allocation_T))
    nonzero("allocation alters sector exchange", allocation_O[0] - allocation_T[0])
    frozen_rates = sp.Matrix([free_rates[0], 0, free_rates[2]])
    frozen_total_rate = sum(frozen_rates) + Wdot
    ward_time = -sp.diff(W_chain, s).subs(point) * velocities[1]
    zero("frozen talisman power matches Ward residual", frozen_total_rate + ward_time)
    nonzero("frozen talisman cannot conserve displayed stress", ward_time)
    return {
        "field_point": [1, 0, 0],
        "velocity": [0, 1, 0],
        "coupled_acceleration": list(map(str, forces)),
        "free_energy_rates": list(map(str, free_rates)),
        "interaction_energy_rate": str(Wdot),
        "allocated_to_O_rates": list(map(str, allocation_O)),
        "allocated_to_T_rates": list(map(str, allocation_T)),
        "frozen_total_energy_rate": str(frozen_total_rate),
        "frozen_Ward_time_covector": str(ward_time),
    }


def gravity_checks():
    tt, x, theta = sp.symbols("time x theta", real=True)
    xx = sp.symbols("x_positive", positive=True)
    f, P, b = (sp.Function(name)(x) for name in ("f", "Phi", "b"))
    metric = sp.Matrix([[-f + P**2 * b**2, 0, P**2 * b], [0, 1 / f, 0], [P**2 * b, 0, P**2]])
    inv, gamma, RR = ricci(metric, (tt, x, theta))
    zero("full 3D determinant", metric.det() + P**2)
    null = sp.Matrix([1 / f, 1, -b / f])
    horizontal_t = sp.Matrix([1, 0, -b])
    zero("horizontal radial vector is null", (null.T * metric * null)[0])
    zero("full 3D null Ricci contraction", (null.T * RR * null)[0] + sp.diff(P, x, 2) / P)
    time_ricci = (horizontal_t.T * RR * horizontal_t)[0]
    ratio_difference = -time_ricci / f - RR[2, 2] / P**2
    isotropy = 2 * f * sp.diff(P, x, 2) + sp.diff(f, x) * sp.diff(P, x) - sp.diff(f, x, 2) * P + 2 * P**3 * sp.diff(b, x) ** 2
    zero("full 3D isotropy equation", 2 * P * ratio_difference - isotropy)

    q, kk, Lam, UU, QQ = sp.symbols("q kappa Lambda U Q", real=True)
    maxwell_subs = {sp.diff(b, x, 2): -3 * q * sp.diff(P, x) / P**4, sp.diff(b, x): q / P**3}
    zero("full 3D mixed equation after constant charge", (RR[0, 2] - b * RR[2, 2]).subs(maxwell_subs))
    scalar_euler = -sp.diff(f, x, 2) - 2 * Lam + 3 * q**2 / (2 * P**4) - kk * f * QQ - 2 * kk * UU
    trace_euler = f * sp.diff(P, x, 2) + sp.diff(f, x) * sp.diff(P, x) + 2 * (Lam + kk * UU) * P + q**2 / (2 * P**3)
    wanted = 2 * f * sp.diff(P, x, 2) + sp.diff(f, x) * sp.diff(P, x) - sp.diff(f, x, 2) * P + 2 * q**2 / P**3
    zero("potential elimination and kinetic substitution", (P * scalar_euler + trace_euler).subs(QQ, -sp.diff(P, x, 2) / (kk * P)) - wanted)
    nonzero("twist sign mutation rejected", (wanted - (wanted - 4 * q**2 / P**3)).subs({q: 1, P: 1}))

    controls = []
    o, s, z = sp.symbols("o s z")
    comparison_models = [
        {
            "name": "charged vacuum regular horizon",
            "f": xx**2 - 5 + 1 / xx**2,
            "Phi": xx,
            "b": -1 / xx**2,
            "Lambda": -1,
            "fields": [sp.Integer(0)] * 3,
            "potential": sp.Integer(0),
        },
        {
            "name": "nonaffine regular horizon scalar",
            "f": xx - sp.sqrt(xx),
            "Phi": sp.sqrt(xx),
            "b": sp.Integer(0),
            "Lambda": 0,
            "fields": [sp.Integer(0), sp.Integer(0), sp.log(xx) / 2],
            "potential": -sp.exp(-2 * z) / 8,
        },
        {
            "name": "active three-sector positive potential",
            "f": sp.sqrt(xx),
            "Phi": xx ** sp.Rational(1, 4),
            "b": sp.Integer(0),
            "Lambda": 0,
            "fields": [sp.log(xx) / 4] * 3,
            "potential": sp.exp(-2 * (o + s + z)) / 32,
        },
    ]
    for model in comparison_models:
        subs = {f: model["f"].subs(xx, x), P: model["Phi"].subs(xx, x), b: model["b"].subs(xx, x)}
        # Replace into the independently contracted 3D Ricci tensor.
        Gc = metric.subs(subs).doit().subs(x, xx)
        Rc = RR.subs(subs).doit().subs(x, xx)
        fields = model["fields"]
        field_subs = dict(zip((o, s, z), fields))
        potential = sp.simplify(model["potential"].subs(field_subs))
        kinetic_tensor = sp.zeros(3)
        kinetic_tensor[1, 1] = sum(sp.diff(field, xx) ** 2 for field in fields)
        target = kinetic_tensor + 2 * (model["Lambda"] + potential) * Gc
        for i in range(3):
            for j in range(3):
                zero(f"{model['name']}: Einstein component {i}{j}", Rc[i, j] - target[i, j])
        scalar_residuals = []
        for i, field in enumerate(fields):
            box3 = sp.diff(model["Phi"] * model["f"] * sp.diff(field, xx), xx) / model["Phi"]
            Ui = sp.diff(model["potential"], (o, s, z)[i]).subs(field_subs)
            residual = sp.simplify(box3 - Ui)
            zero(f"{model['name']}: scalar equation {i}", residual)
            scalar_residuals.append(str(residual))
        zero(f"{model['name']}: radius concavity", sp.diff(model["Phi"], xx, 2) + model["Phi"] * sum(sp.diff(field, xx) ** 2 for field in fields))
        controls.append({"name": model["name"], "f": str(model["f"]), "Phi": str(model["Phi"]), "b": str(model["b"]), "potential_on_solution": str(potential), "Einstein_components_checked": 9, "scalar_residuals": scalar_residuals})

    active = comparison_models[-1]
    nonzero("active O-T mixed interaction", sp.diff(active["potential"], o, s).subs({o: 0, s: 0, z: 0}))
    for variable in (o, s, z):
        nonzero(f"active force for {variable}", sp.diff(active["potential"], variable).subs({o: 0, s: 0, z: 0}))
    active_subs = dict(zip((o, s, z), active["fields"]))
    wrong_unweighted_box = sp.diff(active["f"] * sp.diff(active["fields"][0], xx), xx)
    active_force = sp.diff(active["potential"], o).subs(active_subs)
    nonzero("missing matter radius multiplier mutation", (wrong_unweighted_box - active_force).subs(xx, 1))
    nonzero(
        "wrong kinetic sign in concavity mutation",
        (sp.diff(active["Phi"], xx, 2) - active["Phi"] * sum(sp.diff(field, xx) ** 2 for field in active["fields"])).subs(xx, 1),
    )

    # Exact source-horizon derivative and finite-budget algebra.
    a, y, c, PH = sp.symbols("a y c Phi_H", positive=True)
    deriv = lambda expr: sp.simplify(y * sp.diff(expr, y) / sp.sqrt(y**2 - c))
    f_oily = 2 * y - a
    f1, f2 = deriv(f_oily), deriv(deriv(f_oily))
    horizon_subs = {c: (a**2 - 1) / 4, y: a / 2}
    zero("Oily horizon first radial derivative", f1.subs(horizon_subs) - 2 * a)
    zero("Oily horizon second radial derivative", f2.subs(horizon_subs) + 4 * a * (a**2 - 1))
    slope = (-16 * c * a * PH - 2 * q**2 / PH**3) / (2 * a)
    zero("Oily relative radius slope", slope / PH + 8 * c + q**2 / (a * PH**4))
    budget = -PH / slope
    zero("Oily finite radial budget", budget - 1 / (8 * c + q**2 / (a * PH**4)))
    nonzero("universal positive horizon slope mutation", slope.subs({a: 3, c: 2, q: 0, PH: 1}))
    zero("rank two uncharged budget", budget.subs({a: 3, c: 2, q: 0, PH: 1}) - sp.Rational(1, 16))
    zero("rank three charged budget", budget.subs({a: 5, c: 6, q: 1, PH: 1}) - sp.Rational(5, 241))
    # The nonaffine control has a positive second derivative of f at its horizon.
    control = comparison_models[1]
    zero("nonaffine horizon f vanishes", control["f"].subs(xx, 1))
    zero("nonaffine horizon f prime", sp.diff(control["f"], xx).subs(xx, 1) - sp.Rational(1, 2))
    zero("nonaffine horizon f second prime", sp.diff(control["f"], xx, 2).subs(xx, 1) - sp.Rational(1, 4))
    zero("nonaffine horizon radius positive", control["Phi"].subs(xx, 1) - 1)
    return {
        "comparison_solutions": controls,
        "Oily_horizon": {"f_prime": "2*(2*r-1)", "f_second_prime": "-16*r*(r-1)*(2*r-1)", "radius_budget": "1/(8*r*(r-1)+q**2/((2*r-1)*Phi_H**4))", "uncharged_rank_2_budget": "1/16", "charged_rank_3_unit_radius_budget": "5/241"},
    }


def main():
    ward = ward_checks()
    print(f"Ward/allocation checks complete: {len(CHECKS)}", flush=True)
    gravity = gravity_checks()
    receipt = {
        "status": "PASS",
        "scope": "Exact symbolic identities and specified comparison solutions; manuscript proofs carry universal quantifiers. No source-derived physical action or normality claim.",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "sympy_version": sp.__version__,
        "exact_check_count": len(CHECKS),
        "checks": CHECKS,
        "energy_exchange_control": ward,
        "gravity_controls": gravity,
    }
    target = HERE / "gravity_receipt.json"
    target.write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "exact_check_count": len(CHECKS), "script_sha256": receipt["script_sha256"], "receipt": str(target)}, indent=2))


if __name__ == "__main__":
    main()

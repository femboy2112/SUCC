"""Exact finite checks of native BBP unit-difference closures and shell aliases."""

from fractions import Fraction as F
from math import comb, factorial, lcm, prod
import json


def corners(lags):
    """Polynomial coefficients of the original mixed lag operator."""
    coeffs = {0: 1}
    for a in lags:
        result = dict(coeffs)
        for j, w in coeffs.items():
            result[j+a] = result.get(j+a, 0) - w
        coeffs = result
    return coeffs


def kick(n):
    return F(4, 8*n-7) - F(2, 8*n-4) - F(1, 8*n-3) - F(1, 8*n-2)


def original_tail(n, terms):
    # Chronological four-pole tail, evaluated backward to avoid huge powers.
    result = F(0)
    for i in range(terms, 0, -1):
        result = (result + kick(n+i))/16
    return result


def beta_lane(n, extra_unit_lags, lane):
    # Integral t^(8n+lane) (1-t^8)^j dt by repeated beta integration.
    j = extra_unit_lags
    return F(8**j * factorial(j), prod(8*(n+i)+lane+1 for i in range(j+1)))


def native_bracket(n, lags, extra, terms=14):
    """Endpoint-integral route, independently from the chronological difference."""
    total = F(0)
    for i in range(terms):
        lane_mass = F(0)
        for step, weight in corners(lags).items():
            moment = sum(c*beta_lane(n+i+step, extra, p)
                         for p, c in ((0, 4), (3, -2), (4, -1), (5, -1)))
            lane_mass += weight * moment
        assert lane_mass > 0
        total += lane_mass / 16**(i+1)
    # The exact discarded integrand is (t^8/16)^terms times the full integrand.
    return total, total / (1-F(1, 16**terms))


def clock_jets():
    rows = []
    terms = 14
    for lags, d in [((), 2), ((1,), 2), ((1, 3), 3), ((2,), 4)]:
        r = 2 + len(lags)
        C = F(factorial(r-1)*prod(lags), 64)
        coeff = factorial(r+d-1)//factorial(r-1)
        D = F((r+d)*(7+8*(sum(lags)+d)), 16)
        for B in (17, 73, 257, 65537):
            k = round(B**(r+d)/C)
            worst = F(0)
            for n in (B, 3*B//2, 2*B-1):
                masses = [sum(w*original_tail(n+a+i, terms) for a,w in corners(lags).items())
                          for i in range(d+1)]
                layers = []
                for j in range(d+1):
                    low, high = native_bracket(n, lags, j, terms)
                    assert masses[0] == (-1)**j * low
                    layers.append(masses[0])
                    masses = [b-a for a, b in zip(masses, masses[1:])]
                shifted = [(-1)**j*native_bracket(n+1, lags, j, terms)[0]
                           for j in range(d)]
                assert all((k*shifted[j])%1 == (k*(layers[j]+layers[j+1]))%1 for j in range(d))
                target = coeff * F(B, n)**(r+d)
                error = max(abs(k*z-target) for z in (low, high))
                assert error <= target*(D/n + C/(2*B**(r+d)))
                worst = max(worst, error)
            if B == 65537:
                assert worst < F(1, 6)
            rows.append({"lags": lags, "jet_order": d, "B": B,
                         "last_force_error_upper_in_1e_minus_9_turns": -(-worst*10**9//1)})
    return rows


def last_convergent(x, max_den):
    """A convergent with ||q*x|| <= 1/max_den."""
    a, b = x.numerator, x.denominator
    old, current = 1, 0
    while b:
        quotient, rem = divmod(a, b)
        new = old + quotient*current
        if new > max_den:
            break
        old, current = current, new
        a, b = b, rem
    assert current > 0 and abs(current*x-round(current*x)) <= F(1, max_den)
    return current


def shell_alias(B, lags):
    P = prod(1-16**a for a in lags)
    L = lcm(*range(1, 8*(2*B+sum(lags))+1))
    M = 2**B * L
    # Add headroom to transfer a convergent of the rational approximation to x.
    size = 4*B*16**(2*B)
    terms = 16
    while True:
        x0 = original_tail(0, terms)
        width = x0/(16**terms-1)
        if size*abs(M*P)*width < F(1, size):
            break
        terms *= 2
    q = last_convergent(M*P*x0 % 1, size)
    k = q*M
    global_angle = abs(q*M*P*x0-round(q*M*P*x0)) + q*abs(M*P)*width
    assert global_angle <= F(2, size)
    actual_radius = F(0)
    for n in range(B, 2*B):
        lo, hi = native_bracket(n, lags, 0, terms)
        near = round(k*(lo+hi)/2)
        radius = max(abs(k*lo-near), abs(k*hi-near))
        assert radius <= 16**n*global_angle + k*(hi-lo)
        assert radius <= F(1, B)
        actual_radius = max(actual_radius, radius)
    return {"B": B, "lags": lags, "integer_amplifier": str(k),
            "interval_terms": terms,
            "max_phase_distance_upper_in_1e_minus_12_turns": -(-actual_radius*10**12//1)}


def dual_transport():
    tested = 0
    for d in (1, 2, 3, 4, 6):
        for v in (1, 2, 7, 17):
            for h in (-3, 1, 5):
                k = h*16**v
                # First column of (A^T)^(-v) from the negative binomial series.
                column = [k*(-1)**i*comb(v+i-1, i) for i in range(d)]
                restored = [sum(comb(v, j)*column[i-j] for j in range(min(i, v)+1))
                            for i in range(d)]
                assert restored == [k] + [0]*(d-1)
                tested += 1
    # Same retained phase, incompatible next predictions at two velocities.
    p = F(1, 5)
    assert (p+F(1, 7))%1 != (p+F(2, 7))%1
    return tested


if __name__ == "__main__":
    print(json.dumps({"phase_unit": "turn", "integer_force_and_jet_cases": clock_jets(),
                      "exact_lattice_transports": dual_transport(),
                      "uniform_shell_aliases": [shell_alias(B, lags) for B,lags in
                                                [(3, ()), (4, (1,)), (6, (1, 2))]]}, indent=2))

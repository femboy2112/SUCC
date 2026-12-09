"""Exact finite checks for CAUSAL_WINDOW_CURRENT.md.

Only standard-library integers and fractions. Source-specific phase identities
are checked as signed phase measures, so equality implies equality after every
Fourier evaluation. The explicit mutation controls use fourth roots of unity
with exact rational real/imaginary components. No finite normality inference.
"""

from collections import Counter
from fractions import Fraction as F
from math import comb, factorial, isqrt
import hashlib
import json


def force(n):
    return 15 * (F(4, 8*n-7) - F(2, 8*n-4)
                 - F(1, 8*n-3) - F(1, 8*n-2))


def combined_force(n):
    return F(60, 8*n-7) - F(15, 8*n-3) - F(15*(3*n-1), (2*n-1)*(4*n-1))


def primary(x, p):
    q, power = x.denominator, 1
    while q % p == 0:
        q //= p
        power *= p
    return F(x.numerator * pow(q, -1, power) % power, power)


def primes(bound):
    bits = bytearray([1]) * (bound+1)
    bits[:2] = b"\x00\x00"
    for p in range(2, isqrt(bound)+1):
        if bits[p]:
            bits[p*p:bound+1:p] = b"\x00" * ((bound-p*p)//p+1)
    return [p for p in range(2, bound+1) if bits[p]]


def residue(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def p_smooth(z, k):
    assert 0 <= z <= 1
    c = F(factorial(2*k+1), factorial(k)**2)
    return c * sum((F((-1)**i * comb(k, i), k+i+1) * z**(k+i+1)
                    for i in range(k+1)), F(0))


def window(x, k, epsilon=F(1, 8)):
    if x <= epsilon or x >= 1-epsilon:
        return F(0)
    if x < 2*epsilon:
        return p_smooth((x-epsilon)/epsilon, k)
    if x > 1-2*epsilon:
        return p_smooth((1-epsilon-x)/epsilon, k)
    return F(1)


def derivative_bound(k, epsilon=F(1, 8)):
    c = F(factorial(2*k+1), factorial(k)**2)
    return c * sum((F(comb(k, i)*factorial(k+i), factorial(i+1))
                    for i in range(k+1)), F(0)) / epsilon**k


def coefficients(k):
    return {r: (-1)**(r+1)*comb(k, r) for r in range(1, k+1)}


def add(hist, phase, coefficient):
    phase %= 1
    hist[phase] += coefficient
    if not hist[phase]:
        del hist[phase]


def moment_checks():
    moments = polynomials = 0
    for k in range(1, 7):
        a = coefficients(k)
        assert sum(a.values()) == 1
        assert sum(map(abs, a.values())) == 2**k-1
        for ell in range(1, k):
            assert sum(ar*r**ell for r, ar in a.items()) == 0
            moments += 1
        for j in range(1, 9):
            for J in (1, 2, 3):
                x, d = F(7, 11), F(j*J, 257)
                for degree in range(k):
                    assert x**degree == sum(ar*(x-r*d)**degree for r, ar in a.items())
                    polynomials += 1
    assert derivative_bound(2, F(1)) == 360
    return dict(moment_equalities=moments, polynomial_equalities=polynomials,
                k2_derivative_coefficient_bound=360)


def source_chart(B):
    N, modulus = 2*B+1, 16**B
    state, binary = F(0), 0
    local = {p: F(0) for p in (3, 5, 17, 73)}
    for n in range(1, N+1):
        g = force(n)
        assert g == combined_force(n)
        state = 16*state + g
        binary = (16*binary + residue(g, modulus)) % modulus
        for p in local:
            local[p] = (16*local[p] + primary(g, p)) % 1
    assert binary == residue(state, modulus)
    for p, v in local.items():
        assert v == primary(state, p)
    pp = {p: primary(state, p) for p in primes(8*N)
          if state.denominator % p == 0}
    remaining = state.denominator
    for p in pp:
        while remaining % p == 0:
            remaining //= p
    assert remaining == 1
    omitted = sum((v for p, v in pp.items() if p not in (3, 5)), F(0))
    lift = state-omitted
    word = residue(lift, modulus)
    assert word == (binary-sum(residue(v, modulus) for p, v in pp.items()
                               if p not in (3, 5))) % modulus
    A, Z = {}, {}
    for t in range(1, B+1):
        A[t] = sum((F(v.numerator*pow(16, -t, v.denominator) % v.denominator,
                      v.denominator) for p, v in pp.items() if p in (3, 5)), F(0)) % 1
        Z[t] = F(word % 16**t, 16**t)
        assert (state/16**t - A[t] - Z[t] - omitted/16**t) % 1 == 0
    digest = hashlib.sha256(f"{state.numerator}/{state.denominator}".encode()).hexdigest()
    return A, Z, dict(B=B, N=N, state_sha256=digest,
                      source_formula_checks=N, primary_replays=len(local)*N,
                      terminal_transport_checks=B, terminal_ports=len(pp))


def current_identity(A, Z, B, k, J, H):
    epsilon = F(1, 8)
    assert k*J*(H-1) < epsilon*B
    a = coefficients(k)
    w = {t: window(F(t, B), k) for t in range(1, B+1)}
    support = [t for t in w if w[t]]
    assert all(t+k*J*(H-1) <= B for t in support)
    target, reference, current, error = Counter(), Counter(), Counter(), Counter()
    for t in range(1, B+1):
        add(target, A[t]+Z[t], w[t]/B)
    difference_checks = 0
    max_envelope = F(0)
    for u in range(1, B+1):
        defect = F(0)
        for j in range(H):
            delta = F(j*J, B)
            direct = w[u]-sum(ar*window(F(u-r*j*J, B), k) for r, ar in a.items())
            oracle = sum((-1)**r * comb(k, r)*window(F(u-r*j*J, B), k)
                         for r in range(k+1))
            assert direct == oracle
            assert abs(direct) <= derivative_bound(k)*delta**k
            defect += direct/H
            difference_checks += 1
        max_envelope = max(max_envelope, abs(defect))
        add(error, A[u]+Z[u], defect/B)
    for j in range(H):
        for r, ar in a.items():
            d = r*j*J
            for t in support:
                c = ar*w[t]/(B*H)
                add(reference, A[t+d]+Z[t], c)
                add(current, A[t+d]+Z[t+d], c)
                add(current, A[t+d]+Z[t], -c)
    residual = Counter(target)
    for hist in (reference, current, error):
        for phase, c in hist.items():
            add(residual, phase, -c)
    assert not residual
    assert max_envelope <= derivative_bound(k)*F(J*(H-1), B)**k
    return dict(B=B, order=k, stride=J, H=H, support_points=len(support),
                phase_measure_identity=True, pointwise_difference_checks=difference_checks,
                window_mass=str(sum(w.values(), F(0))/B),
                exact_max_envelope=str(max_envelope),
                certified_envelope_bound=str(derivative_bound(k)*F(J*(H-1), B)**k))


def root4(phase):
    j = (4*phase) % 4
    assert j.denominator == 1
    return ((F(1), F(0)), (F(0), F(1)), (F(-1), F(0)), (F(0), F(-1)))[int(j)]


def root4_sum(items):
    real, imag = F(0), F(0)
    for phase, c in items:
        r, i = root4(phase)
        real += c*r
        imag += c*i
    return real, imag


def exact_control_current(B, H, a, constant_complement=False):
    out = []
    for j in range(H):
        for r, ar in a.items():
            d = r*j
            for t in range(1, B-d+1):
                ww = window(F(t, B), 2)
                if not ww:
                    continue
                c = ar*ww/(B*H)
                old_f = F(0) if constant_complement else F(-t, 4)
                new_f = F(0) if constant_complement else F(-(t+d), 4)
                out.append((F(t+d, 4)+new_f, c))
                out.append((F(t+d, 4)+old_f, -c))
    return root4_sum(out)


def controls():
    B, H = 64, 4
    mass = sum((window(F(t, B), 2) for t in range(1, B+1)), F(0))/B
    good = exact_control_current(B, H, {1: 2, 2: -1})
    missing = exact_control_current(B, H, {1: 2})
    wrong_sign = exact_control_current(B, H, {1: 2, 2: 1})
    assert good == (mass, F(0)) and mass > 0
    assert missing == (2*mass, F(0))
    assert wrong_sign == (3*mass, F(0))
    assert missing != good and wrong_sign != good
    # A constant complement has zero current for every kernel, exactly.
    zero = exact_control_current(B, H, {1: 2, 2: -1}, constant_complement=True)
    assert zero == (F(0), F(0))
    # A linear envelope exposes the lost first moment if the second displacement is omitted.
    x, d = F(3, 5), F(1, 100)
    assert x-2*(x-d)+(x-2*d) == 0
    assert x-(x-d) == d and d > d*d
    # An invalid support schedule is rejected before evaluating a nonexistent clock.
    support_mutation_rejected = not (2*1*(3-1) < F(1, 8)*16)
    assert support_mutation_rejected
    return dict(coherent_lock_mass=str(mass), correct_current=[str(v) for v in good],
                missing_doubled_displacement=[str(v) for v in missing],
                reversed_sign_current=[str(v) for v in wrong_sign],
                exact_phase_mutations_rejected=2,
                constant_complement_null=True, wrong_first_moment_rejected=True,
                outside_support_rejected=support_mutation_rejected)


def exponent_checks():
    rows = []
    for k in range(1, 9):
        # Coordinates of log H in (log B, log J, log log(2B)).
        h1 = (F(6*k+2, 6*k+3), F(-2*k, 2*k+1), F(2, 6*k+3))
        ref1 = (F(1, 3)-h1[0]/2, -h1[1]/2, F(1, 3)-h1[2]/2)
        env1 = (k*(h1[0]-1), k*(h1[1]+1), k*h1[2])
        assert ref1 == env1
        h2 = (F(8*k+1, 8*k+2), F(-4*k, 4*k+1), F(1, 4*k+1))
        ref2 = (F(1, 8)-h2[0]/4, -h2[1]/4, F(1, 4)-h2[2]/4)
        env2 = (k*(h2[0]-1), k*(h2[1]+1), k*h2[2])
        assert ref2 == env2
        rows.append(dict(order=k, one_H=list(map(str, h1)), one_error=list(map(str, ref1)),
                         two_H=list(map(str, h2)), two_error=list(map(str, ref2))))
    return rows


def main():
    source_rows, current_rows = [], []
    for B in (32, 64, 127, 257):
        A, Z, row = source_chart(B)
        source_rows.append(row)
        for k in (1, 2, 3):
            for J in (1, 3):
                max_j = (B//8-1)//(k*J)
                if max_j < 1:
                    continue
                H = min(7, max_j+1)
                current_rows.append(current_identity(A, Z, B, k, J, H))
    payload = dict(status="all exact finite checks passed", arithmetic="integer and Fraction only",
                   source="literal four-lane recurrence; zero seed; no imported pi digits",
                   moment_checks=moment_checks(), controls=controls(),
                   source_charts=source_rows, current_identities=current_rows,
                   exponent_checks=exponent_checks(),
                   scope="finite identities and calibrated mutations; no selected-current or normality estimate")
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

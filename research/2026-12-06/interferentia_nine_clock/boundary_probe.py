"""Exact arithmetic checks for the ternary boundary and selected leading-unit predicate."""
from fractions import Fraction as F
import json

P = (4, 0, 0, -2, -1, -1, 0, 0)
Q = (0, 4, 2, 2, 0, 0, -F(1, 2), 0)


def modrat(x, m):
    return x.numerator * pow(x.denominator, -1, m) % m


def odd_part(n):
    while n % 2 == 0:
        n //= 2
    return n


def primary(x, p):
    assert x
    a, b = x.as_integer_ratio()
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v, a * pow(b, -1, p) % p


def physical_states(taps, q, end, seed=0):
    u = F(seed)
    states = [u]
    for n in range(1, end+1):
        addresses = range(8*n-7, 8*n+1)
        u = 16*u + sum(F(taps[(m-1) % 8], m) for m in addresses if m % q == 0)
        states.append(u)
    return states


def direct_boundary(taps, q, n):
    value = sum(F(taps[(ell-1) % 8], 16**((ell+7)//8))
                for ell in range(1, 8*q+1) if (8*n+ell) % q == 0)
    return value / (1-F(1, 16**q))


def readout(states, n, q):
    assert q >= 9
    value = F()
    for h in range(1, q+1):
        end = 8*(n+h)
        m = (end//q)*q
        if m > end-8:
            value += m * (states[n+h] - 16*states[n+h-1]) / 16**h
    return value / (1-F(1, 16**q))


def boundary_checks():
    saturated = 0
    rotation = 0
    readouts = 0
    half_dyadic = 0
    witness_primes = ((7, 13), (73, 37), (262657, 279073), (2593, 3618757))
    for e in range(1, 6):
        q = 3**e
        d = 2**((q-1)//2)
        eps = (-1)**e
        D = (2*d*d-1)*(2*d*d-2*eps*d+1)
        nums = [d*d*(d-eps), eps*d*(2*d-eps)//2]
        if eps < 0:
            nums.reverse()
        for taps, numerator in zip((P, Q), nums):
            assert F(numerator, D) == direct_boundary(taps, q, 0)
            for n in range(q):
                observed = direct_boundary(taps, q, n)
                assert odd_part(observed.denominator) == D
                if taps == P:
                    assert observed.denominator == D
                else:
                    assert observed.denominator in (D, 2*D)
                    half_dyadic += observed.denominator == 2*D
                saturated += 1
                if e <= len(witness_primes):
                    for p in witness_primes[e-1]:
                        actual = modrat(D*observed, p) * pow(numerator, -1, p) % p
                        assert actual == pow(16, n, p)
                        rotation += 1
            if q >= 9:
                states = physical_states(taps, q, q+20)
                for n in [0, 1, 7, 17, 20]:
                    assert readout(states, n, q) == direct_boundary(taps, q, n)
                    readouts += 1
    assert half_dyadic > 0
    return dict(odd_denominators=saturated, prime_rotations=rotation,
                finite_state_readouts=readouts, half_dyadic_Q_cases=half_dyadic)


def full_clock_checks():
    # An entire rational state is built at every clock, without prime selection.
    states = physical_states(P, 1, 685)
    tuples = []
    for n in range(10, 19):
        u = states[n]
        a, b = modrat(37*u, 37), modrat(73*u, 73)
        assert a == -pow(16, n-5, 37) % 37 and b == 4*pow(16, n-10, 73) % 73
        assert modrat(4*2701*u, 2701) == 110*pow(16, n, 2701) % 2701
        tuples.append((a, b))
    assert len(set(tuples)) == len(set(a for a, _ in tuples)) == len(set(b for _, b in tuples)) == 9
    u = states[19]
    deviation = (modrat(37*u, 37) + pow(16, 14, 37)) % 37
    assert deviation == modrat(F(-1, 2), 37)
    assert modrat(73*u, 73) == 4*pow(16, 9, 73) % 73
    assert modrat(4*2701*u, 2701) != 110*pow(16, 19, 2701) % 2701
    altered = physical_states(P, 1, 18, F(1, 37))
    assert modrat(37*altered[10], 37) != modrat(37*states[10], 37)

    a, b = 37**2, 73**2
    lo, stop = (max(a, b)+7)//8, (4*min(a, b)+7)//8
    assert stop-lo >= 9
    for n in range(lo, stop):
        for p in (37, 73):
            v, unit = primary(states[n], p)
            assert v == -2 and 4*unit % p == pow(16, n, p)
    return states, dict(first_window=[10, 18], synchronized_pairs=len(set(tuples)),
                        broken_clock=19, drift_mod_37=deviation,
                        depth_two_window=[lo, stop-1])


def density_checks(states):
    # Independent modular table, followed by a separate literal-state comparison.
    h = 0
    table = {}
    for k in range(1, 73):
        h = (h + P[(k-1) % 8]*pow(k*16**((k-1)//8), -1, 73)) % 73
        table[k] = h
    hits = [k for k, x in table.items() if x == 4]
    drops = [k for k, x in table.items() if x == 0]
    assert hits == [1, 2, 3] and drops == [30, 31, 32]
    literal = 0
    exclusions = 0
    for n in range(1, (73**2+7)//8):
        m = (8*n)//73
        if m == 0:
            continue
        u = states[n]
        assert modrat(73*u, 73)*pow(16, 1-n, 73) % 73 == table[m]
        literal += 1
        if m not in hits+drops:
            v, leading = primary(u, 73)
            assert v == -1 and 4*leading % 73 != pow(16, n, 73)
            exclusions += 1
    return dict(table_rows=len(table), hits=hits, possible_depth_drops=drops,
                literal_envelope_checks=literal, literal_exclusions=exclusions)


if __name__ == '__main__':
    selected, window = full_clock_checks()
    print(json.dumps({'boundary': boundary_checks(), 'selected': window,
                      'density': density_checks(selected)}, indent=2))

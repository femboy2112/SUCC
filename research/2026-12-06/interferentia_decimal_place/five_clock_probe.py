"""Exact five-primary diagnostics of the original four-tap BBP trajectory."""
import json
from fractions import Fraction


TAPS = ((1, 4), (4, -2), (5, -1), (6, -1))


def v5(n):
    if not n:
        raise ValueError("zero has no finite valuation")
    count = 0
    while n % 5 == 0:
        count += 1
        n //= 5
    return count


def envelope(x):
    p, k = 1, 0
    while 5 * p <= x:
        k += 1
        p *= 5
    return k, p


def rational_residue(q, m):
    return q.numerator * pow(q.denominator, -1, m) % m


def force(n):
    numerator = 120 * n**2 - 89*n + 16
    denominator = (2*n-1)*(4*n-1)*(8*n-7)*(8*n-3)
    return Fraction(numerator, denominator)


def cleared_prefix(limit, digits):
    """Compute C S(n) for a constant clearing power C, directly by addresses."""
    exponent, clearing = envelope(8 * limit)
    modulus = 5**(exponent + digits)
    inv_radix = pow(16, -1, modulus)
    age, raw, values = 1, 0, [0]
    for n in range(limit):
        block = 0
        for j, tap in TAPS:
            addr = 8*n+j
            v = v5(addr)
            block += tap * 5**(exponent-v) * pow(addr//5**v, -1, modulus)
        raw = (raw + block * age) % modulus
        values.append(raw)
        age = age * inv_radix % modulus
    return values, clearing, modulus


def check():
    length, precision = 10000, 7
    prefixes, clearing, big = cleared_prefix(5 * length, precision+2)
    ring = 5**precision
    denominator = 25 * clearing
    defects = []
    for n in range(length + 1):
        num = (5*prefixes[5*n]-prefixes[n]) % big
        assert num % denominator == 0
        defects.append(num // denominator)

    # Independent rational recurrence with the combined, odd-denominator force.
    normalized = [Fraction(0)]
    state = Fraction(0)
    for n in range(1, 161):
        state = 16*state + force(n)
        normalized.append(state / 16**(n-1))
        assert rational_residue(clearing*normalized[n], big) == prefixes[n]
    direct = [5*normalized[5*n]-normalized[n] for n in range(33)]
    low = [rational_residue(x, 125) for x in direct[:3]]
    assert low == [0, 100, 75]
    for n, x in enumerate(direct):
        assert rational_residue(x/25, ring) == defects[n]

    checks = 0
    for h in (1, 2, 4, 5, 6, 21, 25, 39, 125, 625, 3125, 6250):
        mod = 5**(1+v5(h))
        for n in range(length-h+1):
            assert (defects[n+h]-defects[n]-4*h) % mod == 0
            checks += 1
    for b in range(1, 6):
        q = 5**b
        assert sorted(x % q for x in defects[:q]) == list(range(q))

    u2 = [0]
    for n in range(1, length+1):
        u2.append((16*u2[-1] + rational_residue(force(n), 16)) % 16)
    for j in range(1, 5):
        q, p2, p5 = 10**j, 2**j, 5**j
        assert len({(u2[n] % p2, defects[n] % p5) for n in range(q)}) == q

    z = []
    for n in range(1, 5*length+1):
        k, pk = envelope(8*n)
        raw = (prefixes[n] // (clearing//pk)) % ring
        assert prefixes[n] % (clearing//pk) == 0
        unaged = raw * pow(16, n-1, ring) % ring
        m = 8*n//pk
        assert unaged % 5 == (1 if m == 4 else 4)
        z.append(unaged * pow(2, k, ring) % ring)

    # Scale k=7, mantissa 1, at depth 3. A hundred consecutive clocks
    # traverse all four dyadic outputs and all 25 lifts of a fixed first digit.
    k, a, b = 7, 2, 3
    start = (5**k+7)//8
    period = 2**a * 5**(b-1)
    window = range(start, start+period)
    pairs = {(u2[n] % 2**a, z[n-1] % 5**b) for n in window}
    first = (-2**k) % 5
    assert pairs == {(t, w) for t in range(2**a)
                     for w in range(5**b) if w % 5 == first}
    assert all((z[n] - 16*z[n-1]) % 5**b == 0 for n in range(start, start+period-1))

    scale_checks = 0
    for n in range(1, length+1):
        k, _ = envelope(8*n)
        difference = (z[5*n-1]-2*pow(16,4*n,ring)*z[n-1]) % ring
        expect = k + 2 + v5(n)
        if expect < precision:
            assert difference and v5(difference) == expect
        else:
            assert difference == 0
        scale_checks += 1

    wrong_weight = (5*normalized[5]-2*normalized[1])/25
    wrong_age = (5*16**4*normalized[5]-normalized[1])/25
    assert v5(wrong_weight.denominator) > 0 and v5(wrong_age.denominator) > 0
    assert z[0] % 5 != rational_residue(5*normalized[1],5)
    return {
        "cleared_physical_prefixes": 5*length,
        "independent_literal_states": 160,
        "E_0_1_2_mod_125": low,
        "valuation_slope_comparisons": checks,
        "complete_five_clock_permutations": [5**b for b in range(1,6)],
        "complete_decimal_clock_permutations": [10**j for j in range(1,5)],
        "complete_joint_rotation_window": [start, start+period-1, len(pairs)],
        "sharp_or_precision_limited_dilation_checks": scale_checks,
        "controls": ["wrong linear weight", "uncorrected age", "missing decimal shift"]
    }


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))

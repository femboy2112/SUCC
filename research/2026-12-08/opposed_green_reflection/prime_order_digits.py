"""Independent denominator and Lucas-factor checks for the reciprocal readout."""
import json
from fractions import Fraction as F
from math import comb

LANES = ((1, 4), (4, -2), (5, -1), (6, -1))


def local(p, k, x):
    return sum(comb(k, l)*comb(x, l)*pow(-15, l, p)
               for l in range(min(k, x)+1)) % p


def root_tables(p, j):
    numerator = -j
    tables = []
    for _ in range(2):
        digit = numerator * pow(8, -1, p) % p
        tables.append([k for k in range(p) if local(p, k, digit) == 0])
        numerator = (numerator - 8*digit) // p
    assert numerator == -j
    return tables


def independent_modular_recurrence(p, j):
    # V_k=8^k k! D_k mod p^p. Through p²−1, v_p(k!)≤p−1.
    # Perform the recurrence on enlarged integer residues before exact division.
    cutoff = p*p
    modulus = p ** p
    previous, current = 0, 1
    factorial_unit = 1
    factorial_power = 1
    eight = 1
    output = []
    for k in range(cutoff):
        assert current % factorial_power == 0
        output.append(current // factorial_power * pow(eight*factorial_unit, -1, p) % p)
        previous, current = current, ((8*(17*k+1)+15*j)*current-1024*k*k*previous) % modulus
        t = k+1
        while t % p == 0:
            t //= p
            factorial_power *= p
        factorial_unit = factorial_unit*t % p
        eight = eight*8 % p
    return output


def readouts(j, limit):
    z = F(j, 8)
    d_old, d = F(1), 1+15*z
    h_old, h = F(0), F(15)
    ratios = [F(0)]
    for k in range(1, limit+1):
        assert d_old*h - d*h_old == F(15*16**(k-1), k)
        ratios.append(h/d)
        gain = 17*k+1+15*z
        d_old, d = d, (gain*d-16*k*d_old)/(k+1)
        h_old, h = h, (gain*h-16*k*h_old)/(k+1)
    return ratios


def main():
    ratios = {j: readouts(j, 72) for j,w in LANES}
    rows = []
    for p in (37, 43, 73):
        tables = {j: root_tables(p, j) for j,w in LANES}
        union = [sorted({v for cuts in tables.values() for v in cuts[i]}) for i in (0,1)]
        summed = [sum(w*ratios[j][k]/120 for j,w in LANES) for k in range(1,p)]
        actual = [k for k,q in enumerate(summed, 1) if q.denominator % p == 0]
        assert actual == union[0]
        assert sum(len(cuts[0]) for cuts in tables.values()) == len(actual)
        any_lane = set()
        for j,w in LANES:
            values = independent_modular_recurrence(p, j)
            for k, v in enumerate(values):
                high, low = divmod(k,p)
                seen = low in tables[j][0] or high in tables[j][1]
                assert (v == 0) == seen
                if seen:
                    any_lane.add(k)
        expected = p*p - (p-len(union[0]))*(p-len(union[1]))
        assert len(any_lane) == expected
        rows.append({
            "prime": p, "lane_roots_even_odd": tables, "actual_orders_below_prime": actual,
            "two_digit_orders_with_a_vanishing_lane": len(any_lane),
            "two_digit_lane_comparisons": 4*p*p,
        })
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()

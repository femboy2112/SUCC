"""Finite exact checks for the integer reciprocal grades and binary fold."""
from collections import defaultdict
from fractions import Fraction
import json

WEIGHTS = (4, -2, -1, -1)
OFFSETS = (7, 4, 3, 2)


def v2(n):
    n = abs(n)
    assert n
    return (n & -n).bit_length() - 1


def raw_force(t, k):
    return sum(Fraction(w, (8*t-c)**k) for w, c in zip(WEIGHTS, OFFSETS))


def residue(q, modulus):
    assert q.denominator % 2
    return q.numerator * pow(q.denominator, -1, modulus) % modulus


def binary_map(t, k, bits):
    modulus = 2**bits
    result = 0
    for j in range((bits + 3) // 4):
        s = t - j
        coeffs = (2**(2*k+1), -1, -2**(2*k-1), -2**(k-1))
        units = (8*s - 7, 2*s - 1, 8*s - 3, 4*s - 1)
        result += 16**j * sum(c * pow(d, -k, modulus) for c, d in zip(coeffs, units))
    return result % modulus


def main():
    width = 8
    period = 2**width
    calib = {}
    grades = []
    for blocks in (2, 4, 8, 16, 32):
        part = sum(16**j * raw_force(-j, 1) for j in range(blocks))
        depth = v2(part.numerator) - v2(part.denominator)
        assert depth == 4*blocks + v2(blocks)
        calib[blocks] = depth
    for k in range(2, 17):
        bits = width + 1 + v2(k)
        modulus = 2**bits
        images = defaultdict(list)
        for t in range(period):
            images[binary_map(t, k, bits)].append(t)
        fiber_sizes = {len(times) for times in images.values()}
        expected = 1 if k % 2 else 2
        assert fiber_sizes == {expected}
        if k % 2:
            assert all(x % 2 for x in images)
        else:
            depth = 2 + v2(k)
            assert len({x % (2**depth) for x in images}) == 1
            for t, s in images.values():
                assert (s-t) % 2
                off = (s - (1-t)) % period
                assert v2(off) == min(k, 5)
        for t in (-3, 0, 1, 2, 11):
            count = (bits + 3) // 4
            rational = sum(16**j * raw_force(t-j, k) for j in range(count))
            assert residue(rational * 2**(2*k-1), modulus) == binary_map(t, k, bits)
        grades.append({"k": k, "input_classes": period, "image_size": len(images),
                       "fiber_size": expected, "even_partner_offset_order": min(k,5) if k % 2 == 0 else None})
    states = [Fraction(0)]
    for n in range(1, 40):
        states.append(16*states[-1] + raw_force(n, 1))
    taylor_checks = 0
    for n in range(7, 20):
        for h in (-6, -3, 1, 2, 4, 11):
            for order in (0, 1, 2, 5, 9):
                expected_depth = (order + 1)*(1 + v2(h)) - 1
                bits = expected_depth + 1
                modulus = 2**bits
                approx = residue(states[n], modulus)
                for r in range(1, order+1):
                    approx += (-h)**r * 2**(r-1) * binary_map(n, r+1, bits)
                assert (residue(states[n+h], modulus) - approx) % modulus == 2**expected_depth
                taylor_checks += 1
    print(json.dumps({"native_k1_partial_anchor_orders": calib,
                      "genuine_taylor_exact_error_checks": taylor_checks,
                      "classes_per_grade": grades},
                     indent=2))


if __name__ == "__main__":
    main()

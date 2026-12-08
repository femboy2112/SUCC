"""Exact checks of the signed radix-cut phase transport on the rational BBP orbit."""

import json
from fractions import Fraction
from math import gcd, lcm


def principal_fraction(x, base):
    """Split x into its base-supported principal fraction and an integral local lift."""
    e = x.denominator
    while (common := gcd(e, base)) > 1:
        e //= common
    c = x.denominator // e
    j = (x.numerator * pow(e, -1, c)) % c if c > 1 else 0
    t = Fraction(j, c)
    return t, x - t


def residue(y, modulus):
    return y.numerator * pow(y.denominator, -1, modulus) % modulus


def local_word(y, base, depth):
    """Build the cut digit by digit, consuming the least significant position first."""
    value = 0
    place = 1
    carry = -y.numerator
    den = y.denominator
    inv = pow(den, -1, base)
    for _ in range(depth):
        digit = (carry * inv) % base
        carry = (carry - digit * den) // base
        value += digit * place
        place *= base
    return value


def centered(m, d):
    r = m % d
    return r - d if 2 * r > d else r


def circle_norm(q):
    return abs(q - round(q))


def order(base, e):
    k, residue_class = 1, base % e
    while residue_class != 1:
        k += 1
        residue_class = residue_class * base % e
    return k


def cutoff_depth(base, budget):
    depth, power = 0, 1
    while power < budget:
        depth += 1
        power *= base
    return depth, power


def finite_examples():
    count = words = 0
    for base in (2, 10):
        for den in (1, 2, 3, 5, 6, 7, 11, 14, 15, 18, 20, 21, 28, 33, 75):
            for a in (-217, -18, -1, 0, 1, 47, 217):
                x = Fraction(a, den)
                t, y = principal_fraction(x, base)
                e = y.denominator
                for k in (1, 2, 4, 7, 16):
                    m = base ** k
                    r = local_word(y, base, k)
                    assert r == residue(-y, m)
                    w = centered(m, e)
                    estimate = t + Fraction(w * r, m)
                    assert (x - estimate - w * y / m).denominator == 1
                    assert circle_norm(x - estimate) <= e * abs(y) / (2 * m)
                    count += 1
                    if e == 1 or m <= e * abs(y):
                        continue
                    period = order(base, e)
                    block = (local_word(y, base, k + period) - r) // m
                    read = Fraction(block, base ** period - 1)
                    b_k = y.numerator * pow(m, -1, e) % e
                    assert read == Fraction(b_k, e)
                    assert (t + w * read - x).denominator == 1
                    words += 1
    x = Fraction(47, 15)
    t, y = principal_fraction(x, 10)
    r = local_word(y, 10, 2)
    next_r = local_word(y, 10, 3)
    assert (r, next_r) == (31, 331)
    assert 0 < t < 1 and t + Fraction(r, 100) > 1
    assert x % 1 == (t + Fraction((next_r - r) // 100, 9)) % 1 == Fraction(2, 15)
    assert circle_norm(x - Fraction(r, 100)) > abs(y) / 100  # omitted 5-principal
    assert circle_norm(x - t - Fraction(residue(y, 100), 100)) > abs(y) / 100
    # A large unaligned cut explores another visible point of the order-six cycle.
    y = Fraction(1, 7)
    assert [pow(pow(10, k, 7), -1, 7) for k in range(6)] == [1, 5, 4, 6, 2, 3]
    m = 10 ** 13
    r = residue(-y, m)
    assert circle_norm(y - Fraction(r, m)) > Fraction(1, 3)
    return count, words


def selected_orbit(n_max):
    u = Fraction(0)
    envelope = 1
    worst = Fraction(0)
    max_depths = {2: 0, 10: 0}
    for n in range(1, n_max + 1):
        for a in range(8 * n - 7, 8 * n + 1):
            envelope = lcm(envelope, a)
        r = (Fraction(4, 8 * n - 7) - Fraction(2, 8 * n - 4)
             - Fraction(1, 8 * n - 3) - Fraction(1, 8 * n - 2))
        u = 16 * u + r
        assert envelope % u.denominator == 0 and u.denominator % 2 == 1
        for base in (2, 10):
            t, y = principal_fraction(u, base)
            e_bound = envelope
            while (common := gcd(base, e_bound)) > 1:
                e_bound //= common
            h = 1 + 4 * (16 ** n - 1) // 15
            k, m = cutoff_depth(base, e_bound * h * (n + 1) ** 2)
            r = residue(-y, m)
            if base == 10:
                d2, d5 = 2 ** k, 5 ** k
                r2, r5 = residue(-y, d2), residue(-y, d5)
                assert r == r2 + d2 * ((r5 - r2) * pow(d2, -1, d5) % d5)
            w = centered(m, e_bound)
            assert abs(y) < h and (u - t - Fraction(w * r, m) - w * y / m).denominator == 1
            error = circle_norm(u - t - Fraction(w * r, m))
            ratio = 2 * (n + 1) ** 2 * error
            assert ratio <= 1
            worst = max(worst, ratio)
            max_depths[base] = max(max_depths[base], k)
    return dict(clock_count=n_max, raw_cut_comparisons=2*n_max,
                maximum_depth=max_depths, largest_normalized_error_rounded=round(float(worst), 8))


if __name__ == '__main__':
    comparisons, blocks = finite_examples()
    print(json.dumps(dict(rational_comparisons=comparisons, stable_block_checks=blocks,
                          selected=selected_orbit(180)), sort_keys=True, indent=2))

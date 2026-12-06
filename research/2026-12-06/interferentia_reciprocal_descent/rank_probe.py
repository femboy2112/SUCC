"""Finite witnesses for the ternary period rank and the selected-clock controls."""

from fractions import Fraction
from math import gcd, isqrt
import json


def is_prime(n):
    return n > 1 and all(n % j for j in range(2, isqrt(n) + 1))


def order_is(p, order):
    # All candidate orders have only two possible prime factors.
    return pow(2, order, p) == 1 and all(
        pow(2, order // factor, p) != 1 for factor in (2, 3) if order % factor == 0
    )


def distance_to_integer(x):
    residue = x % 1
    return min(residue, 1 - residue)


def prime_witnesses():
    previous_angles = []
    rows = []
    witnesses = ((7, 13), (73, 37), (262657, 279073), (2593, 3618757))
    for level in range(1, 9):
        q = 3**level
        r = q // 3
        d = 2 ** ((q - 1) // 2)
        eps = (-1) ** level
        a = 2 * d - eps
        denominator = 2**q + 1 - 2 * eps * d
        old = 4**r + 1
        cofactor = 4 ** (2 * r) - 4**r + 1
        assert gcd(old, cofactor) == 1 and old * cofactor == 4**q + 1
        assert denominator > old and (old * cofactor) % denominator == 0
        assert a * a + 1 == 2 * denominator and gcd(denominator, cofactor) > 1
        assert gcd(2**r - 1, 2 ** (2 * r) + 2**r + 1) == 1
        if level <= len(witnesses):
            p, g = witnesses[level - 1]
            assert is_prime(p) and is_prime(g)
            assert order_is(p, q) and order_is(g, 4 * q)
            assert (2**q - 1) % p == 0 and denominator % p != 0
            assert denominator % g == 0 and all((b*b + 1) % g for b in previous_angles)
            # The two Gaussian factors separate under reduction i -> -a.
            i_mod_g = -a % g
            assert i_mod_g**2 % g == g - 1
            assert (a + i_mod_g) % g == 0 and (a - i_mod_g) % g != 0
            rows.append([q, p, g])
        previous_angles.append(a)

    # Reusing the earlier angle prime 13 at level 2 gives a false rank witness.
    assert (previous_angles[1]**2 + 1) % 13 == 0 and not order_is(13, 36)
    assert not order_is(7, 9)
    return rows


def signed_clock_checks():
    count = 0
    for radix in (2, 4, 16, 256):
        threshold = Fraction(1, radix + 1)
        for denominator in (17, 19, 97, 257):
            for numerator in range(denominator):
                x = Fraction(numerator, denominator)
                centered = x - (x + Fraction(1, 2)) // 1
                y = radix * centered
                next_centered = y - (y + Fraction(1, 2)) // 1
                if abs(centered) < threshold and abs(next_centered) < threshold:
                    assert next_centered == y
                    count += 1
        # Replacing strict < by <= admits a nonzero wrap at the period-two orbit.
        assert radix * threshold + threshold == 1
    return count


def sparse_control():
    # Through every observation below N, the next unmodelled digit is beyond 4^8.
    n_max = 16384
    positions = [4**j for j in range(1, 9)]
    width = 3
    affected = {n for pos in positions for n in range(max(0, pos-width), min(n_max, pos))}
    assert len(affected) <= len(positions) * width
    count = 0
    for n in range(n_max):
        # A fixed width of 3 is sufficient to distinguish these inequalities even
        # after adding the remaining tail, which is at most 2*16^(-4) if empty.
        prefix = sum((Fraction(1, 16**(pos-n)) for pos in positions if n < pos <= n+width), Fraction())
        tail_bound = Fraction(2, 16 ** (width+1))
        if prefix > Fraction(1, 17):
            assert n in affected and prefix + tail_bound < Fraction(1, 2)
            count += 1
        else:
            assert prefix + tail_bound < Fraction(1, 17)
    return {'clocks': n_max, 'excursions_above_one_seventeenth': count}


def mirrored_prefix_checks():
    p = (4, 0, 0, -2, -1, -1, 0, 0)
    q = (0, 4, 2, 2, 0, 0, Fraction(-1, 2), 0)
    checked = 0
    phase_mutants = 0
    for forward, reverse in ((p, q), (q, p)):
        for n in (1, 2, 3, 5, 8, 9, 14, 27):
            end = 8 * n
            for divisor in (1, 3, 5, 7, 9, 27):
                direct = sum(Fraction(forward[(m-1) % 8] * 16**(n-1-(m-1)//8), m)
                             for m in range(divisor, end+1, divisor))
                def mirror(shift):
                    terms = []
                    for r in range(1, end):
                        if (r-shift) % divisor == 0:
                            j = (r-1) % 8 + 1
                            numerator = reverse[j-1] * 16**((r-1)//8) * 2**j
                            terms.append(Fraction(numerator, 16*(end-r)))
                    return -sum(terms)
                assert direct == mirror(end)
                checked += 1
                if n % divisor and mirror(0) != direct:
                    phase_mutants += 1
    assert phase_mutants > 0
    return {'exact': checked, 'wrong_unshifted_values': phase_mutants}


def actual_sector_returns():
    p_taps = (4, 0, 0, -2, -1, -1, 0, 0)
    q_taps = (0, 4, 2, 2, 0, 0, Fraction(-1, 2), 0)
    cases = ((1, p_taps), (3, p_taps), (3, q_taps), (9, p_taps), (9, q_taps))
    u = [Fraction() for _ in cases]
    values = [u.copy()]
    for n in range(1, 83):
        for i, (divisor, taps) in enumerate(cases):
            injection = sum(Fraction(tap, address) for address, tap in
                            zip(range(8*n-7, 8*n+1), taps) if address % divisor == 0)
            u[i] = 16 * u[i] + injection
        values.append(u.copy())
    rows = []
    for weights in ((1, 0, 0, 0, 0), (0, 1, -1, 0, 0), (1, -2, 3, -4, 5)):
        for lag in (1, 2):
            excursion_times = []
            for n in range(1, 81):
                val = sum(w * (b - a) for w, a, b in zip(weights, values[n], values[n+lag]))
                if distance_to_integer(val) >= Fraction(1, 18):
                    excursion_times.append(n)
            assert excursion_times
            rows.append({'h': weights, 'lag': lag, 'tested': 80, 'excursions': len(excursion_times)})
    return rows


if __name__ == '__main__':
    print(json.dumps({'prime_witnesses': prime_witnesses(), 'factor_levels_checked': 8,
                      'mirrored_prefixes': mirrored_prefix_checks(), 'no_wrap_checks': signed_clock_checks(), 'sparse_control': sparse_control(),
                      'selected_return_observations': actual_sector_returns()}, indent=2))

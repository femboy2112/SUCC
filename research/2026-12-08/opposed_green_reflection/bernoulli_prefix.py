"""Exact BBP shell energies and reduced-numerator cylinder counts."""
import json
from fractions import Fraction as F
from math import gcd, isqrt, lcm

from address_reciprocal import kick, readout


def ranked_energy(values, q):
    n = len(values)
    deviations = [n * value - j * q for j, value in enumerate(sorted(values))]
    variance_numerator = n * sum(d * d for d in deviations) - sum(deviations) ** 2
    return F(1, 6 * n * n) + F(2 * variance_numerator, n ** 4 * q ** 2)


def pair_energies(values, q):
    bsum = tsum = 0
    for left in values:
        for right in values:
            gap = (left - right) % q
            bsum += gap * (q - gap)
            tsum += 16 * max(0, q - 16 * min(gap, q - gap)) - q
    pairs = len(values) ** 2
    return F(1, 6) - F(bsum, pairs * q * q), F(tsum, pairs * q)


def shell_checks():
    states = [F(0)]
    for i in range(1, 257):
        states.append((16 * states[-1] + kick(i)) % 1)
    rows = []
    for n in (4, 8, 16, 31, 32, 64, 128):
        data = states[n:2*n]
        q = lcm(*(x.denominator for x in data))
        nums = [x.numerator * (q // x.denominator) for x in data]
        energy, tent = pair_energies(nums, q)
        assert ranked_energy(nums, q) == energy
        correction = F(n*n - 1, 6*n*n*q*q) if n & (n-1) == 0 else 0
        assert energy >= F(1, 6*n*n) + correction
        mapped = ranked_energy([(16*r) % q for r in nums], q)
        bound = F(n-1, 2*n*n) + 2 * sum(abs(kick(i+1)) for i in range(n, 2*n)) / n
        assert abs(energy - mapped) <= bound
        primitive = 256 * energy - mapped
        # 1/16 < 1-cos(pi/8). This check uses only rational arithmetic.
        assert primitive >= 0 and primitive/16 <= tent <= 2*primitive
        rows.append({
            "shell": n, "grid_bits": q.bit_length(),
            "floor_million_C": int(10**6 * energy),
            "floor_million_tent": int(10**6 * tent),
        })
    for size in (2, 4, 8, 16):
        assert ranked_energy([0] * size, 1) == F(1, 6)
        assert ranked_energy(list(range(size)), size) == F(1, 6*size**2)
        odd = 3*size + 1
        assert ranked_energy([j*odd//size for j in range(size)], odd) == (
            F(1, 6*size**2) + F(size**2-1, 6*size**2*odd**2)
        )
    return rows


def progressions(primes, modulus, residue):
    terms = [(1, 1)]
    for p in primes:
        if modulus % p:
            terms += [(p*e, -sign) for e, sign in terms]
    return [(e * (residue * pow(e, -1, modulus) % modulus), e * modulus, sign)
            for e, sign in terms]


def cylinder_counts(q, cells, terms):
    counts = []
    for i in range(cells):
        lo = (q*i + cells-1)//cells
        hi = (q*(i+1) + cells-1)//cells
        counts.append(sum(sign*((hi-1-r)//step - (lo-1-r)//step)
                          for r, step, sign in terms))
    return counts


def prefix_checks():
    # Direct enumeration checks the half-open boundary and incomplete-period cases.
    for q, primes in ((45, (3,5)), (105, (3,5,7)), (187, (11,17))):
        for modulus in (1, 4, primes[0], 2*primes[0]):
            terms = progressions(primes, modulus, 1 % modulus)
            expected = [0] * 16
            for a in range(1, q):
                if gcd(a,q)==1 and (a-1) % modulus==0:
                    expected[16*a//q] += 1
            assert cylinder_counts(q, 16, terms) == expected
        for n in (2, 3, 7):
            energies = [ranked_energy([a*16**i%q for i in range(n)], q)
                        for a in range(q) if gcd(a,q)==1]
            exact_mean = F(1, 6*n)
            for h in range(1,n):
                order = q//gcd(q,16**h-1)
                signed_rad = 1
                for p in primes:
                    if order%p==0:
                        signed_rad *= -p
                exact_mean += F((n-h)*signed_rad, 3*n*n*order**2)
            assert sum(energies)/len(energies) == exact_mean

    rows = []
    factors = ((7,17,23,83), (11,17,73,1009,2633,5477),
               (7,17,31,41,89,179,257,3607,7457))
    for k, primes in enumerate(factors, 1):
        p = readout(0,k)
        a, q = p.as_integer_ratio()
        residual_q = q
        for prime in primes:
            assert all(prime % d for d in range(2,isqrt(prime)+1))
            assert residual_q % prime == 0
            while residual_q % prime == 0:
                residual_q //= prime
        assert residual_q == 1
        binary_depth = 8*k-2*k.bit_count()-1
        # Preserve one genuine odd prime residue and the exact binary numerator depth.
        modulus = 2**(binary_depth+1) * primes[1]
        terms = progressions(primes, modulus, a % modulus)
        cells = 16**k
        counts = cylinder_counts(q, cells, terms)
        total = sum(counts)
        assert counts == list(map(int, counts)) and min(counts)>0
        assert total == cylinder_counts(q, 1, terms)[0]
        assert max(abs(cells*c-total) for c in counts) <= 2*cells*len(terms)
        rows.append({
            "order": k, "odd_prime_retained": primes[1],
            "binary_numerator_depth": binary_depth, "cells": cells,
            "min_reduced_numerators_per_cell": min(counts), "ensemble_size": total,
        })
    return rows


if __name__ == "__main__":
    print(json.dumps({"actual_shells": shell_checks(), "conditioned_orders": prefix_checks()},
                     indent=2))

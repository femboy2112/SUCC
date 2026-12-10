"""Exact reciprocal readouts on the BBP address towers. Python standard library."""
from fractions import Fraction as F
from functools import cache
from math import comb
import json

LANES = ((1, 4), (4, -2), (5, -1), (6, -1))


def valuation(x):
    if not x:
        raise ValueError("zero valuation is infinite")
    n, d = x.as_integer_ratio()
    return (n & -n).bit_length() - (d & -d).bit_length()


def meixner(k, x):
    choose = F(1)
    total = choose
    for i in range(1, k + 1):
        choose *= F(x - i + 1, i)
        total += comb(k, i) * (-15) ** i * choose
    return total


@cache
def lane_readout(n, j, k):
    z = n + F(j, 8)
    denominator = meixner(k, -z)
    # Evaluate the degree-(k−1) quotient on 0,...,k−1. Its Newton
    # coefficients multiply the geometric binomial moments 15^(−l).
    samples = [(1 - meixner(k, x) / denominator) / (x + z) for x in range(k)]
    value = F(0)
    for l in range(k):
        value += samples[0] / 15 ** l
        samples = [b-a for a,b in zip(samples, samples[1:])]
    return value / 120


def readout(n, k):
    return sum(w * lane_readout(n, j, k) for j, w in LANES)


def kick(t):
    return sum(F(w, 8 * (t-1) + j) for j, w in LANES)


def main():
    clocks, max_order = 39, 10
    reference = [F(0)]
    for n in range(1, clocks + 1):
        reference.append(16 * reference[-1] + kick(n))
    depth = 65
    tail_lower = [
        sum(kick(n+t) / 16 ** t for t in range(1, depth + 1))
        for n in range(clocks + 1)
    ]
    valuations = pairs = real_signs = perm_checks = backward_checks = 0
    summaries = []
    for k in range(1, max_order + 1):
        lam = 8*k - 2*k.bit_count() - 1
        p = [readout(n, k) for n in range(clocks+1)]
        residuals = [x + u for x,u in zip(p, reference)]
        for n, b in enumerate(residuals):
            assert valuation(b) == lam
            valuations += 1
            assert p[n] < tail_lower[n]
            real_signs += 1
            for m in range(n):
                assert valuation(b - residuals[m]) == lam + 1 + valuation(n - m)
                pairs += 1
        for a in range(1, 6):
            scale = 2 ** a
            normalized = [(b-residuals[0])/2**(lam+1) for b in residuals[:scale]]
            residues = {x.numerator * pow(x.denominator, -1, scale) % scale for x in normalized}
            assert len(residues) == scale
            perm_checks += 1
        # On every checked reverse tower the unique cheapest squared term is t=k.
        for j,w in LANES:
            for n in (0, 1, 13):
                z = n + F(j, 8)
                costs = [valuation(16**t * meixner(k, -1-t)**2 / (z-1-t))
                         for t in range(2*k+4)]
                assert [i for i,v in enumerate(costs) if v == min(costs)] == [k]
                backward_checks += 1
        assert valuation(residuals[0] + 1) == 0
        q = p[0].denominator
        length = (q.bit_length() - 1) // 4
        assert len({pow(16, i, q) for i in range(length)}) == length
        if k in (1, 4, 7, 10):
            lower = (tail_lower[0] - p[0]) * 16 ** k
            # T_m < 1 at every clock m; the omitted future is < 16^(-depth).
            upper = lower + F(1, 16 ** (depth-k))
            summaries.append({
                "order": k, "origin_odd_denominator_bits": q.bit_length(),
                "origin_numerator_valuation": lam, "certified_period_lower_bound": length,
                "floor_10000_scaled_real_error": int(10000 * lower),
            })
            assert int(10000 * lower) == int(10000 * upper)
    print(json.dumps({
        "zero_seed_valuations": valuations, "all_clock_pairs": pairs,
        "certified_one_sided_real_errors": real_signs, "residue_permutations": perm_checks,
        "unique_minimum_reverse_tower_checks": backward_checks,
        "changed_origin_seed_halting_the_valuation_checks": max_order, "rows": summaries,
    }, indent=2))


if __name__ == "__main__":
    main()

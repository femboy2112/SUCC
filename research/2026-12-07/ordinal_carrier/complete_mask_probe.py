"""Integrate the two periodic-word ensembles and their lifts with exact integers."""
from fractions import Fraction
from itertools import product
from math import gcd
import json


def third_word(radix, depth, first, second, target):
    third, place = 0, 1
    for _ in range(depth):
        first, a = divmod(first, radix)
        second, b = divmod(second, radix)
        third += ((target - a - b) % radix) * place
        place *= radix
    return third


def ensemble_cells(numerators, den, bins, lift, radix):
    lifted = {n + d*den for n, d in product(numerators, range(lift))}
    full_den = den * lift
    assert {radix*x % full_den for x in lifted} == lifted
    counts = [0] * bins
    remainders = [0] * bins
    for x in lifted:
        bin_index, tail = divmod(x * bins, full_den)
        counts[bin_index] += 1
        remainders[bin_index] += tail
    size = len(lifted)
    return [(Fraction(c, size), Fraction(t, size * full_den))
            for c, t in zip(counts, remainders)]


def run():
    rows = []
    for radix, depth, lift in [(4, 1, 3), (4, 2, 5), (16, 1, 17), (16, 2, 3)]:
        bins = radix**depth
        target = next(v for v in range(radix) if v not in (0, (-3) % radix))
        triple = {bins*bins*a + bins*b + third_word(radix, depth, a, b, target)
                  for a, b in product(range(bins), repeat=2)}
        alternating = set(range(1, bins+1))
        assert gcd(lift, radix) == 1 and len(triple) == bins*bins
        mass = Fraction(bins**3 - 1, bins**3 + bins)
        for cover in (1, lift):
            x = ensemble_cells(triple, bins**3-1, bins, cover, radix)
            y = ensemble_cells(alternating, bins+1, bins, cover, radix)
            for (px, tx), (py, ty) in zip(x, y):
                assert mass*px + (1-mass)*py == Fraction(1, bins)
                assert mass*tx + (1-mass)*ty == Fraction(1, 2*bins)
            # Either component alone has a biased conditional within-bin mean.
            assert any(2*t != p for p, t in x)
            assert any(2*t != p for p, t in y)
        rows.append(dict(radix=radix, depth=depth, bins=bins, lift=lift,
                         triple_words=len(triple), complementary_words=len(alternating),
                         exact_occupied_triples_per_law=2*bins*bins))
    return rows


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))

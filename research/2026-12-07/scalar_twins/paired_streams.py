"""Exact group identities and finite invariant-law controls for the diagonal."""
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from dyadic_pulses import packet


def run():
    # Cyclic grid with odd order so the radix map is a permutation.
    q=31
    support={0:5,1:1,16:1,8:1,4:1,2:1}
    assert {16*k%q:v for k,v in support.items()}==support
    product_mass={(s,r):v for s,v in support.items() for r in range(q)}
    joined={((s-r)%q,r):v for (s,r),v in product_mass.items()}
    left,right=Counter(),Counter()
    for (x,r),weight in joined.items():
        assert joined[16*x%q,16*r%q]==weight
        left[x]+=weight
        right[r]+=weight
    assert len(set(left.values()))==len(set(right.values()))==1
    diagonal=off=0
    for a,b in product(range(-5,6),repeat=2):
        distribution=Counter()
        for (x,r),weight in joined.items():
            distribution[(a*x+b*r)%q]+=weight
        if a==b:
            genuine=Counter()
            for s,v in support.items():
                genuine[a*s%q]+=q*v
            assert distribution==genuine
            diagonal+=1
        else:
            assert len(distribution)==q and len(set(distribution.values()))==1
            off+=1
    # BBP pulses expressed relative to a late physical start, avoiding enormous zero padding.
    J=4
    start=16**J
    gates=[0,2,6,10,12,16]
    z=sum(Fraction(packet(start+k),16**(k+10*J)) for k in gates)
    baseline=Fraction(37,73)
    for n in range(81):
        x=16**n*(baseline-z)%1
        r=16**n*z%1
        assert (x+r)%1==16**n*baseline%1
    wrong=sum(((16**n*(baseline-z))%1+(16**(n+1)*z)%1)%1!=16**n*baseline%1 for n in range(81))
    assert wrong>0
    # Haar's within-bin tail can be integrated exactly for these rational atoms.
    # Atoms on a bin edge also check the half-open digit convention.
    carry_cells = 0
    atoms = [Fraction(0), Fraction(1, 16), Fraction(2, 5), Fraction(37, 73)]
    for modulus in (16, 256):
        for source in atoms:
            source_word, v = divmod(source * modulus, 1)
            for correction_word in range(modulus):
                for lower, upper in ((0, v), (v, 1)):
                    if lower == upper:
                        continue
                    u = (lower + upper) / 2
                    r = (correction_word + u) / modulus
                    x_word = int(((source - r) % 1) * modulus)
                    assert x_word == (source_word - correction_word - int(u > v)) % modulus
                    carry_cells += 1
    filters = (
        ((1,), (1,)), ((1,), (0, 1)), ((0, 1), (1,)),
        ((16,), (0, 1)), ((16, -1), (0,)), ((1, -3, 2), (1, 13, 1)),
    )
    filter_clocks = 0
    for a, b in filters:
        A = sum(weight * 16**lag for lag, weight in enumerate(a))
        B = sum(weight * 16**lag for lag, weight in enumerate(b))
        for n in range(18):
            actual = sum(weight * (16**(n + lag) * (baseline - z) % 1)
                         for lag, weight in enumerate(a))
            actual += sum(weight * (16**(n + lag) * z % 1)
                          for lag, weight in enumerate(b))
            predicted = 16**n * (A * baseline + (B - A) * z)
            assert actual % 1 == predicted % 1
            if A == B:
                assert actual % 1 == 16**n * A * baseline % 1
            filter_clocks += 1
    for n in range(81):
        x = 16**n * (baseline - z) % 1
        first = (x + 16**(n + 1) * z) % 1
        second = (x + 16**(n + 2) * z) % 1
        assert (17 * first - second) % 1 == 16**(n + 1) * baseline % 1
    return dict(two_observer_decodings=81, integer_filter_clock_identities=filter_clocks, finite_carry_cells=carry_cells, diagonal_character_histograms=diagonal, off_diagonal_uniform_histograms=off,
                pulsed_sum_identities=81, one_tick_pairing_mutations=wrong)


if __name__=="__main__":
    print(json.dumps(run(),indent=2))

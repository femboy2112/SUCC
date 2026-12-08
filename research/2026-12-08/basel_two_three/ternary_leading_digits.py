"""Exact most-significant-digit decoder tested against the chronological source."""
import json
from collections import Counter
from fractions import Fraction as F
from ternary_birth_depth import depths, valuation


def predicted(n):
    top, exponent = 1, 0
    while 3*top <= 8*n:
        top *= 3
        exponent += 1
    if exponent%2==0 or 8*n>=2*top:
        return exponent, 0
    loss = 1 + int(8*n>=5*(top//3))
    return exponent-loss, loss


def main():
    last = 300000
    raw = depths(last)
    losses = Counter()
    for n in range(1,last+1):
        expected, loss = predicted(n)
        assert raw[n] == max(0,expected-1)
        losses[loss] += 1
    original = mutant = F(0)
    first_third_case = None
    for n in range(1,129):
        row = [(F(w,8*(n-1)+j),j) for j,w in ((1,4),(4,-2),(5,-1),(6,-1))]
        original = 16*original + sum(r for r,j in row)
        mutant = 16*mutant + sum(r for r,j in row if j!=5)
        value, loss = predicted(n)
        assert valuation(original.denominator)==value
        if loss==2 and first_third_case is None:
            first_third_case = n
            assert valuation(mutant.denominator)>value
    assert len(losses)==3 and first_third_case is not None
    print(json.dumps({"clocks":last,"full_fraction_comparisons":128,
                      "number_of_clocks_by_lost_rank":dict(sorted(losses.items())),
                      "first_double_loss_rejecting_omitted_lane_five":first_third_case},
                     indent=2))


if __name__ == "__main__":
    main()

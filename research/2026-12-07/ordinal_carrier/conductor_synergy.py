"""Count a finite lower-conductor share and higher-conductor carrier exactly."""
from collections import Counter
from fractions import Fraction
import json


def run():
    p, large, small, other, bins = 5, 3125, 125, 127, 16
    grid = large * other
    signatures = []
    worst = Fraction(0)
    output = Counter()
    residuals = Counter()
    marginal_given_t = [Counter() for _ in range(small)]
    for a in range(1, large, p):
        row = Counter()
        for t in range(small):
            target = ((large // small) * t - a) % large
            z = ((other*target + large-1) // large) % other
            summed = ((a-t*(large//small))*other + z*large) % grid
            assert summed * other < grid
            output[summed*bins//grid] += 1
            row[z*bins//other] += 1
            marginal_given_t[t][z] += 1
            residuals[(t, z)] += 1
        local = max(abs(Fraction(row[i]*bins, small)-1) for i in range(bins))
        worst = max(worst, local)
        signatures.append(tuple(row[i] for i in range(bins)))
    assert all(m == marginal_given_t[0] for m in marginal_given_t)
    assert len(output) == 1 and 0 in output and len(set(signatures)) > 1
    return dict(scope="changed-source two-prime control", carrier_denominator=large,
                maximum_same_prime_denominator=small, other_prime=other, measured_bins=bins,
                pairs=sum(output.values()), output_bins=dict(output),
                exact_other_marginal_matches_across_fresh_values=small,
                maximum_relative_single_bin_deviation=str(worst))


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))

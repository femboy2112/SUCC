"""Finite marked-character controls. Phases are exponents mod 3."""
import json
from itertools import product
from fractions import Fraction as F
from collections import defaultdict, Counter


def root_counts(values):
    counts = [0, 0, 0]
    for exponent in values:
        counts[exponent % 3] += 1
    return counts


def main():
    # In the probe only, the adaptive mark is a sign character of an independent
    # two-state clock. It multiplies each vector by the same modulus-one factor.
    points = list(product(range(3), repeat=4))
    pairs = list(product(range(1, 5), (1, 2)))
    comparisons = 0
    for m, h in pairs:
        for n, k in pairs:
            counts = root_counts(k * sum(x[:n]) - h * sum(x[:m]) for x in points)
            if (m, h) == (n, k):
                assert counts == [81, 0, 0]
            else:
                assert counts == [27, 27, 27]
            comparisons += 1
    # Let e(S) be (-1)^G with a sign flip when two hidden ternary
    # coordinates are both zero.
    obs = [(g, x, (-1)**g * (-1 if x[1] == x[3] == 0 else 1))
           for g in (0, 1) for x in points]
    assert sum(s for _, _, s in obs) == 0
    conditional = []
    for m in range(5):
        by_word = defaultdict(int)
        visits = Counter()
        for g, x, sign in obs:
            key = (g, x[:m])
            by_word[key] += sign
            visits[key] += 1
        conditional.append([F(by_word[g, x[:m]], visits[g, x[:m]])
                            for g, x, _ in obs])
    norm = lambda values: sum(a*a for a in values) / len(values)
    scores = []
    costs = []
    for m in range(1, 5):
        # Residual and test carry the same ternary transport. Removing it
        # leaves the conditional sign and the clock orientation (-1)^G.
        score = sum(y * (-1)**g for (g, _, _), y in zip(obs, conditional[m])) / len(obs)
        assert score == F(7, 9)
        scores.append(str(score))
        costs.append(norm([a-b for a, b in zip(conditional[m], conditional[m-1])]))
    assert sum(costs) == norm(conditional[-1]) - norm(conditional[0]) == F(32, 81)
    assert costs[0] == costs[2] == 0 and costs[1] * costs[3] > 0
    # Force all strands equal. The rank-1 and rank-4 directions then coincide.
    mutated = root_counts(4*j - j for j in range(3))
    assert mutated == [3, 0, 0]
    print(json.dumps({"ranks": 4, "frequencies": [1, 2],
                      "exact_gram_entries": comparisons,
                      "clock_unconditional_h1": 0,
                      "clock_conditioned_h1_scores": scores,
                      "transported_innovation_energies": list(map(str, costs)),
                      "reused_strand_mutation_counts": mutated}, indent=2))


if __name__ == "__main__":
    main()

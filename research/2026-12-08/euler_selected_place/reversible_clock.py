"""Exact controls for an invertible variable-length binary observation clock."""

import json
from collections import Counter
from fractions import Fraction
from itertools import product


WORDS = ("000", *(format(n, "04b") for n in range(2, 15)), "11110", "11111")
WEIGHTS = tuple(Fraction(1, 2 ** len(word)) for word in WORDS)


def parse(bits):
    labels = []
    while bits:
        label, word = next((i, w) for i, w in enumerate(WORDS) if bits.startswith(w))
        labels.append(label)
        bits = bits[len(word):]
    return tuple(labels)


def top_tree_lengths(leaves):
    # A fair first bit enters either subtree with probability one half.
    best = {1: [Fraction(0)]}
    for count in range(2, leaves + 1):
        lengths = {
            1 + (a + b) / 2
            for left in range(1, count)
            for a in best[left]
            for b in best[count - left]
        }
        best[count] = sorted(lengths, reverse=True)[:2]
    return best[leaves]


def main():
    five_bit_leaves = Counter()
    for n in range(32):
        matches = [i for i, word in enumerate(WORDS) if format(n, "05b").startswith(word)]
        assert len(matches) == 1
        five_bit_leaves[matches[0]] += 1
    assert tuple(Fraction(five_bit_leaves[i], 32) for i in range(16)) == WEIGHTS
    for labels in product(range(16), repeat=3):
        assert parse("".join(WORDS[i] for i in labels)) == labels

    mean_length = sum(len(word) * p for word, p in zip(WORDS, WEIGHTS))
    maxima = top_tree_lengths(16)
    assert maxima == [4, mean_length] and mean_length == Fraction(63, 16)

    for length in range(1, 5):
        masses = Counter()
        for left, right in product(range(16), repeat=2):
            bits = WORDS[left] + WORDS[right]
            mass = WEIGHTS[left] * WEIGHTS[right] / mean_length
            for offset in range(len(WORDS[left])):
                masses[bits[offset:offset + length]] += mass
        assert len(masses) == 2 ** length
        assert set(masses.values()) == {Fraction(1, 2 ** length)}

    collision = sum(p * p for p in WEIGHTS)
    adjacent = sum(p * WEIGHTS[(i + 1) % 16] for i, p in enumerate(WEIGHTS))
    first_distance = sum(
        abs(i - j) * p * q for i, p in enumerate(WEIGHTS) for j, q in enumerate(WEIGHTS)
    )
    distance = first_distance / (16 - collision)
    excess = 16 * (collision * (1 - distance) + adjacent * distance) - 1
    assert excess == Fraction(10035, 174016)
    print(json.dumps({
        "first_label_counts_among_all_five_bit_prefixes": [five_bit_leaves[i] for i in range(16)],
        "exact_round_trips_for_three_labels": 16 ** 3,
        "all_offset_bit_words_verified_through_length": 4,
        "two_largest_distinct_mean_lengths": [str(x) for x in maxima],
        "entropy_deficit_bits_per_hex_tick": str(4 - mean_length),
        "collision": str(collision),
        "adjacent_overlap": str(adjacent),
        "mean_phase_distance": str(distance),
        "signed_tent_excess": str(excess),
    }, indent=2))


if __name__ == "__main__":
    main()

"""Exact same-time and conditionally shuffled word tests on original BBP shells."""
import json
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from math import prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "inferential_dichotomies"))
from marked_holdout import read_streams
from prime_fibers import SMALL, depth, prime_sieve, select_prime, source_windows

LENGTH = 4
MESH = 16 ** LENGTH
WORDS = ("0", "e1")
TOLERANCE = Fraction(1, 4)


@cache
def atypical(label, word):
    string = format(label, f"0{LENGTH}x")
    trials = LENGTH - len(word) + 1
    successes = sum(string.startswith(word, j) for j in range(trials))
    return abs(Fraction(successes, trials) - Fraction(1, 16 ** len(word))) >= TOLERANCE


@cache
def event(total, word):
    return any(atypical((total + carry) % MESH, word) for carry in range(3))


def original_shell(size, digits, local_depths=(2, 1, 1), lag=16):
    high = 2 * size + lag - 1
    primes = prime_sieve(8 * high)
    prime, order = select_prime(size, primes)
    envelope = prod(q ** depth(8 * high, q) for q in primes)
    max_ks = [depth(8 * high, q) for q in SMALL]
    moduli = [q ** ell for q, ell in zip(SMALL, local_depths)]
    inverses = [pow(envelope // q ** k, -1, modulus)
                for q, k, modulus in zip(SMALL, max_ks, moduli)]
    prime_unit_inverse = pow(envelope // prime, -1, prime)
    cells = defaultdict(list)
    seen_carries = Counter()
    for n, u, delta, start, end, ks in source_windows(size, high, lag, local_depths, envelope):
        numerator = 4 * pow(16, n - (prime + 7) // 8, prime) % prime
        assert u * prime_unit_inverse % prime == numerator
        primary = numerator * (envelope // prime)
        complement = (u - primary) % envelope
        a = primary * MESH // envelope
        c = complement * MESH // envelope
        raw = u * MESH // envelope
        completed = int(digits[n-1:n-1+LENGTH], 16)
        carry = (raw - a - c) % MESH
        tail_carry = (completed - raw) % MESH
        assert carry <= 1 and tail_carry <= 1
        seen_carries[(carry, tail_carry)] += 1
        labels = []
        for q, max_k, k, inverse, modulus in zip(SMALL, max_ks, ks, inverses, moduli):
            divisor = q ** (max_k - k)
            assert delta % divisor == 0
            labels.append(delta // divisor * inverse % modulus)
        cell = ("cut", n) if start != end else (start, n % 9, *labels)
        cells[cell].append((a, c, completed))
    return cells, prime, order, seen_carries


def rank_permutations(cells, word):
    # Accumulate the physical hit-count changes as a single rank parameter advances.
    jumps = Counter()
    baseline = 0
    for rows in cells.values():
        count = len(rows)
        orbit = [sum(event((a + rows[(i+shift) % count][1]) % MESH, word)
                     for i, (a, _, _) in enumerate(rows)) for shift in range(count)]
        baseline += orbit[0]
        for j in range(1, count):
            jumps[Fraction(j, count)] += orbit[j] - orbit[j-1]
    size = sum(map(len, cells.values()))
    previous = Fraction()
    integral = Fraction()
    hits = baseline
    for edge, increment in sorted(jumps.items()):
        integral += (edge-previous)*hits
        previous, hits = edge, hits+increment
    integral += (1-previous)*hits
    examples = {}
    for t in (Fraction(0), Fraction(1,3), Fraction(1,2)):
        examples[str(t)] = baseline + sum(v for edge, v in jumps.items() if edge <= t)
    return integral/size, examples


def test_word(cells, word, atypical_labels):
    size = sum(map(len, cells.values()))
    actual = completed = naive_misses = product_pairs = 0
    shuffled = Fraction()
    tv = Fraction()
    likelihood_at_least_four = 0
    for rows in cells.values():
        count = len(rows)
        a_counts = Counter(a for a, _, _ in rows)
        c_counts = Counter(c for _, c, _ in rows)
        pair_counts = Counter((a, c) for a, c, _ in rows)
        tv += count - sum(min(Fraction(count, MESH), x) for x in a_counts.values())
        product_pairs += count ** 2
        shuffled_hits = sum(x*y for a, x in a_counts.items() for c, y in c_counts.items()
                            if event((a+c) % MESH, word))
        shuffled += Fraction(shuffled_hits, count)
        for a, c, true_word in rows:
            hit = event((a+c) % MESH, word)
            atypical_true = atypical(true_word, word)
            assert not atypical_true or hit
            actual += hit
            completed += atypical_true
            naive_misses += atypical_true and not atypical((a+c) % MESH, word)
            likes_high = pair_counts[a,c] * count >= 4 * a_counts[a] * c_counts[c]
            likelihood_at_least_four += hit and likes_high
    shuffled /= size
    tv /= size
    assert shuffled <= 3*Fraction(atypical_labels, MESH) + tv
    assert Fraction(actual-likelihood_at_least_four, size) <= 4*shuffled
    cyclic_integral, cyclic_examples = rank_permutations(cells, word)
    assert cyclic_integral == shuffled and cyclic_examples["0"] == actual
    return dict(authentic_cover_hits=actual, completed_hits=completed,
                true_hits_missed_if_carry_removed=naive_misses,
                authentic_cover_hits_with_ratio_ge_four=likelihood_at_least_four,
                exact_shuffle_probability=str(shuffled), possible_ordered_pairs=product_pairs,
                averaged_carrier_tv=str(tv), chronological_rank_shift_hits=cyclic_examples)


def refinement_control():
    # A finite side observation may itself depend on both measured variables.
    rows = []
    for n in range(433):
        o = n % 3
        a = (n*n + n//5) % 11
        c = ((-a if n % 5 else 2*a) + n//80) % 11
        witness = int((a + 2*c + n//9) % 7 < 3)
        rows.append((o, a, c, witness))

    def projected(columns):
        return Counter(tuple(row[i] for i in columns) for row in rows)

    obs = projected((0,))
    oa, oc, oac = projected((0,1)), projected((0,2)), projected((0,1,2))
    ow = projected((0,3))
    owa, owc, owac = projected((0,3,1)), projected((0,3,2)), projected((0,3,1,2))
    for o, a, c, w in rows:
        original = Fraction(oac[o,a,c]*obs[o,], oa[o,a]*oc[o,c])
        refined = Fraction(owac[o,w,a,c]*ow[o,w], owa[o,w,a]*owc[o,w,c])
        numerator = Fraction(owac[o,w,a,c], oac[o,a,c])*Fraction(ow[o,w], obs[o,])
        denominator = Fraction(owa[o,w,a], oa[o,a])*Fraction(owc[o,w,c], oc[o,c])
        assert refined/original == numerator/denominator
        assert original*numerator <= refined

    def q(cell_col):
        cells = defaultdict(list)
        for row in rows:
            cells[tuple(row[i] for i in cell_col)].append(row)
        total = Fraction()
        for group in cells.values():
            hits = sum((x[1]+y[2]) % 11 == 0 for x in group for y in group)
            total += Fraction(hits, len(group))
        return total/len(rows)

    coarse, refined = q((0,)), q((0,3))
    assert refined**2 <= 2*coarse
    return dict(records=len(rows), two_label_coarse_null=str(coarse),
                two_label_refined_null=str(refined), bayes_ratio_identities=len(rows))


def controls():
    # An odd circle grid: negation locks the sum and doubling permutes the grid.
    grid = MESH + 1
    rows = {}
    for sign in (-1, 1):
        counts = Counter()
        for i in range(grid):
            a = MESH*i // grid
            c = MESH*((sign*i) % grid) // grid
            y = MESH*(((1+sign)*i) % grid) // grid
            counts["cover"] += event((a+c) % MESH, "0")
            counts["true"] += atypical(y, "0")
        rows[str(sign)] = dict(counts)
    assert rows["-1"] == dict(cover=grid, true=grid)
    assert 0 < rows["1"]["true"] <= rows["1"]["cover"] < grid//5
    # A seam can require both nonnegative increments at once.
    x = Fraction(3, 4*MESH)
    y = Fraction(3, 4*MESH)
    tail = Fraction(3, 4*MESH)
    assert (MESH*(x+y+tail))//1 - (MESH*x)//1 - (MESH*y)//1 == 2
    return dict(grid=grid, synthetic_signs=rows, raw_plus_completion_carry_two=True, refinement=refinement_control())


def main():
    lengths = (1009, 4093, 8191)
    # Source calibration and two larger shells on the same preselected readouts.
    streams, guard = read_streams(2 * max(lengths) + LENGTH)
    counts = {w: sum(atypical(a, w) for a in range(MESH)) for w in WORDS}
    answers = {}
    for size in lengths:
        cells, prime, order, carries = original_shell(size, streams[0])
        answers[size] = dict(prime=prime, order=order, cells=len(cells),
                             actual_carries={f"{i}+{j}":n for (i,j),n in sorted(carries.items())},
                             tests={w: test_word(cells, w, counts[w]) for w in WORDS})
    assert any(answers[b]["tests"]["0"]["true_hits_missed_if_carry_removed"] for b in lengths)
    return dict(length=LENGTH, uniform_labels=MESH, word_tolerance=str(TOLERANCE),
                label_counts=counts, completed_bbp_machin_guard=guard,
                instrument=dict(address=9, local_depths=[2,1,1], lag=16),
                conditioning="cell frequency times independent within-cell marginals",
                shells=answers, controls=controls())


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))

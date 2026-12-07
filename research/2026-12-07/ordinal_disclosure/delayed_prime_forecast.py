"""Exact forecast and delayed canonical-numerator checks on authentic BBP shells."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "ordinal_carrier"))
from causal_prime_memory_probe import states
from clock_depth_probe import PRIMES, authentic_rows, largest_power

RETURN_LAG = 16
BINS = 16


def projected_forecasts(records, simultaneous=None):
    """Compare four prequential predictions against exact joint multiplicities."""
    length = len(records[0][3])
    hist = {}
    for masked in ((), (1,), (2,), (1, 2)):
        for k in range(length + 1):
            hist[masked, k] = Counter(
                (row[0], *(row[i] for i in masked), row[3][:k])
                for row in records
            )

    def counts(row, masked, k):
        return hist[masked, k][(row[0], *(row[i] for i in masked), row[3][:k])]

    current_high = future_high = jointly_high = steps = 0
    marked_gain_examples = 0
    min_steps, max_steps = length + 1, 0
    for index, row in enumerate(records):
        def interaction(k):
            return Fraction(counts(row, (1, 2), k) * counts(row, (), k),
                            counts(row, (1,), k) * counts(row, (2,), k))

        gains = {(): Fraction(1), (1,): Fraction(1)}
        improved = 0
        for k in range(length):
            for masking in ((), (1,)):
                marked = masking + (2,)
                with_mark = Fraction(counts(row, marked, k+1), counts(row, marked, k))
                alone = Fraction(counts(row, masking, k+1), counts(row, masking, k))
                gains[masking] *= with_mark / alone
                if not masking:
                    improved += int(with_mark >= Fraction(9, 8)*alone
                                    and with_mark-alone >= Fraction(1, 100))
        for masking in gains:
            marked = masking + (2,)
            bulk_ratio = Fraction(counts(row, marked, length)*counts(row, masking, 0),
                                  counts(row, marked, 0)*counts(row, masking, length))
            assert gains[masking] == bulk_ratio
        assert gains[()] / gains[(1,)] == interaction(0) / interaction(length)
        strong = interaction(0) >= Fraction(3, 2)
        future = gains[()] >= Fraction(3, 2)
        current_high += strong
        future_high += future
        jointly_high += strong and future
        if simultaneous is not None and not (strong and future):
            simultaneous.discard(index)
        marked_gain_examples += gains[()] != 1
        if strong:
            min_steps = min(min_steps, improved)
            max_steps = max(max_steps, improved)
        steps += improved
    return dict(records=len(records), observer_cells=len(hist[(), 0]),
                future_observer_singletons=sum(count == 1 for count in hist[(), length].values()),
                exact_four_likelihood_identities=len(records),
                exact_chronological_products=2*len(records), current_ratio_ge_3_2=current_high,
                future_ratio_ge_3_2=future_high, both_ratios_ge_3_2=jointly_high,
                nonunit_future_ratios=marked_gain_examples,
                steps_above_both_thresholds=steps,
                step_range_on_current_witness=[min_steps,max_steps] if current_high else [])


def run(shell, gap):
    true_rows, _ = authentic_rows(shell, BINS)
    width, radix = 0, 1
    while radix < 24*shell:
        width, radix = width+1, radix*16
    high = 2*shell + gap + width + RETURN_LAG + 1
    assert 8*high <= 24*shell
    thresholds = {p:largest_power(p, 8*shell) for p in PRIMES}
    cuts = [i for i in range(shell+1, high+1)
            if any((8*i)//thresholds[p] != (8*(i-1))//thresholds[p]
                   or largest_power(p,8*i) != largest_power(p,8*(i-1))
                   for p in PRIMES)]
    experiments = {}
    simultaneous = set(range(len(true_rows)))
    for p in PRIMES:
        denominator = largest_power(p, 24*shell)
        native, deep, _ = states(p, thresholds[p], high)
        numbers = [((deep[k+RETURN_LAG] - deep[k]) % native) * (denominator//native)
                   for k in range(high-RETURN_LAG+1)]
        clean_count = correct = clean_wrong_age = outside_fails = binary_matches = 0
        rows = []
        for n, clock, label, components in true_rows:
            a, s, _, _ = components[p]
            assert a == BINS * numbers[n] // denominator
            start = n + gap
            word = tuple(16 * numbers[k] // denominator for k in range(start, start+width))
            binary_word = tuple((-pow(denominator,-1,16)*numbers[k+1]) % 16
                                for k in range(start,start+width))
            code = 0
            for digit in word:
                code = 16*code+digit
            numerator = -((-denominator*code)//radix)
            present = pow(16, -gap, denominator) * numerator % denominator
            wrong = pow(16, -gap-1, denominator) * numerator % denominator
            clean = (bisect_right(cuts,n) ==
                     bisect_right(cuts,start+width+RETURN_LAG))
            if clean:
                assert numerator < denominator and present == numbers[n]
                assert binary_word == word
                assert radix*numbers[start]//denominator == code
                clean_wrong_age += wrong != numbers[n]
                binary_matches += width
                clean_count += 1
            else:
                outside_fails += present != numbers[n]
            correct += present == numbers[n]
            rows.append((label, a, s, word))
        summary = projected_forecasts(rows, simultaneous)
        coarse = projected_forecasts([(n % 9,a,s,f) for (n,*_),(_,a,s,f) in zip(true_rows,rows)])
        revealed = projected_forecasts([(n,a,s,f) for (n,*_),(_,a,s,f) in zip(true_rows,rows)])
        assert revealed["nonunit_future_ratios"] == 0
        assert coarse["nonunit_future_ratios"] > 0
        assert clean_count and clean_wrong_age > 0
        experiments[p] = dict(grid=denominator, starts=len(rows), free_windows=clean_count,
                              exact_full_state_recoveries_on_all_starts=correct,
                              off_window_full_state_failures=outside_fails,
                              clean_wrong_age_rejections=clean_wrong_age,
                              low_binary_nibble_checks=binary_matches,
                              native_label=summary, address_only=coarse,
                              fully_revealed_nonunit_scores=revealed["nonunit_future_ratios"])
    return dict(shell=shell, physical_gap=gap, hexadecimal_reads=width, measured_mesh=BINS,
                low_mantissa_digits=1, filters=thresholds, primes=experiments,
                all_three_actual_likelihoods_both_ge_3_2=len(simultaneous))


if __name__ == "__main__":
    print(json.dumps([run(2053, 19),run(4099, 47)], indent=2))

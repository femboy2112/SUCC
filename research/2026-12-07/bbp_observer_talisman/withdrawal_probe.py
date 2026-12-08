"""Replay a frozen cut model and a raw BBP port after withdrawing the instrument.

Run directly with Python 3 from any directory. Standard output is the JSON receipt.
"""

from collections import deque
from fractions import Fraction
from functools import partial
import json
from math import ceil
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from observational_succ.duck_bbp import forcing, tail_budget
from observational_succ.integer_bbp_carrier import IntegerState, step


def floor(value):
    return value.numerator // value.denominator


def acquire_cut(terms):
    # Only observe forcing at clocks 1..terms. The inherited tail budget depends
    # on the clock number alone, so it reads no later source value.
    scale = 16**terms
    low = sum((forcing(m) / 16**m for m in range(1, terms + 1)), Fraction())
    return low, low + tail_budget(terms) / scale


def frozen_answer(bracket, clock, query):
    low, high = bracket
    scale = 16**clock
    winding = floor(scale * low)
    if floor(scale * high) != winding:
        return None
    threshold = (winding + query) / scale
    if threshold < low:
        return True
    if high < threshold:
        return False
    return None


def atan_bracket(denominator, terms):
    # Alternating arctangent series enclosed between consecutive partial sums.
    total = Fraction()
    for j in range(terms):
        total += Fraction((-1)**j, (2*j + 1) * denominator**(2*j + 1))
    adjacent = total + Fraction((-1)**terms, (2*terms + 1) * denominator**(2*terms + 1))
    return min(total, adjacent), max(total, adjacent)


def machin_bracket():
    low5, high5 = atan_bracket(5, 128)
    low239, high239 = atan_bracket(239, 128)
    return low5 - high239 / 4, high5 - low239 / 4  # Machin's pi/16


def reference_answer(bracket, clock, query):
    # Independent readout: {v} > q iff floor(v) == floor(v-q) for
    # irrational v and rational 0 < q < 1. Check both floors were certified.
    low, high = (endpoint * 16**clock for endpoint in bracket)
    assert floor(low) == floor(high) and floor(low - query) == floor(high - query)
    return floor(low) == floor(low - query)


def adaptive_path(answer, initial_query):
    clock, query = 2, initial_query
    records = []
    for _ in range(4):
        bit = answer(clock, query)
        assert bit is not None, "adaptive policy reached an unresolved comparison"
        records.append([clock, str(query), bit])
        # Each choice uses the answer at the just-completed clock.
        clock = 2*clock + (2 if bit else 1)
        query = Fraction(2, 7) if bit else Fraction(5, 7)
    return records


def cut_experiment():
    terms = 36
    bracket = acquire_cut(terms)
    reference = machin_bracket()
    assert bracket[0] <= reference[0] < reference[1] <= bracket[1]
    independent = lambda n, q: reference_answer(reference, n, q)
    frozen = lambda n, q: frozen_answer(bracket, n, q)

    # The observer retained no query table. Two warmup answers simulate its past.
    warmup = [(0, Fraction(1, 6)), (0, Fraction(1, 5))]
    fixed = [(1, Fraction(1, 2)), (6, Fraction(3, 8)),
             (13, Fraction(7, 11)), (26, Fraction(9, 17)),
             (31, Fraction(2, 3))]
    assert set(warmup).isdisjoint(fixed)
    warmup_answers = [[n, str(q), frozen(n, q)] for n, q in warmup]
    fixed_answers = [[n, str(q), frozen(n, q)] for n, q in fixed]
    assert all(frozen(n, q) == independent(n, q) for n, q in warmup + fixed)
    path = adaptive_path(frozen, Fraction(1, 2))
    assert path == adaptive_path(independent, Fraction(1, 2))
    assert {n for n, _, _ in path}.isdisjoint(n for n, _ in warmup + fixed)
    # The first path used only its false branch. Exercise the other branch
    # separately as a follow-up calibration rather than a fresh holdout.
    alternate = adaptive_path(frozen, Fraction(1, 8))
    assert alternate == adaptive_path(independent, Fraction(1, 8))
    assert alternate[0][2] != path[0][2] and alternate[1][0] != path[1][0]
    assert frozen(96, Fraction(1, 2)) is None

    # Deliberate mutation at n=1, q=1/2: replace (k+q)/16 by q/16.
    missing_carry = bracket[0] > Fraction(1, 32)
    assert missing_carry and not frozen(1, Fraction(1, 2))
    return {
        "source_terms_retained": terms, "stored_bracket_width": str(bracket[1] - bracket[0]),
        "reference": "128-term Machin arctangent brackets and independent floor difference",
        "warmup": warmup_answers, "fixed_holdouts": fixed_answers, "adaptive_holdouts": path,
        "followup_opposite_branch_calibration": alternate,
        "clock_96_query_half": {"frozen": None, "reference": independent(96, Fraction(1, 2))},
        "clock_1_query_half_missing_carry": missing_carry,
    }


def four_poles(n):
    return (Fraction(4, 8*n - 7) - Fraction(2, 8*n - 4)
            - Fraction(1, 8*n - 3) - Fraction(1, 8*n - 2))


def observed_ports(last):
    # Reference only. Derive all labels from the unwrapped literal four poles.
    states = [Fraction()]
    for n in range(1, last + 3):
        states.append(16*states[-1] + four_poles(n))
    return [((states[n + 2] - states[n]) / 16) % 1 for n in range(last + 1)]


def predict_ports(start, last, initial):
    # At source clock n+2 the port indexed n is available. A transition
    # advances the physical clock by one, then uses forcing through n+3.
    state = mutant = initial
    predictions = []
    for n in range(start, last):
        state = (16*state + (forcing(n + 3) - forcing(n + 1)) / 16) % 1
        mutant = (16*mutant) % 1
        predictions.append((state, mutant))
    return predictions


def raw_experiment():
    start, last = 3, 35
    # Feed only a single early physical observation to the internal transition.
    initial = observed_ports(start)[start]
    predictions = predict_ports(start, last, initial)
    observations = observed_ports(last)  # fresh external labels, used only to score
    expected_digits, mutant_digits, exact_mismatches, digit_mismatches = [], [], [], []
    for n, (predicted, mutant) in enumerate(predictions, start + 1):
        expected = observations[n]
        assert predicted == expected
        expected_digit, mutant_digit = floor(16*expected), floor(16*mutant)
        expected_digits.append(format(expected_digit, "x"))
        mutant_digits.append(format(mutant_digit, "x"))
        if mutant != expected:
            exact_mismatches.append(n)
        if mutant_digit != expected_digit:
            digit_mismatches.append(n)
    assert exact_mismatches and digit_mismatches
    return {
        "anchor": {"n": start, "physical_clock": start + 2, "fraction": str(initial)},
        "verified_n": [start + 1, last], "exact_matches": len(predictions),
        "reference_last_fraction": str(observations[last]),
        "reference_hex_nibbles": "".join(expected_digits),
        "omitted_forcing_hex_nibbles": "".join(mutant_digits),
        "omitted_forcing_exact_mismatch_clocks": exact_mismatches,
        "omitted_forcing_nibble_mismatch_clocks": digit_mismatches,
    }


def current_address(earlier, later, bits):
    # Exact integer sensor. Expose only the requested fixed-width address of
    # the current raw port; both physical registers already exist at this tick.
    numerator = later.numerator * earlier.conductor - earlier.numerator * later.conductor
    denominator = 16 * earlier.conductor * later.conductor
    return (numerator % denominator) * (1 << bits) // denominator


def local_sensor(start, last, bits):
    states = deque([IntegerState()], maxlen=3)
    while states[-1].n < last + 2:
        current, _ = step(states[-1])
        states.append(current)
        n = current.n - 2
        if n >= start:
            yield n, partial(current_address, states[0], current, bits)


def interval_address(bracket, bits):
    # A lifted [low, high) may straddle the circle seam. A single lifted
    # address certifies a unique circular address even after a full turn.
    low, high = bracket
    scale = 1 << bits
    first, last = floor(scale * low), ceil(scale * high) - 1
    return first % scale if first == last else None


def online_walk(start, last, read_bits):
    coarse = 1 << read_bits
    bracket, previous = None, 0
    rows = []
    for n, read_now in local_sensor(start, last, read_bits):
        depth = 4 + previous % 4
        address = None
        if bracket is not None:
            offset = (forcing(n + 2) - forcing(n)) / 16
            bracket = tuple(16*bound + offset for bound in bracket)
            address = interval_address(bracket, depth)
        acquired = None
        if address is None:
            acquired = read_now()
            bracket = (Fraction(acquired, coarse), Fraction(acquired + 1, coarse))
            address = interval_address(bracket, depth)
            assert address is not None
        rows.append((n, depth, address, acquired))
        previous = address
    return rows


def online_experiment():
    # Fixed before execution. Current source clock is n+2. Require both
    # self-prediction and repeated intervention, and exact replay of every row.
    start, last, read_bits = 3, 66, 20
    # Exact upper edges are excluded. Include a negative lift and a seam crossing.
    assert interval_address((Fraction(15, 16), Fraction(1)), 4) == 15
    assert interval_address((Fraction(-1, 16), Fraction(0)), 4) == 15
    assert interval_address((Fraction(31, 32), Fraction(33, 32)), 4) is None
    rows = online_walk(start, last, read_bits)
    reference = observed_ports(last)  # offline verifier after all decisions
    read_clocks = []
    for n, depth, address, acquired in rows:
        assert address == floor((1 << depth) * reference[n])
        if acquired is not None:
            assert acquired == floor((1 << read_bits) * reference[n])
            read_clocks.append(n)
    assert 1 < len(read_clocks) < len(rows) == last - start + 1
    return {
        "port_range_inclusive": [start, last], "physical_clock_offset": 2,
        "local_bits_per_read": read_bits, "external_read_clocks": read_clocks,
        "external_reads": len(read_clocks), "self_predictions": len(rows) - len(read_clocks),
        "verified_answers": len(rows),
        "transcript_columns": ["port_n", "query_bits", "answer", "local_20bit_read_or_null"],
        "transcript": rows,
    }


if __name__ == "__main__":
    print(json.dumps({
        "cut": cut_experiment(), "raw_port": raw_experiment(),
        "online_walker": online_experiment(),
    }, indent=2))

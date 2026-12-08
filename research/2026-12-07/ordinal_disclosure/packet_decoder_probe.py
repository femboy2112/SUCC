"""Exact two-digit packet decoder, with the authentic phase confined to validation."""
from collections import Counter
from fractions import Fraction
import json
from math import lcm
from pathlib import Path
import sys

research = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(research / "inferential_dichotomies"))
sys.path.insert(0, str(research / "ordinal_carrier"))
from marked_holdout import read_streams
from critical_packet_probe import coefficients, compiled as reference_state, grade

# Test distinct scales on either side of two different cutoff jumps.
RANGES = ((16, 97), (243, 277))
LENGTHS = (1, 2, 4, 8, 16, 24, 32)


def model_numerators(clocks):
    """Accumulate the packet polynomial once; integrate against 16^n−x^(8n)."""
    last = max(clocks)
    bound = 8*last + 2*grade(last) + 3
    unit = lcm(*range(1, bound+1))
    integrals = [0] + [unit//d for d in range(1, bound+1)]
    polynomial, previous = [], 0
    result = {}
    for n in clocks:
        cutoff = grade(n)
        for j in range(previous, cutoff):
            # polynomial / 2^(j+2) is the current packet prefix.
            polynomial = [2*v for v in polynomial]
            row = coefficients(j)
            required = j + len(row)
            polynomial.extend([0] * (required - len(polynomial)))
            for k, c in enumerate(row):
                polynomial[j+k] += c
        zeroth = sum(c*v for c, v in zip(polynomial, integrals[1:]))
        moment = sum(c*v for c, v in zip(polynomial, integrals[8*n+1:]))
        den = unit << (cutoff+2)
        num = (zeroth << (4*n)) - moment
        if n in (16, 32, 63, 64, 80, 95):
            assert Fraction(num, den) == reference_state(n, cutoff)
        result[n] = (256*num)//den
        previous = cutoff
    return result


def lifted(left, right):
    return 192 + (right - 16*left - 192) % 256


def candidate_words(reports, wrong_winding=False):
    """Decode without a clock, pi, forcing, hidden full numerator, or grade."""
    if not reports:
        raise ValueError("a report is required")
    num = reports[0]
    for left, right in zip(reports, reports[1:]):
        step = ((right-16*left) % 256 if wrong_winding else lifted(left, right))
        num = 16*num + step
    # P = num/(256*16^(L-1)); the last offset lies in (28/512,59/512).
    # Scaling by 16^L gives the true bin index in ((2*num+28)/32,(2*num+59)/32).
    cells = 16 ** len(reports)
    first = (2*num+28)//32
    last = (2*num+59-1)//32
    return [(x % cells) for x in range(first, last+1)]


def run():
    clocks = [n for begin, end in RANGES for n in range(begin, end)]
    numbers = model_numerators(clocks)
    end = max(clocks) + max(LENGTHS) + 8
    (digits, _), guard = read_streams(end)
    pi_floor = 3 * 16**end + int(digits, 16)
    all_stats = []
    for begin, stop in RANGES:
        stats = Counter()
        firsts = []
        for n in range(begin, stop):
            left = Fraction(pi_floor, 16**(end-n+1)) - Fraction(numbers[n], 256)
            right = left+Fraction(1, 16**(end-n+1))
            assert Fraction(7,128) < left < right < Fraction(59,512)
            stats["offset_enclosures"] += 1
            first = int(digits[n-1], 16)
            actual_pair = int(digits[n-1:n+1], 16)
            report = numbers[n] % 256
            stats["same_first_hex_digit"] += (report//16 == first)
            stats["different_two_digit_bins"] += (report != actual_pair)
            if n+1 < stop:
                g = lifted(report, numbers[n+1] % 256)
                assert g == numbers[n+1] - 16*numbers[n]
                stats["correct_windings"] += 1
                if grade(n+1)-grade(n) != 4:
                    firsts.append(dict(clock=n, lifted_numerator=g))
            for length in LENGTHS:
                if n+length > stop:
                    continue
                obs = [numbers[i] % 256 for i in range(n, n+length)]
                candidates = candidate_words(obs)
                true = int(digits[n-1:n-1+length], 16)
                assert 1 <= len(candidates) <= 2 and true in candidates
                stats["true_words_enclosed"] += 1
                stats["single_candidate"] += (len(candidates) == 1)
                stats["two_candidates"] += (len(candidates) == 2)
                stats["wrong_winding_misses"] += (true not in candidate_words(obs, True))
        assert stats["wrong_winding_misses"] and stats["different_two_digit_bins"] == stop-begin
        all_stats.append(dict(first=begin, last=stop-1, scale_crossings=firsts, counts=dict(stats)))
    return dict(phase_reference="matching BBP and Machin enclosures", phase_digits=end,
                lengths=LENGTHS, guard=guard, rows=all_stats)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))

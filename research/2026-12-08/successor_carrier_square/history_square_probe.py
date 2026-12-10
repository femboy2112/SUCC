"""Exact finite tests for the carrier square and its unit-clock histograms."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json


def baker(x, y, b):
    digit = int(b*x)
    return b*x-digit, (digit+y)/b


def inverse(x, y, b):
    digit = int(b*y)
    return (x+digit)/b, b*y-digit


def pearson(words, total_cells):
    counts = Counter(words)
    size = len(words)
    return F(total_cells * sum(c*c for c in counts.values()), size*size) - 1


def histogram_floor(size, cells):
    residue = size % cells
    return F(residue*(cells-residue), size*size)


def words_at(tape, times, width):
    return [tuple(tape[n:n+width]) for n in times]


def check():
    cases = 0
    for b in (2, 3, 16):
        for den in (2, 7, 16):
            for x, y in product((F(i, den) for i in range(den)), repeat=2):
                assert inverse(*baker(x, y, b), b) == (x, y)
                assert baker(*inverse(x, y, b), b) == (x, y)
                cases += 1

    # Forecast the post-jump window from one pre-jump window, including reverse time.
    window_cases = 0
    for b in (2, 3, 16):
        for past, future, d in ((0, 1, -1), (1, 2, 0), (1, 1, 1), (1, 1, -1), (1, 0, 3)):
            W = tuple(range(-past, future))
            target = tuple(i+d for i in W)
            coords = sorted(set(W) | set(target))
            predictions = {}
            for values in product(range(b), repeat=len(coords)):
                tape = dict(zip(coords, values))
                source_word = tuple(tape[i] for i in W)
                predictions.setdefault(source_word, set()).add(tuple(tape[i] for i in target))
            expected = b**len(set(target) - set(W))
            assert all(len(v) == expected for v in predictions.values())
            window_cases += 1

    # Exhaust independent full words and average exactly. Consecutive observations overlap.
    references = []
    for b, width, times in [(2, 3, (0, 1, 2, 4)), (3, 2, (0, 1, 3)),
                             (2, 2, (0, 2, 5)), (16, 1, (0, 1, 2))]:
        cells = b**width
        total = F(0)
        for tape in product(range(b), repeat=max(times)+width):
            d = pearson(words_at(tape, times, width), cells)
            assert d >= histogram_floor(len(times), cells)
            total += d
        mean = total / b**(max(times)+width)
        assert mean == F(cells-1, len(times))
        references.append({"base": b, "width": width, "time_positions": times, "mean_D": str(mean)})
    return {"baker_inverse_cases": cases, "exact_window_fanout_cases": window_cases,
            "enumerated_reference": references}


def bbp_prefix(digit_count):
    # 0 < r(j) < 4 follows from the positive rational numerator and the original poles.
    stop = digit_count + 10
    value = F(0)
    for j in range(stop, 0, -1):
        forcing = F(4, 8*j-7) - F(2, 8*j-4) - F(1, 8*j-3) - F(1, 8*j-2)
        assert 0 < forcing < 4
        value = (forcing+value)/16
    scale = 16**digit_count
    lower = int(value*scale)
    upper = int((value+F(4, 15*16**stop))*scale)
    assert lower == upper
    return tuple(int(c, 16) for c in format(lower, 'x').zfill(digit_count))


def selected():
    digits = bbp_prefix(517)
    rows = []
    for shell in (32, 64, 128, 256):
        for depth, stride in ((1, 1), (1, 4), (2, 1)):
            cells = 16**(2*depth)
            times = list(range(shell, 2*shell, stride))
            # A reversed past and unreversed future identify exactly this centered word.
            words = [digits[n-depth:n+depth] for n in times]
            d = pearson(words, cells)
            floor = histogram_floor(len(words), cells)
            assert d >= floor
            rows.append({"B": shell, "M": len(times), "stride": stride,
                         "past_and_future_depth": depth, "cells": cells,
                         "occupied": len(set(words)), "D": str(d),
                         "area_reference_mean_D": str(F(cells-1, len(times))),
                         "integer_histogram_floor_D": str(floor)})
    return {"certified_digits_of_pi_over_16": len(digits), "selected_shells": rows}


if __name__ == "__main__":
    print(json.dumps({**check(), **selected()}, indent=2))

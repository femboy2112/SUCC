"""Independently check the RM-05 residual with direct Python integer dots."""
import argparse
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json

import numpy as np

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--match-recorded", action="store_true",
                    help="Also require the NumPy proposal to reproduce the saved exact residual")
args = parser.parse_args()
if not __debug__:
    parser.error("run with Python assertions enabled")

source = Path(__file__).resolve().parents[3] / "research/2026-12-16/principia_renormalisationis_multiclock/certificate.py"
spec = spec_from_file_location("rm05_audit_source", source)
donor = module_from_spec(spec)
spec.loader.exec_module(donor)

scale = 2**54
delta = Fraction(1, 2 * 10**13)
denominator = 2**108
to_product_grid = denominator // donor.S
assert to_product_grid * donor.S == denominator
delta_grid = delta * denominator

bank, _, marks = donor.deficits()
stored = json.loads(source.with_suffix(".json").read_text())
assert [[p, k] for p, k, _, _ in marks] == stored["source_marks"]

for even in (True, False):
    parity = "even" if even else "odd"
    intervals = donor.mat_entries(bank, even)
    dimension = len(intervals)
    print(parity, dimension, flush=True)
    midpoint = np.array([
        [(entry.lo + entry.hi) / (2 * donor.S) for entry in row]
        for row in intervals
    ])
    proposal = np.linalg.cholesky(midpoint - float(delta) * np.eye(dimension))
    factor_rows = [[round(float(value) * scale) for value in row] for row in proposal]
    residual_rows = [0] * dimension
    rounded_delta_floor = delta_grid.numerator // (delta_grid.denominator * to_product_grid)
    rounded_delta_floor *= to_product_grid
    rounded_delta_ceil = rounded_delta_floor + to_product_grid

    for i, row in enumerate(intervals):
        for j in range(i + 1):
            entry = row[j]
            exact_dot = sum(
                factor_rows[i][k] * factor_rows[j][k] for k in range(j + 1)
            )
            lower = entry.lo * to_product_grid - exact_dot
            upper = entry.hi * to_product_grid - exact_dot
            if i == j:
                rounded_error = max(
                    abs(lower - rounded_delta_ceil), abs(upper - rounded_delta_floor)
                )
            else:
                rounded_error = max(abs(lower), abs(upper))
                residual_rows[j] += rounded_error
            residual_rows[i] += rounded_error

    maximum = Fraction(max(residual_rows), denominator)
    if args.match_recorded:
        assert maximum == Fraction(stored[parity]["max_residual_row_sum"])
    assert delta - maximum > Fraction(439, 10**16)
    zero_witness_lower = max(
        Fraction(intervals[i][i].lo, donor.S) - delta for i in range(dimension)
    )
    assert zero_witness_lower > delta
    print(parity, maximum, "margin verified", flush=True)
    print(parity, "zero factor fails on one diagonal", flush=True)

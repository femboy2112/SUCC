"""Certify RM-05 residuals with exact scalar dots against the pinned intervals."""
import argparse
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[3]
SOURCE = ROOT / "research/2026-12-16/principia_renormalisationis_multiclock/certificate.py"
DEFAULT_LENGTH = Fraction(139, 100)
MARGIN = Fraction(1, 2 * 10**13)
SCALE = 2**54


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def factor_residual(intervals, grid):
    """The floating Cholesky factor is an untrusted proposal."""
    dimension = len(intervals)
    midpoint = np.array([
        [(entry.lo + entry.hi) / (2 * grid) for entry in row] for row in intervals
    ])
    factor = np.linalg.cholesky(midpoint - float(MARGIN) * np.eye(dimension))
    factor_rows = [[round(float(value) * SCALE) for value in row] for row in factor]
    denominator = SCALE**2
    require(denominator % grid == 0, "factor-product grid cannot enclose the source intervals")
    to_factor_grid = denominator // grid
    margin_grid = MARGIN * grid
    margin_floor = (margin_grid.numerator // margin_grid.denominator) * to_factor_grid
    margin_ceil = -(-margin_grid.numerator // margin_grid.denominator) * to_factor_grid
    residual_rows = [0] * dimension
    for i, row in enumerate(intervals):
        for j in range(i + 1):
            interval = row[j]
            dot = sum(factor_rows[i][k] * factor_rows[j][k] for k in range(j + 1))
            lower = interval.lo * to_factor_grid - dot
            upper = interval.hi * to_factor_grid - dot
            if i == j:
                error = max(abs(lower - margin_ceil), abs(upper - margin_floor))
            else:
                error = max(abs(lower), abs(upper))
                residual_rows[j] += error
            residual_rows[i] += error
    zero_witness_lower = max(Fraction(row[i].lo, grid) - MARGIN for i, row in enumerate(intervals))
    require(zero_witness_lower > MARGIN, "zero-factor mutation survived")
    return Fraction(max(residual_rows), denominator)


def verify(length, match_recorded):
    spec = spec_from_file_location("rm05_audit_source", SOURCE)
    donor = module_from_spec(spec)
    spec.loader.exec_module(donor)
    require(0 < length and 2 * length < donor.PERIOD, "full length leaves the periodized domain")
    bank, tail, marks = donor.deficits(length)
    source_marks = [[p, k] for p, k, _, _ in marks]
    require(source_marks == [[2, 1], [2, 2], [3, 1]], "full length changes the active source")
    image = Fraction(donor.tail_bound(length).hi, donor.S)
    background = Fraction(tail.lo, donor.S)
    require(image < donor.ETA, "odd image tail exceeds its debit")
    require(background > donor.ALPHA, "insufficient high-frequency background")
    result = {
        "full_length": length, "period": donor.PERIOD, "source_marks": source_marks,
        "gamma_tail_minus_prime_budget_lower": background, "odd_image_tail_upper": image,
        "bank_count": len(bank), "reserved_schur_margin": MARGIN, "factor_scale": SCALE,
    }
    recorded = json.loads(SOURCE.with_suffix(".json").read_text()) if match_recorded else {}
    for even in (True, False):
        parity = "even" if even else "odd"
        intervals = donor.mat_entries(bank, even, length)
        maximum = factor_residual(intervals, donor.S)
        require(MARGIN - maximum > Fraction(438, 10**16), f"insufficient {parity} margin")
        if match_recorded:
            require(maximum == Fraction(recorded[parity]["max_residual_row_sum"]),
                    f"{parity} proposal differs from the historical one")
        result[parity] = {
            "dimension": len(intervals), "max_residual_row_sum": maximum,
            "matrix_margin_lower": MARGIN - maximum, "zero_factor_rejected": True,
        }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full-length", type=Fraction, default=DEFAULT_LENGTH)
    parser.add_argument("--match-recorded", action="store_true",
                        help="Require the donor-era factor proposal and exact residual")
    args = parser.parse_args()
    if args.match_recorded and args.full_length != DEFAULT_LENGTH:
        parser.error("the historical factor proposal is for full length 139/100")
    print(json.dumps(verify(args.full_length, args.match_recorded),
                     default=str, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

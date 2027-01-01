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
DEFAULT_GAP = Fraction(1, 10**14)
# Full length: analytic gap, reserved Schur margin, required certified
# matrix margin, and whether the untrusted proposal uses extended precision.
CERTIFICATES = {
    DEFAULT_LENGTH: (DEFAULT_GAP, Fraction(1, 2 * 10**13), Fraction(438, 10**16), False),
    Fraction(7, 5): (DEFAULT_GAP, Fraction(1, 2 * 10**13), Fraction(438, 10**16), False),
    Fraction(147, 100): (DEFAULT_GAP, Fraction(1, 10**15), Fraction(998, 10**18), True),
    Fraction(3, 2): (Fraction(1, 10**16), Fraction(5, 10**17), Fraction(486, 10**19), True),
}


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def proposal(intervals, grid, margin, extended):
    dimension = len(intervals)
    if extended:
        midpoint = np.array([
            [np.longdouble(str(entry.lo + entry.hi)) / np.longdouble(2 * grid) for entry in row]
            for row in intervals
        ], dtype=np.longdouble)
        midpoint.flat[::dimension + 1] -= np.longdouble(margin.numerator) / np.longdouble(margin.denominator)
        factor = np.zeros_like(midpoint)
        for index in range(dimension):
            pivot = midpoint[index, index]
            require(pivot > 0, f"extended factor proposal failed at pivot {index}")
            factor[index, index] = np.sqrt(pivot)
            column = midpoint[index + 1:, index] / factor[index, index]
            factor[index + 1:, index] = column
            midpoint[index + 1:, index + 1:] -= column[:, None] * column[None, :]
        scale = 2**68
        return scale, [[int(np.rint(value * np.longdouble(scale))) for value in row] for row in factor]
    midpoint = np.array([
        [(entry.lo + entry.hi) / (2 * grid) for entry in row] for row in intervals
    ])
    factor = np.linalg.cholesky(midpoint - float(margin) * np.eye(dimension))
    scale = 2**54
    return scale, [[round(float(value) * scale) for value in row] for row in factor]


def factor_residual(intervals, grid, margin, extended):
    """Check an untrusted proposal using integer arithmetic."""
    scale, factor_rows = proposal(intervals, grid, margin, extended)
    denominator = scale**2
    require(denominator % grid == 0, "factor-product grid cannot enclose the source intervals")
    to_factor_grid = denominator // grid
    margin_grid = margin * grid
    margin_floor = (margin_grid.numerator // margin_grid.denominator) * to_factor_grid
    margin_ceil = -(-margin_grid.numerator // margin_grid.denominator) * to_factor_grid
    residual_rows = [0] * len(intervals)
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
    zero_witness_lower = max(Fraction(row[i].lo, grid) - margin for i, row in enumerate(intervals))
    require(zero_witness_lower > margin, "zero-factor mutation survived")
    return scale, Fraction(max(residual_rows), denominator)


def verify(length, match_recorded):
    spec = spec_from_file_location("rm05_audit_source", SOURCE)
    donor = module_from_spec(spec)
    spec.loader.exec_module(donor)
    gap, margin, required_margin, extended = CERTIFICATES[length]
    donor.GAP = gap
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
        "bank_count": len(bank), "reserved_schur_margin": margin,
    }
    if gap != DEFAULT_GAP:
        result.update(alpha=donor.ALPHA, analytic_gap_paid_in_lower_form=gap,
                      odd_image_tail_debit=donor.ETA)
    recorded = json.loads(SOURCE.with_suffix(".json").read_text()) if match_recorded else {}
    for even in (True, False):
        parity = "even" if even else "odd"
        intervals = donor.mat_entries(bank, even, length)
        scale, maximum = factor_residual(intervals, donor.S, margin, extended)
        require(margin - maximum > required_margin, f"insufficient {parity} margin")
        if match_recorded:
            require(maximum == Fraction(recorded[parity]["max_residual_row_sum"]),
                    f"{parity} proposal differs from the historical one")
        result["factor_scale"] = scale
        result[parity] = {
            "dimension": len(intervals), "max_residual_row_sum": maximum,
            "matrix_margin_lower": margin - maximum, "zero_factor_rejected": True,
        }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full-length", type=Fraction, choices=CERTIFICATES,
                        default=DEFAULT_LENGTH)
    parser.add_argument("--match-recorded", action="store_true",
                        help="Require the donor-era factor proposal and exact residual")
    args = parser.parse_args()
    if not __debug__:
        parser.error("the pinned interval generator requires assertions enabled")
    if args.match_recorded and args.full_length != DEFAULT_LENGTH:
        parser.error("the historical factor proposal is for full length 139/100")
    print(json.dumps(verify(args.full_length, args.match_recorded),
                     default=str, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

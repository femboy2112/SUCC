"""Exact finite calibration for the independent Curvatura arithmetic bearing.

No pi-digit input, floating-point acceptance predicate, asymptotic assertion,
or import from production SUCC. Run with Python 3.10+.
"""
from fractions import Fraction as F
from itertools import product
from random import Random
from pathlib import Path
import hashlib
import json


def forcing(n):
    return F(4, 8*n-7) - F(2, 8*n-4) - F(1, 8*n-3) - F(1, 8*n-2)


def circular_distance(a, b):
    s = abs(a-b) % 1
    return min(s, 1-s)


def run():
    counts = {
        "dissociation_checks": 0,
        "smoothing_models": 0,
        "tail_intervals": 0,
        "shared_correction_intervals": 0,
    }
    for q in (2, 3, 16):
        for K in range(1, 9):
            for eps in product((-1, 0, 1), repeat=K):
                assert (sum(e*q**j for j, e in enumerate(eps)) == 0) == (not any(eps))
                counts["dissociation_checks"] += 1

    rng = Random(20261203)
    for _ in range(300):
        M = rng.randrange(1, 20)
        N = rng.randrange(1, 18)
        L = rng.randrange(1, 5)
        b = 2
        eps = F(1, M*b**L)
        xs = [F(rng.randrange(1000), 1000) for _ in range(N)]
        ys = [(M*x) % 1 for x in xs]
        muC = sum(circular_distance(x, y) <= eps for x in xs for y in xs)
        nuC = sum(circular_distance(x, y) <= F(1, b**L) for x in ys for y in ys)
        norm = sum(max(F(0), eps-circular_distance(x, y)) for x in xs for y in xs)/eps**2/N**2
        E = F(b**L*nuC, N**2)
        assert muC <= nuC
        assert norm <= M*E
        counts["smoothing_models"] += 1

    # Deliberately unpaid finite-to-one degree must fail.
    M, N = 15, 16
    eps = F(1, M*N)
    xs = [F(j, M*N) for j in range(N)]
    ys = [(M*x) % 1 for x in xs]
    norm = sum(max(F(0), eps-circular_distance(x, y)) for x in xs for y in xs)/eps**2/N**2
    E = F(sum(circular_distance(x, y) <= F(1, N) for x in ys for y in ys), N)
    assert norm == 15 and E == 3 and norm > E
    missing_degree = {"L2_squared": str(norm), "unpaid_E": str(E), "mutant_rejected": norm > E}

    for i in (1, 2, 3, 4, 16, 64, 257):
        for gap in (1, 4, 17, 64):
            for lag in (1, 2, 16, 256):
                def mixed(n):
                    return (forcing(n+1) - forcing(n+lag+1)
                            - forcing(n+gap+1) + forcing(n+gap+lag+1))

                A = mixed(i)
                assert A > 0
                H = 12
                lo = sum((mixed(i+a)/16**(a+1) for a in range(H)), F(0))
                hi = lo + mixed(i+H)/(15*16**H)
                assert A/16 < lo < hi < A/15
                counts["tail_intervals"] += 1

                # New follow-up calibration of the common rational correction.
                for correction_depth in (0, 1, 4, 8):
                    correction = (
                        sum((mixed(i+a)/16**(a+1) for a in range(correction_depth)), F(0))
                        + F(31, 480)*mixed(i+correction_depth)/16**correction_depth
                    )
                    radius = mixed(i+correction_depth)/(480*16**correction_depth)
                    assert -radius < lo-correction < hi-correction < radius
                    counts["shared_correction_intervals"] += 1

    ratios = []
    for B in (64, 256, 1024, 4096, 16384):
        i, j, lag = B, 2*B-4, 16
        A = (forcing(i+1)-forcing(i+lag+1)
             - forcing(j+1)+forcing(j+lag+1))
        ratio = A/(2*forcing(B+1))
        ratios.append({
            "B": B,
            "uncorrected_spread_over_old_padding": str(ratio),
            "improvement_factor_exact": str(1/ratio),
            "improvement_factor_display_only": float(1/ratio),
        })

    return {
        "status": "PASS",
        "source": "original signed four-pole BBP forcing",
        "pi_digit_input": False,
        "counts": counts,
        "missing_degree_mutant": missing_degree,
        "padding_ratios": ratios,
        "probe_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "finite implementation calibration; no normality/R0/source collision asymptotic claim",
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))

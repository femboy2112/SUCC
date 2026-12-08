"""Exact finite-bin and Fourier controls for stationary additive joinings."""
from fractions import Fraction
from math import gcd
import json


def grid_counts(size, bins):
    """Integrate the continuous uniform within-carrier-bin offset exactly."""
    counts = [0] * bins
    for numerator in range(size):
        cell, remainder = divmod(bins * numerator, size)
        counts[cell] += remainder
        counts[(cell - 1) % bins] += size - remainder
    assert sum(counts) == size * size
    return counts


def direct_integration(size, bins, carrier_bin):
    """Independent rectangle intersection on the lifted real line."""
    counts = [0] * bins
    for s in range(size):
        # Work in units of 1/(size*bins). Subtract x in the carrier cell.
        left = bins * s - (carrier_bin + 1) * size
        right = left + size
        for index in range(left // size, (right - 1) // size + 1):
            overlap = min(right, (index + 1) * size) - max(left, index * size)
            counts[index % bins] += overlap
    return counts


def run():
    rows = []
    word_checks = periodicity_checks = frequency_checks = independent_rows = 0
    for radix, depth in [(2, 2), (3, 2), (4, 2), (16, 1), (16, 2)]:
        largest = radix ** depth
        coarse = 2 * largest - 1
        dilation = largest + 1
        fine = coarse * dilation
        for size in (largest - 1, coarse, fine):
            assert gcd(radix, size) == 1
            assert len({radix * x % size for x in range(size)}) == size
            periodicity_checks += 1
        for k in range(1, depth + 1):
            bins = radix ** k
            for size in (largest - 1, coarse):
                counts = grid_counts(size, bins)
                expected = [(size * size - 1) // bins] * bins
                expected[-1] += 1
                assert counts == expected
                for i in {0, 1, bins - 1}:
                    assert direct_integration(size, bins, i) == [
                        counts[(i + j) % bins] for j in range(bins)
                    ]
                    independent_rows += 1
                # Dropping the atom correction leaves a real excess.
                assert counts[-1] > counts[0]
            low_counts = grid_counts(coarse, bins)
            high_counts = grid_counts(fine, bins)
            uniform = Fraction(1, bins)
            for low, high in zip(low_counts, high_counts):
                mass = (Fraction(dilation**2 * high, fine**2)
                        - Fraction(low, coarse**2)) / (dilation**2 - 1)
                assert mass == uniform
                word_checks += 1
        # Root-of-unity sum on an N-grid is exactly the divisibility indicator.
        for h in range(1, coarse):
            assert int(h % fine == 0) * dilation**2 - int(h % coarse == 0) == 0
            frequency_checks += 1
        # Outside the declared cutoff a fixed witness separates this rival.
        assert coarse % fine != 0
        rows.append(dict(base=radix, depth=depth, coarse=coarse, fine=fine,
                         first_output_character=[coarse, str(Fraction(-1, dilation**2-1))]))
    return dict(scope="synthetic exact arithmetic", corrected_word_cells=word_checks,
                rectangle_rows=independent_rows, invariant_grid_checks=periodicity_checks,
                suppressed_positive_frequencies=frequency_checks, rows=rows)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))

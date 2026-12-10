"""Exact cross-rank shell clock checks. Run with Python 3 and redirect stdout to JSON."""
from fractions import Fraction
from math import factorial, prod
import json


TERMS = 12
DECIMAL_GRID = 10**12
SHELLS = (32, 512, 4096)
LAG_FIXTURES = ((), (1,), (1, 3), (2, 3, 5))


def native_partition(n, lags):
    """Bound the native mixed tail by expanding P(t)/(16-t**8) at t=0."""
    coefficients = {0: 4, 3: -2, 4: -1, 5: -1}
    for lag in lags:
        updated = coefficients.copy()
        for degree, weight in coefficients.items():
            shifted = degree + 8*lag
            updated[shifted] = updated.get(shifted, 0) - weight
        coefficients = updated
    partial = Fraction(0)
    for j in range(TERMS):
        lane = sum(Fraction(weight, 8*n + 8*j + degree + 1)
                   for degree, weight in coefficients.items())
        assert lane > 0
        partial += lane / 16**(j+1)
    # The omitted integrand is exactly (t**8 / 16)**TERMS times the full one.
    return partial, partial / (1 - Fraction(1, 16**TERMS))


def grid_bracket(low, high):
    """Return outward rounding, as exact integer multiples of 10^-12."""
    return [int(low * DECIMAL_GRID // 1), int(-(-high * DECIMAL_GRID // 1))]


def inverse_moment(power):
    return (1 - Fraction(1, 2**(power-1))) / (power-1)


def locked_energy(rank):
    # V=t^-r, t uniform on [1,2]. E min(V,V')=2*integral (t-1)t^-r dt.
    mean = inverse_moment(rank)
    mean_min = 2 * (inverse_moment(rank-1) - mean)
    return 2 * (mean_min - mean**2)


def run():
    energies = {r: locked_energy(r) for r in (3, 4)}
    assert energies == {3: Fraction(7, 32), 4: Fraction(47, 288)}
    rows = []
    for lags in LAG_FIXTURES:
        rank = len(lags) + 2
        C = Fraction(factorial(rank-1)*prod(lags), 64)
        # Factor R(t)prod(1-t^k) into prod(k)(1-t)^(r-1) times a factor F.
        # 0<=1-F<=A*(1-t): G(1)=1, |G'|<=2, and normalized
        # (1+t+...+t^(k-1))/k has derivative at most (k-1)/2.
        A = 2 + sum(Fraction(8*lag-1, 2) for lag in lags)
        # Integrate this error against the beta kernel and use
        # 1-N^r/prod_(j=1..r)(N+j)<=sum j/N for N=8n.
        D = (Fraction(rank*(rank+1), 2) + rank*A) / 8
        by_shell = []
        for B in SHELLS:
            ideal_clock = B**rank / C
            clock = round(ideal_clock)   # Python's nearest-even rule resolves a tie.
            assert abs(ideal_clock-clock) <= Fraction(1, 2)
            if lags == (1,):
                assert C == Fraction(1, 32) and clock == 32*B**3
            readings = []
            accelerated = round(B**(rank+1) / C)
            max_step_error = Fraction()
            for n in (B, 5*B//4, 3*B//2, 2*B-1):
                lower, upper = native_partition(n, lags)
                next_lower, _ = native_partition(n+1, lags)
                unit_lower, unit_upper = native_partition(n, lags+(1,))
                assert lower - next_lower == unit_lower
                step_target = rank * Fraction(B, n)**(rank+1)
                step_error = max(abs(accelerated*z-step_target) for z in (unit_lower, unit_upper))
                unit_D = Fraction((rank+1)*(7 + 8*(sum(lags)+1)), 16)
                step_budget = step_target * (unit_D/n + C/(2*B**(rank+1)))
                assert step_error <= step_budget
                max_step_error = max(max_step_error, step_error)
                scale = Fraction(n**rank, 1) / C
                assert 1 - D/n <= lower*scale <= upper*scale <= 1
                target = Fraction(B, n)**rank
                lower_shift, upper_shift = clock*lower, clock*upper
                bound = target*(D/n + C/(2*B**rank))
                assert target-bound <= lower_shift <= upper_shift <= target+bound
                readings.append({
                    'n': n, 'normalized_mass': grid_bracket(lower*scale, upper*scale),
                    'native_shift': grid_bracket(lower_shift, upper_shift),
                    'target_shift': str(target)
                })
            by_shell.append({'B': B, 'integer_clock': clock, 'readings': readings,
                             'first_difference_clock': accelerated,
                             'max_step_error_upper_grid_units': grid_bracket(0, max_step_error)[1]})
        rows.append({'lags': lags, 'rank': rank, 'C': str(C),
                     'relative_error_at_most_D_over_n': str(D), 'shells': by_shell})
    return {'four_lane_terms': TERMS, 'interval_denominator': DECIMAL_GRID,
            'normalized_mass_definition': 'n**r * J_n / C',
            'native_shift_definition': 'integer_clock * J_n',
            'locked_energies': {r: str(v) for r, v in energies.items()}, 'fixtures': rows}


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))

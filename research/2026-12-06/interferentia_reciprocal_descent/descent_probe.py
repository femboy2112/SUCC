"""Exact rational checks for ternary descent, endpoint intervals and finite clocks."""
from fractions import Fraction as F
from itertools import product
import json


P = (4, 0, 0, -2, -1, -1, 0, 0)
Q = (0, 4, 2, 2, 0, 0, -F(1, 2), 0)
A = tuple(p + q for p, q in zip(P, Q))
Y = tuple(p - q for p, q in zip(P, Q))


def enclose(value, radius):
    return value - radius, value + radius


def add(left, right):
    return left[0] + right[0], left[1] + right[1]


def scale(interval, factor):
    return tuple(sorted(x * factor for x in interval))


def overlap(left, right):
    return max(left[0], right[0]) <= min(left[1], right[1])


def atan_interval(x, terms=20):
    # Alternating series. This probe uses 0 < x <= 1/3.
    assert 0 < x <= F(1, 3)
    value = sum((-1)**k * x**(2*k+1)/(2*k+1) for k in range(terms))
    return enclose(value, x**(2*terms+1)/(2*terms+1))


def log_interval(x, terms=24):
    # log(x) = 2 atanh((x-1)/(x+1)); the displayed geometric bound covers both signs.
    y = (x-1)/(x+1)
    assert abs(y) < 1
    value = 2 * sum(y**(2*k+1)/(2*k+1) for k in range(terms))
    tail = 2 * abs(y)**(2*terms+1)/((2*terms+1)*(1-y*y))
    return enclose(value, tail)


def closed_components(e, twist=True):
    q = 3**e
    eps = (-1)**e if twist else 1
    d = 2**((q-1)//2)
    angular = scale(atan_interval(F(1, 2*d-eps)), F(8, q))
    radial = scale(log_interval(F(2*d*d-1, 2*d*d-2*eps*d+1)), F(4, q))
    return angular, radial


def filtered_prefix(taps, q, end):
    return sum(F(taps[(m-1) % 8], m * 16**((m-1)//8))
               for m in range(q, end+1, q))


def direct_endpoint_interval(taps, q, octaves):
    center = filtered_prefix(taps, q, 8*octaves)
    mass = sum(map(abs, taps))
    bound = F(mass, (8*octaves+1) * 16**octaves) / (1-F(1, 16))
    return enclose(center, bound)


def local_weight(taps, offset):
    return F(taps[(offset-1) % 8], 16**((offset+7)//8))


def boundary(taps, n, q):
    cycle_sum = sum(local_weight(taps, ell)
                    for ell in range(1, 8*q+1) if (8*n+ell) % q == 0)
    return cycle_sum/(1-F(1, 16**q))


def finite_tail_interval(taps, n, q, octaves=24):
    # The indices below come from the absolute m clock rather than rotating the lanes.
    first = 8*n + 1
    stop = 8*(n+octaves)
    direct = sum(F(taps[(m-1) % 8], m * 16**((m-1)//8 - n + 1))
                 for m in range(first, stop+1) if m % q == 0)
    tail = F(sum(map(abs, taps)), (stop+1)*16**(octaves+1)) / (1-F(1, 16))
    return enclose(direct, tail)


def matrix_rank(rows):
    """Exact rational rank by column elimination."""
    rows = [row.copy() for row in rows]
    depth = 0
    for col in range(len(rows[0])):
        pivot = next((r for r in range(depth, len(rows)) if rows[r][col]), None)
        if pivot is None:
            continue
        rows[depth], rows[pivot] = rows[pivot], rows[depth]
        for row in rows[depth+1:]:
            if row[col]:
                factor = row[col] / rows[depth][col]
                for j in range(col, len(row)):
                    row[j] -= factor * rows[depth][j]
        depth += 1
    return depth


def main():
    counts = dict(endpoint_brackets=0, finite_signs=0, nonzero_signs=0,
                  drift_checks=0, phase_cycles=0, disjoint_error_budgets=0,
                  rejected_mutations=0, cyclic_ranks=0, child_averages=0,
                  second_moment_bounds=0)

    # e=3,4 are holdouts beyond the 3/9 hand examples, e=5 tests a small residual
    # after the two larger first-order terms cancel.
    for e in range(1, 6):
        q = 3**e
        a, y = closed_components(e)
        p = scale(add(a, y), F(1, 2))
        comp = scale(add(a, scale(y, -1)), F(1, 2))
        for taps, prediction in [(A, a), (Y, y), (P, p), (Q, comp)]:
            direct = direct_endpoint_interval(taps, q, (14*q+7)//8 + 8)
            assert overlap(prediction, direct)
            assert prediction[0]*prediction[1] > 0 and direct[0]*direct[1] > 0
            assert abs(prediction[0]) > 10*(prediction[1]-prediction[0])
            counts['endpoint_brackets'] += 1

    actual_y = direct_endpoint_interval(Y, 3, 24)
    assert not overlap(actual_y, (0, 0))
    counts['rejected_mutations'] += 1
    _, wrong_y = closed_components(1, twist=False)
    assert not overlap(actual_y, wrong_y)
    counts['rejected_mutations'] += 1

    for e in range(6):
        q = 3**e
        eps = (-1)**e
        onset = q if eps == 1 else 2*q
        cutoffs = sorted(set([0, q-1, q, onset-1, onset, onset+1, 8*q-1,
                              8*q, 8*q+q, 13*q, 22*q+1, 83*q-1]))
        for end in cutoffs:
            total = filtered_prefix(P, q, end)
            exact_grade = total - filtered_prefix(P, 3*q, end)
            for actual in (total, exact_grade):
                assert (actual > 0) - (actual < 0) == (eps if end >= onset else 0)
                counts['finite_signs'] += 1
                counts['nonzero_signs'] += bool(actual)

    b3 = [boundary(P, n, 3) for n in range(3)]
    assert b3 == [F(-5, 91), F(11, 91), F(-6, 91)]
    for taps, q in product((P, Q), (1, 3, 5, 7, 9, 15, 27, 31)):
        cycles = [boundary(taps, n, q) for n in range(q)]
        assert sum(cycles) == F(sum(taps), 15)
        counts['phase_cycles'] += 1
        mass1 = sum(abs(w)*(F(j, 15) + F(8, 225)) for j, w in enumerate(taps, 1))
        if taps == P:
            assert mass1 == F(409, 225)
        for n in (1, 4, 7, 15, 64, 123, 301):
            lower, upper = finite_tail_interval(taps, n, q)
            expected = cycles[n % q]/(8*n)
            radius = mass1/(8*n)**2
            assert expected-radius <= lower <= upper <= expected+radius
            counts['drift_checks'] += 1

    for n in (1, 2, 7, 15, 64, 123):
        # The first four valuation strata plus the 81-divisible remainder partition N.
        residuals = []
        for q in (1, 3, 9, 27, 81):
            err = finite_tail_interval(P, n, q)
            residuals.append(add(err, (-boundary(P, n, q)/(8*n),)*2))
        grades = [add(r, scale(s, -1)) for r, s in zip(residuals, residuals[1:])]
        grades.append(residuals[-1])
        assert sum(max(abs(lo), abs(hi)) for lo, hi in grades) <= F(409, 225*(8*n)**2)
        counts['disjoint_error_budgets'] += 1

    # Independent rank calculation avoids numerical Fourier nonzero thresholds.
    for q in (1, 3, 5, 9, 15, 17):
        row = [boundary(P, n, q) for n in range(q)]
        shifts = [row[i:] + row[:i] for i in range(q)]
        assert matrix_rank(shifts) == q-1
        counts['cyclic_ranks'] += 1

    for q in (1, 3, 9, 27):
        fine = [boundary(P, n, 3*q) for n in range(3*q)]
        for n in range(q):
            assert sum(fine[n::q]) == boundary(P, n, q)
            counts['child_averages'] += 1

    diagonal = F(sum(w*w for w in P), 16**2-1)
    assert diagonal == F(22, 255)
    for q in (3, 9, 17, 27, 65, 81):
        moment = sum(boundary(P, n, q)**2 for n in range(q))
        # D <= 32 r/(1-r) iff D^2 <= (32+D)^2 r^2, r=rho^q.
        error = abs(moment - diagonal)
        assert error**2 * 2**q <= (32+error)**2
        counts['second_moment_bounds'] += 1

    n = 123
    err = finite_tail_interval(P, n, 3)
    wrong = enclose(b3[1]/(8*n), F(409, 225*(8*n)**2))
    assert not overlap(err, wrong)
    counts['rejected_mutations'] += 1
    return counts


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))

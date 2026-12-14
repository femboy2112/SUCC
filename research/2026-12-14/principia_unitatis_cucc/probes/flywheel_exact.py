"""Exact finite controls for FW-01 through FW-06. Standard library only."""
from fractions import Fraction as F
from itertools import combinations, product
import json


def compression():
    # H = [[5,1],[1,2]], visible e1, g=e2, lambda=2.
    # c^2=1/2, k=9/2. Compare direct derivatives and memory recursion.
    count = 0
    mutants = 0
    for p, r in product(range(-2, 3), repeat=2):
        q = [F(0), F(p)]
        y = [F(0), F(r)]
        direct = [F(0), F(p)]
        for n in range(31):
            q.append(-5*q[n]-y[n])
            y.append(-q[n]-2*y[n])
            convolution = sum(F((-2)**(j//2), 2)*direct[n-j]
                              for j in range(0, n, 2))
            force = -r*(-2)**(n//2) if n % 2 else 0
            no_force = -F(9, 2)*direct[n]-convolution
            direct.append(no_force+force)
            assert direct[-1] == q[-1]
            if no_force != q[-1]:
                mutants += 1
            count += 1
        for v in range(-3, 4):
            assert 5*p*p+2*p*r+2*r*r+v*v == F(9, 2)*p*p+F(1, 2)*(2*r+p)**2+v*v
    assert mutants == 300
    return {"derivative_comparisons": count, "dropped_force_mismatches": mutants,
            "square_completions": 175, "kernel_atom_weight": "1/2"}


def radius(pulses):
    # Piecewise affine y(V)=a+bV. Jump y'(W-)=y'(W+)+m y(W)/W.
    a, b = F(1), F(0)
    for w, mass in reversed(pulses):
        jump = mass*(a+b*w)/w
        b += jump
        a -= jump*w
    return a


def ordered(pulses):
    total = F(1)
    for n in range(1, len(pulses)+1):
        for group in combinations(pulses, n):
            last, term = F(0), F(1)
            for w, mass in group:
                term *= -(1-F(last, w))*mass
                last = w
            total += term
    return total


def norm2(pulses):
    return sum(a*b*F(min(w, v), max(w, v))/2
               for w, a in pulses for v, b in pulses)


def intervals(pulses):
    # Independent integral of (CM)^2 over x=log V in the shell-free intervals.
    value, prev = F(0), F(0)
    for j, (w, _) in enumerate(pulses):
        slope = sum(a/v for v, a in pulses[j:])
        value += (w*w-prev*prev)*slope*slope/2
        prev = w
    return value


def shells():
    count = 0
    for masses in product(range(3), repeat=5):
        data = list(zip([1, 2, 7, 11, 19], [F(m, 50) for m in masses]))
        assert radius(data) == ordered(data)
        assert intervals(data) == norm2(data)
        count += 1
    m = F(1, 5)
    shell1 = radius([(13, m)])
    shell2 = radius([(13, m/2), (39, m/2)])
    assert shell2-shell1 == m*m/4*F(2, 3)
    early = [(1, F(1, 23)), (2, F(2, 31))]
    late = [(3, F(1, 17)), (7, F(1, 41))]
    target = radius(early)*radius(late)
    errors = []
    for scale in [1, 10, 100, 1000]:
        actual = radius(early+[(w*scale, a) for w, a in late])
        errors.append(target-actual)
    assert errors[0] > 0 and all(x == 10*y for x, y in zip(errors, errors[1:]))
    return {"ordered_vs_affine": count, "two_time_vs_direct": count,
            "same_mass_radii": [str(shell1), str(shell2)],
            "separated_product_errors": list(map(str, errors))}


def logcost(y):
    # Rational enclosure of -log(y) for 0<y<=1.
    u = 1-y
    assert 0 <= u < 1
    lower = sum(u**i/i for i in range(1, 25))
    return lower, lower+u**25/(25*(1-u))


def bias():
    m0 = F(1, 5)
    b = m0/(1-m0)
    count = 0
    strict = 0
    for k, l, w in product(range(6), range(6), [2, 3, 4, 9]):
        a, c = F(k, 25), F(l, 25)
        first = [(1, a), (w, m0-a)]
        other = [(1, c), (w, m0-c)]
        mean = [(1, (a+c)/2), (w, m0-(a+c)/2)]
        noise = norm2([(1, (a-c)/2), (w, (c-a)/2)])
        r1, r2, rm = map(radius, [first, other, mean])
        if k == l:
            assert r1 == r2 == rm and noise == 0
        else:
            lo1, hi1 = logcost(r1)
            lo2, hi2 = logcost(r2)
            lom, him = logcost(rm)
            assert 0 < noise/(1+2*b)**2 <= (lo1+lo2)/2-him
            assert (hi1+hi2)/2-lom <= noise/(1-2*b)**3
            strict += 1
        count += 1
    return {"equal_charge_ensembles": count, "strict_bias_enclosures": strict,
            "zero_noise_controls": count-strict}


def retarded():
    # Retarded spherical ray with two real shells, second at affine V=3.
    count = 0
    equalities = 0
    for a, b in product(range(6), repeat=2):
        if not a+b:
            continue
        m1, m2 = F(a, 20), F(b, 20)
        y3 = 1-2*m1  # initial slope zero, first shell at 1
        outgoing_slope = -m1-m2*y3/3
        assert y3 > 0 and outgoing_slope < 0
        first_zero = 3-y3/outgoing_slope
        bound = 3*(1+1/(m1+m2))
        assert first_zero <= bound
        equalities += int(first_zero == bound)
        count += 1
    assert equalities == 5
    return {"focusing_bounds": count, "sharp_at_last_shell": equalities}


def covariance():
    # U = [[1,2],[2,-1],[1,1]]/10. Exact Gaussian fourth moments via product rule.
    matrix = [(1, 2), (2, -1), (1, 1)]
    locations = [1, 2, 4]
    weights = {-1: F(1, 6), 0: F(2, 3), 1: F(1, 6)}
    mean = [F(a*a+b*b, 100) for a, b in matrix]
    observed = F(0)
    for j, k in product(weights, repeat=2):
        # The two standardized quadrature coordinates are sqrt(3)*(j,k).
        centered = [F(3*(a*j+b*k)**2, 100)-avg for (a, b), avg in zip(matrix, mean)]
        observed += weights[j]*weights[k]*intervals(list(zip(locations, centered)))
    theory = sum(F((a*c+b*d)**2, 10000)*F(min(v, w), max(v, w))
                 for (a, b), v in zip(matrix, locations)
                 for (c, d), w in zip(matrix, locations))
    # U^T U has eigenvalues 7/100 and 5/100.
    bound = F(7, 100)*sum(mean)
    assert 0 < observed == theory <= bound
    return {"gaussian_fourth_moment": str(observed), "trace_prediction": str(theory),
            "operator_times_HS_upper": str(bound)}


if __name__ == "__main__":
    print(json.dumps({"compression": compression(), "shells": shells(), "bias": bias(),
                      "covariance": covariance(), "retarded": retarded()}, indent=2, sort_keys=True))

"""Exact finite two-clock Pascal readout for the original BBP source."""
from fractions import Fraction as F
from math import comb, factorial, prod
import json

LANES = ((0, 4), (3, -2), (4, -1), (5, -1))
TERMS = 10


def truncated_row(depth, anchor=0):
    """Integrals of t^(8k)(1-t^8)^(depth-k) R_L(t), for each k."""
    row = [F(0) for _ in range(depth + 1)]
    top = 8**depth * factorial(depth)
    for j in range(TERMS):
        for power, coefficient in LANES:
            c = 8*(anchor+j) + power + 1
            beta = F(top, prod(8*i+c for i in range(depth+1)))
            weight = F(coefficient, 16**(j+1))
            for k in range(depth+1):
                row[k] += weight * beta
                if k < depth:
                    beta *= F(8*k+c, 8*(depth-k))
    return row


def source_phases(end):
    phases = [F(0)]
    for n in range(1, end+1):
        force = sum(F(c, 8*n+p-7) for p, c in LANES)
        phases.append((16*phases[-1]+force) % 1)
    return phases


def green(x):
    t = x % 1
    return t*t-t+F(1, 6)


def outward(lo, hi):
    unit = 10**12
    return [int(lo*unit // 1), int(-(-hi*unit // 1))]


def experiment(anchor):
    retained_mass = truncated_row(0, anchor)[0]
    eps = F(1, 16**TERMS)
    tail_error = eps*truncated_row(0)[0]/(1-eps)
    records = []
    for n in (2, 7, 16, 32):
        row = truncated_row(n, anchor)
        joint = truncated_row(2*n, anchor)
        choose = [comb(n, k) for k in range(n+1)]
        weight = [[F(choose[k]*choose[l])*joint[k+l]/retained_mass
                   for l in range(n+1)] for k in range(n+1)]
        assert all(v > 0 for block in weight for v in block)
        assert all(sum(weight[k]) == choose[k]*row[k]/retained_mass for k in range(n+1))
        assert sum(map(sum, weight)) == 1
        native = source_phases(n+anchor)[anchor:]
        lock = [-truncated_row(k)[-1] for k in range(anchor,anchor+n+1)]
        def score(angles):
            return sum(weight[k][l] * green(angles[k]-angles[l])
                       for k in range(n+1) for l in range(n+1))
        raw = score(native)
        altered = score(lock)
        assert score([F(0)]*(n+1)) == F(1, 6)
        assert 0 <= raw <= F(1, 6) and 0 <= altered <= F(1, 6)
        variance = sum(weight[k][l]*(k-l)**2 for k in range(n+1) for l in range(n+1))
        assert variance == 2*n*truncated_row(2, anchor)[1]/retained_mass
        assert variance <= F(n, 2)
        # Factor 2 is the Lipschitz transport for B2 at two approximated endpoints.
        records.append({
            "depth":n,
            "selected_raw_interval":outward((1-eps)*raw, raw/(1-eps)),
            "locked_raw_interval":outward((1-eps)*altered-2*tail_error,
                                          altered/(1-eps)+2*tail_error),
            "diagonal_pair_mass_truncated":outward(sum(weight[k][k] for k in range(n+1)),
                                                      sum(weight[k][k] for k in range(n+1))),
            "expected_squared_lag_over_depth_truncated":outward(variance/n, variance/n)})
    return {"anchor": anchor, "rows": records}


if __name__ == "__main__":
    result = {"interval_denominator": 10**12, "geometric_terms": TERMS,
              "locked_completed_exact": "1/6",
              "experiments": [experiment(a) for a in (0, 1)]}
    print(json.dumps(result, indent=2))

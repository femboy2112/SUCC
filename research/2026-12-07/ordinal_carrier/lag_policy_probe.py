"""Exact checks of marked likelihoods under an endogenous finite choice of lags."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
import json


def project(law, indices):
    marginal = defaultdict(Fraction)
    for row, mass in law.items():
        marginal[tuple(row[i] for i in indices)] += mass
    return marginal


def data(true, base):
    channels = ((0, 1, 2, 3), (0, 1), (0, 1, 2), (0, 1, 3))
    t = [project(true, ids) for ids in channels]
    b = [project(base, ids) for ids in channels]
    changed = 0
    for row in true:
        keys = [tuple(row[i] for i in ids) for ids in channels]
        actual = [m[key] for m, key in zip(t, keys)]
        blind = [m[key] for m, key in zip(b, keys)]
        def likelihood(masses):
            joint, labels, left, right = masses
            return joint * labels / (left * right)
        density_ratios = [x/y for x, y in zip(actual, blind)]
        factor = likelihood(density_ratios)
        assert likelihood(actual) == likelihood(blind) * factor
        changed += (factor != 1)
    return changed


def run():
    ticks, plans = 32, 4
    def chosen(n):
        return (n // 3 + n % 2) % plans
    def record(n, j):
        return (j, (n-j-1) % 3, n % 7, (n // 2 + n % 5) % 7)
    correct = {}
    for kind in ("independent", "adaptive", "full_clock"):
        rows = defaultdict(Fraction)
        choices = defaultdict(Fraction)
        for n in range(ticks):
            menu = range(plans) if kind == "independent" else (
                (n,) if kind == "full_clock" else (chosen(n),))
            for j in menu:
                mass = Fraction(1, ticks * len(menu))
                rows[record(n, j)] += mass
                choices[j] += mass
        baseline = defaultdict(Fraction)
        for n, j in product(range(ticks), choices):
            baseline[record(n, j)] += choices[j] / ticks
        assert sum(rows.values()) == sum(baseline.values()) == 1
        changed = data(rows, baseline)
        if kind == "full_clock":
            # Every label fixes the underlying time, hence both inputs.
            assert len(project(rows, (0, 1))) == len(rows) == ticks
        assert (changed == 0) == (kind == "independent")
        correct[kind] = dict(authentic_rows=len(rows), changed_likelihoods=changed)
    return correct


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))

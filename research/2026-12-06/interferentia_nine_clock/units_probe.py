"""Finite mantissa cells for the genuine normalized BBP leading units."""
import argparse
from fractions import Fraction as F
from functools import lru_cache
import json
import sys

from boundary_probe import P, modrat, physical_states, primary

SCALE = 10**25


def coefficient(a, modulus):
    return P[(a-1) % 8] * pow(16, -((a-1)//8), modulus) % modulus


def cells(p, depth, clock_exponent=None):
    k = depth-1 if clock_exponent is None else clock_exponent
    assert k >= depth-1
    modulus = p**depth
    layers = []
    for h in range(depth):
        scale = p**(k-h)
        prime_power = p**h
        local_mod = modulus//prime_power
        prefix = [0]
        for u in range(1, p**(h+1)):
            term = 0 if u % p == 0 else coefficient(scale*u, local_mod) * pow(u, -1, local_mod)
            prefix.append((prefix[-1] + term) % local_mod)
        layers.append((p**(depth-1-h), prime_power, prefix))
    return {m: sum(w*prefix[m//stride] for stride, w, prefix in layers) % modulus
            for m in range(p**(depth-1), modulus)}


def resolve(value, p):
    if value == 0:
        return None
    while value % p == 0:
        value //= p
    return value % p


@lru_cache(maxsize=None)
def log_cell_bounds(m):
    # Bound log((m+1)/m) via positive atanh series, using integer floor/ceil.
    a = 2*m+1
    terms = 23
    lower = sum((2*SCALE)//((2*k+1)*a**(2*k+1)) for k in range(terms))
    denom = (2*terms+1)*a**(2*terms-1)*(a*a-1)
    upper = lower + terms + (2*SCALE+denom-1)//denom
    return lower, upper


def mass_bracket(p, entries):
    log_p_lo = sum(log_cell_bounds(m)[0] for m in range(1, p))
    log_p_hi = sum(log_cell_bounds(m)[1] for m in range(1, p))
    hits = [m for m, v in entries.items() if resolve(v, p) == 4]
    dark = [m for m, v in entries.items() if v == 0]
    lower = F(sum(log_cell_bounds(m)[0] for m in hits), log_p_hi)
    upper = F(sum(log_cell_bounds(m)[1] for m in hits+dark), log_p_lo)
    return (lower, upper), len(hits), len(dark)


def outward(bounds, places=9):
    scale = 10**places
    lo, hi = bounds
    left = lo.numerator*scale//lo.denominator
    right = -(-hi.numerator*scale//hi.denominator)
    def render(v):
        return f"{v//scale}.{v%scale:0{places}d}"
    return [render(left), render(right)]


def literal_higher_depth_hit(p, clock):
    # A raw chronological field recurrence, without grouping by mantissa cells.
    k = 0
    while p**(k+1) <= 8*clock:
        k += 1
    scale = p**k
    modulus = p*p
    s = 0
    for n in range(1, clock+1):
        s = 16*s
        for j, tap in enumerate(P, 1):
            address = 8*(n-1)+j
            if tap == 0 or address % (scale//p):
                continue
            g = scale//p
            u = address//g
            if u % p:
                s += p * tap * pow(u, -1, modulus)
            else:
                s += tap * pow(u//p, -1, modulus)
        s %= modulus
    return s * pow(16, 1-clock, modulus) % modulus


def main():
    states = physical_states(P, 1, 1200)
    result = {}
    joint = {1: [F(1), F(1)], 2: [F(1), F(1)]}
    for p in (37, 73):
        base = (-pow(2, -18, p**4) if p == 37 else pow(2, -36, p**4)) % p**4
        for u in range(1, 128):
            assert coefficient(p*u, p**4) == pow(base, u, p**4)*coefficient(u, p**4) % p**4
        depths = {}
        first = cells(p, 1)
        second = cells(p, 2)
        assert cells(p, 2, 2) == second and cells(p, 2, 3) == second
        for depth, level in [(1, first), (2, second)]:
            bounds, hits, dark = mass_bracket(p, level)
            joint[depth][0] *= bounds[0]
            joint[depth][1] *= bounds[1]
            depths[depth] = {'cells': len(level), 'hit_cells': hits, 'unresolved_cells': dark,
                             'probability_bracket': outward(bounds)}
        discovered = [m for m, value in second.items() if resolve(value, p) == 4]
        dark = [m for m, value in second.items() if value == 0]
        if p == 37:
            assert discovered == list(range(37, 148)) and dark == [925, 950, 951, 952]
        else:
            assert discovered == list(range(73, 292)) + [2204, 2245] and not dark
            for m in (2204, 2245):
                n = (p*m+7)//8
                assert literal_higher_depth_hit(p, n) == 4*p == second[m]
        minimum_escape = p
        for parent, x in first.items():
            children = [second[m] for m in range(p*parent, p*(parent+1))]
            assert all(v % p == x for v in children)
            if x:
                assert all(resolve(v, p) == x for v in children)
            else:
                escapes = sum(v != 0 for v in children)
                assert escapes >= (p-1)//4
                minimum_escape = min(minimum_escape, escapes)
        native = 0
        for n in [10, 17, 28, 40, 69, 119, 134, 172, 244, 279, 667, 999, 1132, 1200]:
            if 8*n < p:
                continue
            k = 0
            while p**(k+1) <= 8*n:
                k += 1
            m = (8*n*p)//p**k
            s = modrat(p**k * states[n], p*p) * pow(16, 1-n, p*p) % (p*p)
            assert s == second[m]
            if s:
                _, unit = primary(states[n], p)
                assert resolve(s, p) == unit*pow(16, 1-n, p) % p
            native += 1
        assert depths[2]['unresolved_cells'] < depths[1]['unresolved_cells']*p
        result[p] = {'depths': depths, 'minimum_first_refinement_escapes': minimum_escape,
                     'literal_depth_two_checks': native}
    result['joint_brackets'] = {level:outward(bounds) for level, bounds in joint.items()}
    print(json.dumps(result, indent=2))


def certified_masses(report):
    result = {}
    joint = [F(1), F(1)]
    for p in (37, 73):
        leaves = report[str(p)]['cells']
        indices = [i for depth, i in leaves]
        assert len(indices) == (1198 if p == 37 else 5)
        logp = [sum(log_cell_bounds(j)[side] for j in range(1, p)) for side in (0, 1)]
        mass = [F(sum(log_cell_bounds(i)[side] for i in indices), logp[1-side])
                for side in (0, 1)]
        result[str(p)] = outward(mass, 18)
        for side in (0, 1):
            joint[side] *= mass[side]
    result['joint'] = outward(joint, 18)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certify-masses', action='store_true',
                        help='enclose masses from resolution_probe.py --cells JSON on stdin')
    args = parser.parse_args()
    if args.certify_masses:
        print(json.dumps(certified_masses(json.load(sys.stdin)), indent=2))
    else:
        main()

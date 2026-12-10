"""Compute exact finite normalized successor rectangles using the Bernoulli kernel."""

import json
from fractions import Fraction as F
from math import factorial, prod

from phase_jet_probe import kick, native_bracket


GRID = 2**80
TERMS = 28


def b2_num(x, grid):
    v = x % grid
    return 6*v*v - 6*grid*v + grid*grid


def average_numerator(x, stride, K, grid=GRID):
    """Sum 6*grid^2*B2((x+k*stride)/grid) over all K <= k < 2K."""
    d = stride % grid
    if 2*d > grid:
        x, d = -x, grid-d
    x = (x+K*d) % grid
    if d == 0:
        return K*b2_num(x, grid)
    total = 0
    left = K
    while left:
        length = min(left, 1+(grid-1-x)//d)
        s1 = length*x + d*length*(length-1)//2
        s2 = (length*x*x + x*d*length*(length-1)
              + d*d*(length-1)*length*(2*length-1)//6)
        total += 6*s2 - 6*grid*s1 + grid*grid*length
        x = (x+length*d) % grid
        left -= length
    return total


def calibration():
    count = 0
    for grid in (2, 5, 13):
        for x in range(grid):
            for d in range(-grid, grid + 1):
                for K in (1, 3, 14):
                    exact = sum(b2_num(x+k*d, grid) for k in range(K, 2*K))
                    assert average_numerator(x, d, K, grid) == exact
                    count += 1
    return count


def floor_coord(value):
    return int(value*GRID//1)


def energy_rows(old, shifts, K):
    B = len(old)
    den = 6*B*B*GRID*GRID*K
    old_num = sum(K*b2_num(a-b, GRID) for a in old for b in old)
    new_num = 0
    cross_num = 0
    for a,s in zip(old, shifts):
        for b,t in zip(old, shifts):
            new_num += average_numerator(a-b, s-t, K)
            cross_num += average_numerator(a-b, -t, K)
    signed_num = old_num + new_num - 2*cross_num
    assert min(old_num, new_num, signed_num) >= 0
    return old_num, new_num, signed_num, den


def shell(B, lags):
    r = len(lags)+2
    C = F(factorial(r-1)*prod(lags), 64)
    K = round(B**(r+2)/C)
    shifts = []
    error_z = F(0)
    selected = []
    locked = []
    error_lock = F(0)
    p = F(0)
    for n in range(1, 2*B):
        p = (16*p+kick(n))%1
        if n < B:
            continue
        z_lo, z_hi = native_bracket(n, lags, 0, TERMS)
        tail_lo, tail_hi = native_bracket(n, (), 0, TERMS)
        si = floor_coord(z_lo)
        shifts.append(si)
        error_z = max(error_z, z_hi-F(si, GRID))
        selected.append(floor_coord(p))
        ci = floor_coord(-tail_hi)
        locked.append(ci)
        error_lock = max(error_lock, -tail_lo-F(ci, GRID))

    row = {"B": B, "lags": lags, "K": K, "diagonal": str(F(1, 6*B))}
    for label, array, err_old in (("selected",selected,F(1, GRID)),
                                  ("actual_locked_seed", locked,error_lock)):
        old, new, signed, den = energy_rows(array, shifts, K)
        # B2 is circle-Lipschitz one. Row atom transport never exceeds this.
        err_new = err_old + (2*K-1)*error_z
        err_all = 4*(err_old+err_new)
        old_e, new_e, signed_e = (F(x, den) for x in (old, new, signed))
        assert err_all < F(1, 10**14)
        row["grid_common_denominator"] = str(den)
        row[label] = {
            "old_energy_num": str(old), "new_row_mean_num": str(new), "signed_row_mean_num": str(signed),
            "common_certified_radius_1e_minus_20": -(-err_all*10**20//1),
            "display_old": format(float(old_e), ".10g"),
            "display_mean_shifted": format(float(new_e), ".10g"),
            "display_mean_signed": format(float(signed_e), ".10g"),
            "display_signed_minus_old_minus_diagonal": format(float(signed_e-old_e-F(1,6*B)), ".7g")}
    return row


if __name__ == "__main__":
    print(json.dumps({"grid": GRID, "terms": TERMS, "direct_progression_checks": calibration(),
                      "square_observations": [shell(B, a) for B in (4, 8, 16) for a in ((), (1,))]},
                     indent=2))

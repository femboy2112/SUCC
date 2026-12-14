"""Exact QI-05 and QI-06 controls. Geometric synthetic labels, no escape assumption."""
from fractions import Fraction as F
from itertools import combinations
import json

if not __debug__:
    raise RuntimeError("Assertions required. Run without -O.")


def shift_cost(a, b, ratio, y):
    """Squared L² translation error for 1_[0,a) - ratio 1_[0,b)."""
    cuts = sorted({F(0), a, b, -y, a-y, b-y})

    def profile(t):
        return int(0 <= t < a)-ratio*int(0 <= t < b)

    return sum((v-u)*(profile(u+y)-profile(u))**2 for u,v in zip(cuts, cuts[1:]))


def clock():
    # Project the geometric step profile to clock labels j = 0,...,L-1.
    # Increasing children put each of these at the left endpoint of its cell.
    # Orthogonality makes the vector cost a sum, regardless of cell order.
    rows = []
    for L in [2, 6, 24]:
        for rho in [F(1,2), F(7,8), F(31,32), F(127,128)]:
            ratio = 1-rho**L
            widths = [(1-rho)*rho**j for j in range(L)]
            assert sum(widths)/ratio == 1
            upper = min(widths[-1], widths[-1]/ratio-widths[-1])
            for divisor in [1, 2, 4, 8, 16]:
                y = upper/divisor
                observed = sum(shift_cost(a, a/ratio, ratio, y) for a in widths)
                assert observed == L*y*(rho**(2*L)+1+ratio**2)
                assert observed >= L*y*rho**(2*L)
                # A single repeated edge gives a constant profile minus itself.
                assert shift_cost(F(1), F(1), F(1), y) == 0
            rows.append({"L": L, "rho": str(rho), "shift_slope": str(observed/y)})
    return rows


def rays():
    # Two equally likely vacuum rays on [0,1/4], Theta(0) = -a, -b.
    L = F(1,4)
    B = F(8,7)

    def end(a):
        return -a/(1-L*a/2)

    ratios = []
    for a,b in combinations([F(j,16) for j in range(17)], 2):
        assert max(abs(end(a)),abs(end(b))) <= B
        J = L*(a-b)**2/4
        gap = end((a+b)/2) - (end(a)+end(b))/2
        # Stronger rational bounds imply QI-05 by exp(x) >= 1+x.
        assert J/(2*(1+B*L)**2) <= gap <= (1+3*B*L)*J/2
        ratios.append(gap/J)
    return {"pairs": len(ratios), "gap_over_J": [str(min(ratios)), str(max(ratios))]}


if __name__ == "__main__":
    print(json.dumps({"QI05": rays(), "QI06": clock(), "shifts_per_clock": 5},
                     indent=2, sort_keys=True))

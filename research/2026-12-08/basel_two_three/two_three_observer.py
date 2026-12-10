"""Exact rational tripling defects on zero-seeded BBP shells and calibrated controls."""
from fractions import Fraction as F
from math import lcm
import json


def source_kick(n):
    return sum(F(weight, 8*n - 8 + j)
               for j, weight in ((1, 4), (4, -2), (5, -1), (6, -1)))


def centered_bernoulli(t, q):
    t %= q
    return F(1,6) - F(t*(q-t), q*q)


def tripling_defect(points, q, pair_check=False):
    # Signed empirical measure T3_*mu - mu, retaining multiplicities at ties.
    masses = {}
    for a in points:
        a %= q
        masses[a] = masses.get(a, 0) - 1
        c = (3*a) % q
        masses[c] = masses.get(c, 0) + 1
    assert sum(masses.values()) == 0
    # Eliminate the constant kernel term and aggregate u*v*(a-b)*(q-a+b).
    occupied, first, second, total = 0, 0, 0, 0
    for a, w in sorted(masses.items()):
        total += w*((q*a-a*a)*occupied + (2*a-q)*first - second)
        occupied += w
        first += w*a
        second += w*a*a
    size = len(points)
    value = F(-2*total, (size*q)**2)
    assert value >= 0
    if pair_check:
        direct = sum(u*v*centered_bernoulli(a-b,q) for a,u in masses.items()
                     for b,v in masses.items()) / size**2
        assert direct == value
    return value


def carry_checks():
    # Exact all-cell check that fixed projected bin admits at most 16*s lifts
    # for every choice of fractional parts. Use the gapped rational test points
    # e/17 to reach every one of the sixteen carry values at each coarse cell.
    s = 16
    counts = [set() for _ in range(s)]
    for a in range(s):
        for b in range(s):
            for e in range(17):
                for f in range(17):
                    j = (15*e+f)//17
                    x = (15*a+b+j)%s
                    assert ((x-b-j)*pow(15,-1,s))%s == a
                    counts[x].add((a,b))
    assert max(map(len,counts)) <= 16*s
    return max(map(len,counts))


def main():
    # Source-independent fixtures include exact invariance and failure of
    # tripling invariance at a genuinely radix-fixed singleton.
    assert tripling_defect(list(range(5)),5,True) == 0
    assert tripling_defect([0],1,True) == 0
    assert tripling_defect([1],5,True) == F(12,25)
    assert (16*1)%5 == 1 and (3*1)%5 == 3
    # A triple-invariant mixed Haar/atomic law has collision tending to 1/4.
    for level in (1,2,4):
        s = 16**level
        one = F(1,2)+F(1,2*s)
        collision = one**2 + (s-1)*F(1,2*s)**2
        assert collision == F(1,4) + F(3,4*s)
        assert one + (4**level-1)*F(1,2*s) == F(1,2)+F(1,2*4**level)
    states = [F(0)]
    for n in range(1,256):
        states.append((16*states[-1] + source_kick(n)) % 1)
    rows = []
    for size in (4, 8, 16, 31, 32, 64, 128):
        sample = [(15*x)%1 for x in states[size:2*size]]
        q = lcm(*(x.denominator for x in sample))
        pts = [x.numerator*(q//x.denominator) for x in sample]
        defect = tripling_defect(pts,q,size<=16)
        substeps = [((2**i)*t)%q for t in pts for i in range(4)]
        averaged_defect = tripling_defect(substeps, q, size <= 8)
        assert averaged_defect > 0
        assert len(set(substeps)) == 4*size
        assert defect > 0
        # Rounded down decimal display is derived from exact integer arithmetic.
        rows.append({"B":size, "floor_million_D3":int(10**6*defect),
                     "floor_million_four_substep_D3":int(10**6*averaged_defect),
                     "D3_numerator_bits":defect.numerator.bit_length(),
                     "D3_denominator_bits":defect.denominator.bit_length()})
    print(json.dumps({"selected_projected_BBP_shells":rows,
                      "rank_method_checked_by_all_pairs_through_B":16,
                      "five_grid_D3":"0", "fixed_fifth_D3":"12/25",
                      "max_parent_cells_at_one_hex_digit":carry_checks()},indent=2))


if __name__ == "__main__":
    main()

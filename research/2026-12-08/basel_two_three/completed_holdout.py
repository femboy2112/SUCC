"""Certified finite tests of the two real hypotheses and the chronological lag control."""
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path
import sys

packet = Path(__file__).resolve().parent
sys.path.insert(0, str(packet.parent.parent / "2026-12-07/inferential_dichotomies"))
from marked_holdout import bbp_interval, machin_interval
from ternary_shell_law import chart_cells
from two_three_observer import tripling_defect


def certified_prefix(length):
    """Return floor(15 pi 16^length) with agreement of four directed endpoints."""
    guard = 10
    results = set()
    for enclosure in (bbp_interval, machin_interval):
        ends = enclosure(length, guard)
        results.update(15*end//16**guard for end in ends)
    assert len(results) == 1
    return results.pop()


def projected_shells(prefix, length, shells):
    grid = 2**48
    rows = []
    for size in shells:
        sample = [(prefix >> (4*(length-n+1)-i-48)) % grid
                  for n in range(size, 2*size) for i in range(4)]
        energy = tripling_defect(sample, grid)
        # Each real point lies within 1/grid; the signed kernel costs at most 16/grid.
        radius = F(16, grid)
        pair_counts = []
        for bits in (4, 8, 12, 16):
            counts = Counter(x >> (48-bits) for x in sample)
            pair_counts.append(sum(c*(c-1) for c in counts.values()))
        rows.append({"B": size, "points": len(sample),
                     "billion_D3_outward": [int(10**9*(energy-radius)),
                                            -(-(10**9*(energy+radius))//1)],
                     "distinct_label_pairs_at_4_8_12_16_bits": pair_counts})
    return rows


def joint_shells(prefix, length):
    rows = []
    for exponent in (8, 9, 10):
        power = 3**exponent
        chart = chart_cells(exponent%2, 3)
        joint, local, ternary = Counter(), Counter(), []
        for n in range((power+7)//8, (3*power+7)//8):
            z = chart[8*n*9//power-9]*pow(16, n, 27)%27
            digit = (prefix >> (4*(length-n+1)-4))%16
            local[z] += 1
            joint[z, digit] += 1
            ternary.append(z)
        size = len(ternary)
        mismatch = max(abs(16*joint[z, a]-local[z]) for z in local for a in range(16))
        revisits = []
        if exponent%2 == 0:
            for lag in (1, 2, 3, 6):
                pairs = zip(ternary, ternary[lag:])
                both = sum(x%9 == 1 and y%9 == 1 for x,y in pairs)
                # A mod-nine chart has six cells, with at most five internal boundaries.
                baseline = sum(x%9 == 1 for x in ternary[:-lag]) if lag%3==0 else 0
                assert abs(both-baseline) <= 5*lag
                revisits.append([lag,both,size-lag])
        rows.append({"A":exponent, "clocks":size, "max_joint_error":str(F(mismatch,16*size)),
                     "mod_nine_even_shell_lag_count_trials":revisits})
    return rows


def main():
    shells = (2053, 8209, 32771)
    length = 2*max(shells)+15
    prefix = certified_prefix(length)
    print(json.dumps({"hex_prefix_length":length,
                      "completed_holdouts":projected_shells(prefix,length,shells),
                      "joint_ternary_readouts":joint_shells(prefix,length)}, indent=2))


if __name__ == "__main__":
    main()

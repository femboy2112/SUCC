"""Certified full and PS-far deficits on the fixed comparison seed K-pi/16.

K=sum_{j>=0}16^(-2^j); the forcing and PS prime-birth partition are fixed.
All phase and enclosure arithmetic uses integers or Fraction.
"""
import json
from collections import Counter
from fractions import Fraction as F
from math import isqrt, lcm


WINDOW = 16
GRID = 16**WINDOW


def next_power(n):
    return 1 << n.bit_length()


def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n)+1))


def ceil_log16(n):
    v, j = 1, 0
    while v < n:
        v *= 16
        j += 1
    return j


def enclosure(v, radius):
    return [((v-radius)*10**6).__floor__(), ((v+radius)*10**6).__ceil__()]


def analyze(B):
    W = B.bit_length()
    horizon = ceil_log16(B**5)
    grid_error = F(1, 15*GRID)
    H = lcm(3, *range(1, 2*B, 2))
    # TWO clean readings have completed gap <= the bound here (both >=0);
    # 2 times the bound is conservative. SP2 supplies h/(10B^4).
    clean_error = 2*F(1, 15*16**horizon) + F(1,H) + F(1,10*B**4)
    assert clean_error <= F(1, B**3*W)
    K = 0
    while (K+1)**5 <= B:
        K += 1
    blocks = []
    locations = []
    for n in range(B,2*B):
        if n == B or prime(2*n-1):
            blocks.append([])
        p = next_power(n)
        d = p-n
        assert 2*p > n+WINDOW
        # At most one nonzero future digit occurs inside the finite window.
        z = 16**(WINDOW-d) if d <= WINDOW else 0
        entry = (z, d > horizon)
        blocks[-1].append(entry)
        locations.append(entry)

    def sweep(gap):
        active = Counter()
        active_clean = 0
        observations = energy = pairs = clean_pairs = 0
        for j, block in enumerate(blocks):
            if j > gap:
                for z, clean in blocks[j-gap-1]:
                    active[z] += 1
                    active_clean += int(clean)
                    observations += 1
            for z, clean in block:
                pairs += observations
                clean_pairs += active_clean if clean else 0
                # The truncated grid lies in [0,1/16], so no |.| clipping or
                # wrapping is required. This counts one orientation per pair.
                energy += sum(count*abs(z-other) for other,count in active.items())
        return 2*pairs, 2*clean_pairs, F(512*energy, GRID)

    far_count, clean_count, far_deficit = sweep(K)
    xs = sorted(z for z, clean in locations)
    # Independent sorted formula for full unmasked ordered absolute differences.
    full_deficit = F(512*sum((2*i+1-B)*z for i,z in enumerate(xs)),GRID)
    genuine_error_per_pair = 256*(2*grid_error + F(1,64*B**2) + F(1,H))
    # T_n decreases from <=1/(64 B^2); cofactor subtractions differ by <1/H.
    # H_l grid-projection always exists for this control, without a claim its
    # initial seed passes the original zero-seed passport.
    full_interval = enclosure(full_deficit/B, B*genuine_error_per_pair)
    far_interval = enclosure(far_deficit/B, F(far_count,B)*genuine_error_per_pair)
    offset = next_power(B)-B
    leading = F(512,15)*(1-F(1,16**offset)+F(1,16**(2*offset)))
    if B <= 256:
        block_of = [j for j,group in enumerate(blocks) for _ in group]
        brute_sum = brute_clean = brute_far = 0
        for i, (z, c) in enumerate(locations):
            for l in range(i):
                if block_of[i]-block_of[l] > K:
                    zz, cc = locations[l]
                    brute_far += 2
                    brute_clean += 2*int(c and cc)
                    brute_sum += 2*min(16*GRID,256*min(abs(z-zz),GRID-abs(z-zz)))
        assert (brute_far,brute_clean,F(brute_sum,GRID))==(far_count,clean_count,far_deficit)
    assert full_interval[0]>0 and 0<far_count<=B*(B-1)
    assert far_interval[0]>0 and clean_count>0
    return {"B":B,"next_power_offset":offset,"SP_gap_blocks":K,
            "completed_digits_retained":WINDOW,
            "zero_digit_run":horizon,"clean_clocks":sum(c for _,c in locations),
            "ordered_far_pairs":far_count,"certified_far_tube_hits_at_least":clean_count,
            "raw_full_deficit_over_B_micro_interval":full_interval,
            "raw_far_deficit_over_B_micro_interval":far_interval,
            "asymptotic_leading_micro_interval":enclosure(leading,F(0))}


if __name__ == "__main__":
    sizes = [127,128,255,256,1023,1024,4095,4096]
    print(json.dumps({"comparison_seed":"K-pi/16", "interval_unit":"one millionth",
                      "shells":[analyze(B) for B in sizes]},indent=2))

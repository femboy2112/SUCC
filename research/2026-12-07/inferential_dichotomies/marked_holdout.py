"""Large two-view collision holdout using BBP fixed-point floors and Machin binary splitting."""
import hashlib
import json
from collections import Counter
from functools import cache
from math import log2

TAPS = ((1, 4), (4, -2), (5, -1), (6, -1))
GATE = set("3456789ab")


def bbp_interval(k, guard):
    """Enclose 16^(k+guard) pi with integer endpoints and the original positive tail."""
    lower = 0
    for n in range(1,k+1):
        shift = 4*(k+guard-n+1)
        for j,w in TAPS:
            lower += (w << shift)//(8*(n-1)+j)
    denom = 15*(k+1)**2
    tail = (16**(guard+1)+denom-1)//denom
    return lower, lower+4*k+tail


def arctan_interval(q, bits):
    """Enclose 2^bits atan(1/q) by an alternating rational series."""
    scale = 1 << bits
    terms = max(1, int(bits/(2*log2(q)))+2)
    assert q**(2*terms+1) > scale  # analytic tail times scale is less than one

    @cache
    def power(j):
        return q**(2*j)

    def split(a,b):
        # den = product of odd denominators. The omitted q-factor in the
        # denominator is q^(2*(b-a-1)); the first local term has exponent 0.
        if b == a+1:
            return (-1 if a%2 else 1), 2*a+1
        mid = (a+b)//2
        x,u = split(a,mid)
        y,v = split(mid,b)
        return x*v*power(b-mid)+y*u, u*v

    num, den = split(0,terms)
    floor = (num << bits)//(den*q*power(terms-1))
    return (floor, floor+2) if terms%2 == 0 else (floor-1, floor+1)


def machin_interval(k,guard):
    a,b = arctan_interval(5,4*(k+guard))
    c,d = arctan_interval(239,4*(k+guard))
    return 16*a-4*d, 16*b-4*c


def prefix_pair(bounds,k,guard):
    scale = 16**guard
    def read(end):
        return end//scale, (15*end+7*(16**k)*scale)//(15*scale)
    lo,hi = map(read,bounds)
    if lo != hi:
        raise ArithmeticError("ambiguous prefix pair: increase fixed-point guard")
    return lo


def read_streams(k):
    guard = 4
    while True:
        try:
            source = prefix_pair(bbp_interval(k,guard),k,guard)
            independent = prefix_pair(machin_interval(k,guard),k,guard)
            break
        except ArithmeticError:
            guard *= 2
    assert source == independent
    return [format(code % 16**k, "x").zfill(k) for code in source], guard


def window(streams,lo,hi,length):
    diagonal = 0
    pairs = 0
    for stream in streams:
        counts = Counter(stream[j:j+length] for j in range(lo-1,hi)
                         if stream[j] in GATE and stream[j+length-1] in GATE)
        diagonal += sum(counts.values())
        pairs += sum(c*c for c in counts.values())
    return dict(total_ordered=pairs, diagonal=diagonal, distinct_times=pairs-diagonal)


def check_gate_sizes():
    # The 240 half-open atoms resolve every digit boundary and all k/15 shifts.
    full = (1 << 240) - 1
    digit_mask = (1 << 15) - 1
    masks = [0]
    for j in range(16):
        piece = digit_mask << (15*j)
        masks.extend(m | piece for m in tuple(masks))
    minimum = 16
    pairs = 0
    for digits, mask in enumerate(masks):
        for k in range(15):
            shift = 16*k
            rotated = ((mask << shift) | (mask >> (240-shift))) & full
            if mask | rotated == full:
                minimum = min(minimum, digits.bit_count())
            pairs += 1
    gate = masks[sum(1 << j for j in range(3,12))]
    shifts = [k for k in range(15) if (gate | (((gate << (16*k)) |
              (gate >> (240-16*k))) & full)) == full]
    shifted = ((gate << 112) | (gate >> 128)) & full
    both_atoms = (gate & shifted).bit_count()
    assert both_atoms == 30 and (gate | shifted) == full
    assert minimum == 9 and shifts == [7,8]
    return dict(gate_shift_pairs=pairs, minimum_digits=minimum,
                contiguous_gate_shift_numerators=shifts, shift_denominator=15,
                covered_atoms=240, overlap_atoms=both_atoms)


def main():
    widths = (3,4,5,6,7,8)
    k = 65536+max(widths)-1
    streams,guard = read_streams(k)
    control = window(streams,1,4096,6)
    assert control["total_ordered"] == 2622
    rows = {}
    for lo,hi in ((1,32768),(32769,65536)):
        rows[f"{lo}..{hi}"] = {str(w):window(streams,lo,hi,w) for w in widths}
    return dict(physical_cutoff=k, guard_hex_digits=guard,
                matching_bbp_machin_prefixes=2, gate_coverage=check_gate_sizes(),
                prefix_sha256=[hashlib.sha256(s.encode()).hexdigest() for s in streams],
                earlier_terminal_control=control, sampled_times_per_window=32768,
                pair_denominator_per_view=32768**2, measurements=rows)


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))

"""Raw BBP carry windows, their completed words, and two seam controls."""
import json
from collections import defaultdict
from fractions import Fraction
from math import prod
from pathlib import Path
import sys

SIBLING = Path(__file__).resolve().parents[1] / "inferential_dichotomies"
sys.path.insert(0, str(SIBLING))
from marked_holdout import read_streams
from prime_fibers import TAPS, depth, prime_sieve


def native(high):
    env = prod(p**depth(8*high,p) for p in prime_sieve(8*high))
    wide = env * 16**9
    packed, raw = 0, 0
    for i in range(1,high+1):
        force = sum(w*(env//(8*(i-1)+j)) for j,w in TAPS)
        packed = (16*packed+force) % wide
        carry, raw = divmod(16*raw+force, env)
        low, remainder = divmod(packed,env)
        assert remainder == raw
        yield i,raw,carry,low,env


def check_words(lows, incoming, true, seam, B, wait):
    g = (B.bit_length()-1)//4
    assert g > 0
    for i in range(B,2*B+wait+10):
        assert 0 <= incoming[i+1] <= 16
        assert incoming[i+1] == true[i]+16*seam[i]-seam[i+1]
    prev = [0]*B
    raw_ids = [0]*B
    word_ids = [0]*B
    decoder = [None,None]
    max_fibers = []
    for m in range(1,10):
        by_true, by_raw = defaultdict(set), defaultdict(set)
        W = 16**m
        for j in range(B):
            i = B+j+wait+m-1
            prev[j] = (16*prev[j]+incoming[i+1])%W
            raw_ids[j] = 17*raw_ids[j]+incoming[i+1]
            word_ids[j] = 16*word_ids[j]+true[i]
            assert prev[j] == lows[i+1] % W
            assert (prev[j]+seam[i+1]) % W == word_ids[j]
            by_true[word_ids[j]].add(raw_ids[j])
            by_raw[prev[j]].add(word_ids[j])
        raw_max = max(map(len,by_true.values()))
        assert max(map(len,by_raw.values())) <= 2
        assert raw_max**g <= (2*(m+1))**g * (g+1)**m
        max_fibers.append(raw_max)
        for k, column in enumerate([raw_ids,prev]):
            if decoder[k] is None and len(set(column)) == B:
                decoder[k] = m
    assert all(decoder)
    return dict(shell=B,wait=wait,complete_carry_decode=decoder[0],register_decode=decoder[1],
                largest_raw_word_fiber_by_depth=max_fibers,
                native_carry_16=sum(x==16 for x in incoming[B+1:2*B+1]))


def seam_control(start, high=96):
    # Perturbing the BBP seed sets its completed phase to a specified rational.
    # The authentic forcing and tail stay unchanged. Use a certified tail bound
    # to isolate the signs at a seam. Read exact raw carries from the integer
    # identity once the seed's true real symbols and seams are certified.
    residues = {}
    for i,raw,_,_,env in native(2*high+2):
        if i >= high:
            residues[i] = raw
    (digits,_), _ = read_streams(2*high+60)
    scale = 16**28
    def tail_interval(i):
        floor = int(digits[i-1:i+27],16)
        left = Fraction(floor,scale)-Fraction(residues[i],env)
        if left < Fraction(-1,2):
            left += 1
        return left, left+Fraction(1,scale)
    y, seams, ds = start, [], []
    for i in range(high,2*high+1):
        lo, hi = tail_interval(i)
        assert 0 < lo < hi < Fraction(1,16)
        assert y < lo or y >= hi
        seams.append(int(y < lo))
        digit, y = divmod(16*y,1)
        ds.append(int(digit))
    ks = [d + 16*a-b for d,a,b in zip(ds,seams,seams[1:])]
    return ks, seams


def run():
    cfg = [(1009,1),(4093,17),(8191,73)]
    end = max(2*b+t for b,t in cfg)+39
    (digits,_), guard = read_streams(end+20)
    shift = 16**12
    y = [0]+[int(x,16) for x in digits[:end+1]]
    e, incoming, lows = [0], [0], [0]
    for i,raw,carry,low,env in native(end):
        approximate = int(digits[i-1:i+11],16)
        e.append(int(2*(raw*shift-env*approximate) > env*shift))
        incoming.append(carry)
        lows.append(low)
    rows = [check_words(lows,incoming,y,e,b,t) for b,t in cfg]
    all_fifteen, fixed = seam_control(Fraction())
    assert set(all_fifteen)=={15} and set(fixed)=={1}
    broken, bits = seam_control(Fraction(1,16**65))
    at = broken.index(16)
    assert at > 0 and broken[at-1]==15 and broken[at+1]==0
    return dict(scope="native source and changed-seed controls", rows=rows, guard=guard,
                fixed_raw_15_count=len(all_fifteen), exceptional_16_offset=at,
                seam_transitions=sum(a!=b for a,b in zip(bits,bits[1:])))


if __name__ == "__main__":
    print(json.dumps(run(),indent=2))

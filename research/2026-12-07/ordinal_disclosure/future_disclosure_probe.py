"""Exact finite-clock recovery and posterior ledgers on the original BBP source."""
from collections import Counter
from fractions import Fraction
from math import log2, prod
from pathlib import Path
import json
import sys

SIBLING = Path(__file__).resolve().parents[1] / "inferential_dichotomies"
sys.path.insert(0, str(SIBLING))
from marked_holdout import read_streams
from prime_fibers import SMALL, depth, prime_sieve, select_prime, source_windows

DIGITS = (2, 1, 1)
MAX_DEPTH = 16
BASE = 16
MESH = 18


def source_data(B, offset):
    # Chronological output samples extend beyond the last candidate start.
    last = 2 * B + offset + MAX_DEPTH + 6
    lag = 16
    high = last + lag
    primes = prime_sieve(8 * high)
    p, _ = select_prime(B, primes)
    envelope = prod(q ** depth(8 * high, q) for q in primes)
    mpowers = [depth(8*high, q) for q in SMALL]
    units = [pow(envelope // q**h, -1, q**ell)
             for q, h, ell in zip(SMALL, mpowers, DIGITS)]
    raw, labels = {}, {}
    for n, u, delta, start, finish, ks in source_windows(B, high, lag, DIGITS, envelope):
        raw[n] = MESH*u//envelope
        if n < 2*B:
            z = tuple((delta // q**(h-k)) * inv % q**ell
                      for q, h, k, ell, inv in zip(SMALL, mpowers, ks, DIGITS, units))
            labels[n] = ("cut", n) if start != finish else (start, n % 9, *z)
    (completed, _), guard = read_streams(last + 1)
    true = {n: int(completed[n-1], 16) for n in range(B, last+1)}
    return p, labels, raw, true, guard


def recover(B, p, labels, stream, offset):
    clocks = range(B, 2*B)
    born = (p+7)//8
    a = {n: 256*(4 * pow(16, n-born, p) % p)//p for n in clocks}
    words = {n: () for n in clocks}
    prev = {n: Fraction(1) for n in clocks}
    columns = {}
    positive, negative, neutral = 0, 0, 0
    collisions = []
    witnesses = None
    O = Counter(labels.values())
    OA = Counter((labels[n], a[n]) for n in clocks)
    base = {n: Fraction(OA[labels[n], a[n]], O[labels[n]]) for n in clocks}
    previous_ow = Counter((labels[n], ()) for n in clocks)
    previous_oaw = Counter((labels[n], a[n], ()) for n in clocks)
    for length in range(1, MAX_DEPTH+1):
        for n in clocks:
            words[n] += (stream[n+offset+length-1],)
        used = Counter(words.values())
        pairs = sum(v*(v-1)//2 for v in used.values())
        collisions.append(pairs)
        ow = Counter((labels[n], words[n]) for n in clocks)
        oaw = Counter((labels[n], a[n], words[n]) for n in clocks)
        posterior = {n: Fraction(oaw[labels[n], a[n], words[n]], ow[labels[n], words[n]])
                     for n in clocks}
        row_count = Counter()
        for n in clocks:
            prefix = words[n][:-1]
            coarse = Fraction(ow[labels[n], words[n]], previous_ow[labels[n], prefix])
            informed = Fraction(oaw[labels[n], a[n], words[n]], previous_oaw[labels[n], a[n], prefix])
            step = informed/coarse
            positive += step > 1
            negative += step < 1
            neutral += step == 1
            prev[n] *= step
            assert prev[n] == posterior[n]/base[n]
            row_count[posterior[n]] += 1
        previous_ow, previous_oaw = ow, oaw
        if length == 1:
            columns["remaining_bits_after_one"] = round(
                sum(c * -log2(float(pr)) for pr, c in row_count.items())/B, 7)
        if not pairs:
            assert all(x == 1 for x in posterior.values())
            assert all(prev[n] == 1/base[n] for n in clocks)
            break
        if pairs:
            repeated = next(key for key, c in used.items() if c > 1)
            witnesses = [n for n in clocks if words[n] == repeated][:2]
    else:
        raise AssertionError("the finite fixture exceeded its declared readout cap")
    assert length >= 2 and witnesses and len(witnesses) == 2
    n, m = witnesses
    assert words[n][:-1] == words[m][:-1] and words[n][-1] != words[m][-1]
    return dict(unique_length=length, equal_clock_pairs_by_prefix=collisions,
                last_collision=[n, m], signed_steps=[positive, negative, neutral], **columns)


def conditional_power_entropy(rows, groups, vals):
    """2^(N H(values | groups)) as the exact ratio of two count products."""
    group = Counter(tuple(row[j] for j in groups) for row in rows)
    both = Counter(tuple(row[j] for j in (*groups, *vals)) for row in rows)
    return Fraction(prod(x**x for x in group.values()), prod(x**x for x in both.values()))


def pack(B, p, labels, true, offset):
    # A genuine finite chain-rule inequality. The observer O is held at start N.
    k, J, r = 1, 4, 5
    rows, born = [], (p+7)//8
    for n in range(B,2*B):
        a = 4*pow(16,n-born,p) % p
        carrier_word = BASE**J * a // p
        digits = [(carrier_word//(BASE**(J-i-1))) % BASE for i in range(J)]
        word = tuple(true[n+offset+i] for i in range(J+r-1))
        rows.append((labels[n],carrier_word,word,*digits,*(word[i:i+r] for i in range(J))))
    target = conditional_power_entropy(rows,(0,),(1,))
    output = conditional_power_entropy(rows,(),(2,))
    remainder = [conditional_power_entropy(rows,(0,3+J+i),(3+i,)) for i in range(J)]
    assert target <= output*prod(remainder)
    return dict(carrier_digits=J*k, tested_future_digits=r, exact_packing_inequality=True)


def run():
    all_rows = []
    for B, offset in [(1009, 1), (4093, 17), (8191, 73)]:
        p, observers, raw, true, guard = source_data(B, offset)
        all_rows.append(dict(shell=B, wait_ticks=offset, selected_prime=p,
                             native_observer_cells=len(set(observers.values())),
                             hexadecimal=recover(B,p,observers,true,offset),
                             raw_18=recover(B,p,observers,raw,offset),
                             packing=pack(B,p,observers,true,offset),
                             independent_guard_digits=guard))
    assert any(row[port]["signed_steps"][1] > 0 for row in all_rows
               for port in ("hexadecimal", "raw_18"))
    # The same low clock phase repeats forever; finite sparse-irrational shadow.
    periodic = tuple(j % 2 for j in range(200))
    assert periodic[1:161] == periodic[3:163]
    sparse = {1 << j for j in range(2,14)}
    for B in (128,512,2048):
        assert all((B+1+i in sparse) == (B+2+i in sparse) for i in range(B-2))
        assert (2*B in sparse) and (2*B-1 not in sparse)
    return dict(scope="actual zero-seeded source and two marked controls",
                rows=all_rows, periodic_control_persists=True,
                sparse_control_linear_delays=[126,510,2046])


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))

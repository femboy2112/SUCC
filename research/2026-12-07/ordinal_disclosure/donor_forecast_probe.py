"""Exact donor completion/readout/score controls. All finite meshes are illustrative."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from math import gcd
import json
from pathlib import Path
import sys

PACKETS = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(PACKETS / "ordinal_carrier"), str(PACKETS / "inferential_dichotomies")]
from clock_depth_probe import TAPS, largest_power, envelope
from marked_holdout import read_streams

PRIMES = (5, 37, 73)
STRIDE, D, RADIX = 4, 16, 16**4


def authentic(shell):
    delays = (0, 1, 13, 67)
    end = 2*shell + D + STRIDE*max(delays)
    denom = envelope(8*end)
    mods = [largest_power(p, 8*end) for p in PRIMES]
    thresholds = [largest_power(p, 8*shell) for p in PRIMES]
    projected_units = [pow(denom//q, -1, q) for q in mods]
    source, old, labels, markers = [0], [], [], []
    force = [0]
    carry_old = [0]*len(PRIMES)
    last = -1
    for n in range(1, end+1):
        f = sum(w*(denom//(8*(n-1)+j)) for j,w in TAPS)
        force.append(f)
        source.append((16*source[-1]+f) % denom)
        if n < shell:
            continue
        depths = tuple(largest_power(p, 8*n) for p in PRIMES)
        if n == shell or depths != previous or any(8*n//t != 8*(n-1)//t for t in thresholds):
            last = n
            carry_old = [source[-1]*inv % q for inv,q in zip(projected_units,mods)]
        else:
            carry_old = [16*x % q for x,q in zip(carry_old,mods)]
        previous = depths
        old.append(tuple(carry_old))
        labels.append(last)
        markers.append(depths)
    clocks = list(range(shell+(-shell)%STRIDE,2*shell,STRIDE))
    by_clock = {}
    contexts = [defaultdict(list) for _ in PRIMES]
    for n in clocks:
        ix = n-shell
        carriers = tuple((after-before) % mod
                         for after,before,mod in zip(old[ix+D],old[ix],mods))
        raw = (source[n+D]-source[n]) % denom
        loc = tuple((raw*inv % mod)//(mod//available) % p
                    for p,inv,mod,available in zip(PRIMES,projected_units,mods,markers[ix+D]))
        base_cell = (labels[ix],n%36,loc) if labels[ix] == labels[ix+D] else ("cut",n)
        coarse = tuple(2*x//q for x,q in zip(carriers,mods))
        for i, bank in enumerate(contexts):
            bank[(base_cell, coarse[:i]+coarse[i+1:])].append(n)
        by_clock[n] = carriers
    precision = 44
    (digits,_),guard = read_streams(end+precision)
    scale = 16**precision
    multiplier = 16**D-1
    def completed_word(t, delta, q, bins):
        block = int(digits[t-1:t-1+precision],16)
        low = (multiplier*block*q + delta*scale)*bins
        high = low + multiplier*q*bins
        a, b = low//(scale*q), high//(scale*q)
        assert a == b
        return a % bins
    records = []
    for i,(p, q, bank) in enumerate(zip(PRIMES,mods,contexts)):
        counts = Counter()
        for members in bank.values():
            if len(members) > 1:
                counts["repeated_clock_cells"] += 1
            for host in members:
                if len(members) < 2:
                    continue
                for donor in members:
                    delta = (by_clock[donor][i] - by_clock[host][i]) % q
                    for s in delays:
                        t = host + STRIDE*s
                        shifted = delta*pow(RADIX,s,q) % q
                        out = completed_word(t, shifted, q, RADIX**2)
                        real = completed_word(t, 0, q, RADIX**2)
                        counts["completion_checks"] += 1
                        counts["changed_output"] += out != real
                        if delta:
                            assert (shifted*pow(RADIX,-s,q)-delta)%q == 0
                            assert q//gcd(q,delta) <= RADIX
                            assert out//RADIX != real//RADIX
                            counts["distinct_realized_first_digits"] += 1
                        if donor == host:
                            assert out == real
                        # Advancing the announced future readout by a stride must
                        # shift its first word to the next genuine surrogate digit.
                        next_digit = completed_word(t+STRIDE, RADIX*shifted%q, q, RADIX)
                        assert next_digit == out%RADIX
                        counts["successor_checks"] += 1
                        if delta and s and counts["forcing_replays"] < 80:
                            u = (source[host+D]-source[host] + delta*(denom//q))%denom
                            for z in range(host+1,t+1):
                                u = (16*u + force[z+D]-force[z])%denom
                            assert u == (source[t+D]-source[t]+shifted*(denom//q))%denom
                            counts["forcing_replays"] += 1
                            counts["stale_carrier_detected"] += shifted != delta
        assert counts["repeated_clock_cells"] and counts["changed_output"]
        assert counts["stale_carrier_detected"] and counts["forcing_replays"]
        records.append(dict(prime=p, cells=len(bank), **counts))
    return dict(B=shell, starts=len(clocks), guard=guard, real_bin_digits=2,
                coarse_side_bins=2, initial_low_digits=1, stride_delays=delays, records=records)


def cycle_controls():
    rows = []
    for den, radical in [(5**7,5), (37**4,37), (73**3,73),
                         (5*37*73,5*37*73), (25*37*73,5*37*73),
                         (25*37**2*73,5*37*73)]:
        size = den//radical
        step = pow(RADIX,9,den)
        possible = 0
        for initial in range(9):
            z = pow(RADIX,initial,den)
            expected = z%radical
            path = set()
            for t in range(size):
                assert z%radical == expected
                path.add(z)
                possible += RADIX*min(z,den-z) < den
                z = z*step % den
            assert len(path) == size
        upper = Fraction(1,4096) if radical in PRIMES else Fraction(1,5)
        assert Fraction(possible,9*size) <= upper
        rows.append(dict(denominator=den, steps=9*size, possible_digit_agreements=possible))
    return rows


def individual_hex_controls():
    modulus = 5*37*73
    spectrum = Counter()
    reduced = defaultdict(Counter)
    for x in range(1,modulus):
        z, possible = x, 0
        for tick in range(9):
            possible += 16*min(z,modulus-z) < modulus
            z = 16*z % modulus
        assert z == x
        spectrum[possible] += 1
        reduced[modulus//gcd(modulus,x)][possible] += 1
    assert max(spectrum) == 5 and spectrum[5] > 0
    assert reduced[37] == {1:36} and reduced[73] == {0:36,1:18,3:18}
    return dict(squarefree_residue_counts=dict(sorted(spectrum.items())),
                reduced_37_counts=reduced[37],reduced_73_counts=reduced[73])


def mixture_control(prime):
    # A finite binary submixture: both one-symbol signs and a two-symbol
    # word at both offsets. It exercises exact prefix marginalization.
    def expert(v, word, offset, tilt):
        k = len(word)
        p = Fraction(1, 2**k)
        score = Fraction(1)
        for n in range(offset,len(v),k):
            actual = v[n:n+k]
            chance = Fraction(1,2**(k-len(actual))) if actual == word[:len(actual)] else 0
            score *= 1 + tilt*(chance-p)
        return score
    @lru_cache(None)
    def mixture(v):
        experts = [(w,r,Fraction(sign,2)) for w in ("0","1","00","01","10","11")
                   for r in range(len(w)) for sign in (1,-1)]
        return (1+sum(expert(v,*e) for e in experts)/len(experts))/2
    depth = 10
    grids = [(2**depth)*s//prime for s in range(prime)]
    word_counts = Counter(format(i, f"0{depth}b") for i in grids)
    prefix = Counter()
    for v,c in word_counts.items():
        for m in range(depth+1):
            prefix[v[:m]] += c
    cutoff = Fraction(6,5)
    fired = 0
    changed = 0
    for v, ct in word_counts.items():
        last = Fraction(1)
        hit = False
        for m in range(1,depth+1):
            earlier, now = v[:m-1],v[:m]
            assert mixture(earlier+"0")+mixture(earlier+"1") == 2*mixture(earlier)
            ratio = mixture(now)/mixture(earlier)
            assert Fraction(1,3) <= ratio <= 3
            qpred = Fraction(prefix[now],prefix[earlier])
            last *= ratio/(2*qpred)
            assert last == mixture(now)*prime/(2**m*prefix[now])
            hit |= last >= cutoff
            changed += qpred != Fraction(1,2)
        fired += ct*hit
    assert 0 < fired*cutoff < prime
    lock = "0"*depth
    lock_score = mixture(lock)*prime/(2**depth*prefix[lock])
    assert (lock_score > cutoff) == (prime == 65537)
    # Every delay permutes the coherent donor grid. Changing its basis to
    # an even modulus is an adversarial failure of the no-loss transport.
    for s in (0,1,7,10**5):
        assert len({t*pow(2,s,prime)%prime for t in range(prime)}) == prime
    assert len({(t*2)%32 for t in range(32)})==16
    return dict(control="finite binary submixture on explicitly changed denominator",
                depth=depth, prime=prime, exact_anytime_hit_mass=str(Fraction(fired,prime)),
                ville_limit=str(1/cutoff), locked_word_gain=str(lock_score),
                nonuniform_reference_transitions=changed)


if __name__ == "__main__":
    print(json.dumps(dict(authentic=[authentic(1009),authentic(2053)], cycles=cycle_controls(), individual_hex=individual_hex_controls(), scoring=[mixture_control(q) for q in (2053,65537)]),indent=2))

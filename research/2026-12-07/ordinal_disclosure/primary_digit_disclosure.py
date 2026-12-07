"""Audit true BBP primary digits, clipped time classes, and finite losses."""
from bisect import bisect_right
from collections import Counter, defaultdict
import json
from fractions import Fraction
from math import log, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "ordinal_carrier"))
from causal_prime_memory_probe import states
from clock_depth_probe import PRIMES, TAPS, largest_power

LAG = 16


def valuation(x, p, limit):
    if x == 0:
        return limit
    v = 0
    while x % p == 0 and v < limit:
        v += 1
        x //= p
    return v


def rounded_log_p(n, p):
    width, power = 0, 1
    while power < n:
        width += 1
        power *= p
    return width


def run(shell, gap):
    end = 2*shell + gap + 7 + LAG + 1
    thresholds = {p:largest_power(p, 8*shell) for p in PRIMES}  # ell=1
    cuts = [k for k in range(shell+1,end+1)
            if any((8*k)//thresholds[p] != (8*(k-1))//thresholds[p]
                   or largest_power(p,8*k) != largest_power(p,8*(k-1))
                   for p in PRIMES)]
    data = {}
    for p in PRIMES:
        den, deep, full = states(p, thresholds[p], end)
        data[p] = []
        for n in range(shell,2*shell+gap+7):
            mod = largest_power(p, 8*(n+LAG))
            scale = den//mod
            deep_num = (deep[n+LAG] - deep[n]) % den
            true_num = (full[n+LAG] - full[n]) % den
            assert deep_num % scale == true_num % scale == 0
            z = deep_num//scale
            assert z%p == (true_num//scale)%p
            data[p].append((z,mod))

    fibers = defaultdict(list)
    for n in range(shell+(-shell)%4,2*shell,4):
        li, ri = bisect_right(cuts,n), bisect_right(cuts,n+LAG)
        label = (li,n%36,*(data[p][n-shell][0] % p for p in PRIMES))
        fibers[("cut",n) if li != ri else label].append(n)
    sample = sum(map(len, fibers.values()))
    hidden = sum(len(f)*log(len(f)) for f in fibers.values()) / sample
    experiments = {}
    for p in PRIMES:
        report = Counter()
        for label, group in fibers.items():
            size = len(group)
            if size < 2:
                report["already_identified"] += 1
                continue
            step = group[1]-group[0]
            assert step % 36 == 0 and group == [group[0]+j*step for j in range(size)]
            z, den = data[p][group[0]-shell]
            cap = valuation(den,p,100)
            loss = valuation(z,p,cap)
            rotation_depth = valuation((pow(16,step,p**(cap+1))-1) % p**(cap+1),p,cap+1)
            assert rotation_depth == min(cap+1,1+valuation(step,p,cap+1))
            power = pow(16,gap,den)
            ideal = [power*data[p][n-shell][0] % den for n in group]
            actual = [data[p][n+gap-shell][0] for n in group]
            regular = [bisect_right(cuts,n)==bisect_right(cuts,n+gap+LAG) for n in group]
            assert all(x==y for x,y,free in zip(actual,ideal,regular) if free)
            enough = rounded_log_p(size,p)
            report["nontrivial_fibers"] += 1
            for m in range(max(cap,enough)+1):
                used = min(cap, 1+m)
                ideal_report = [z%p**used//p for z in ideal]
                groups = defaultdict(list)
                for j,read in enumerate(ideal_report):
                    groups[read].append(j)
                exponent = max(0,used-loss-rotation_depth)
                ideal_period = p**exponent
                predicted = {tuple(range(j,size,ideal_period))
                             for j in range(min(size,ideal_period))}
                observed = {tuple(v) for v in groups.values()}
                assert observed == predicted
                q, rem = divmod(size,ideal_period)
                counts = Counter(len(v) for v in groups.values())
                if q:
                    assert counts[q] == ideal_period-rem
                if rem:
                    assert counts[q+1] == rem
                report["exact_partition_checks"] += 1
                # A finite-depth mutation that discards silent leading p-positions.
                mutant_period = p**max(0,used-1)
                if min(size,mutant_period) != len(groups):
                    report["unadjusted_rank_failures"] += 1
                if m == enough:
                    for j,(n,read) in enumerate(zip(group,actual)):
                        decoded = groups.get(read%p**used//p, [])
                        success = decoded == [j]
                        report["adaptive_correct_on_nontrivial"] += success
                        report["adaptive_ambiguous_or_wrong"] += not success
                        if not regular[j]:
                            report["cut_windows_checked"] += 1
                            report["cut_changed_actual_register"] += (read%p**used//p != ideal_report[j])
            assert all(data[p][n-shell][1]==den for n in group)
        experiments[p] = dict(report)
    allocations = [(0,0,0,0), (1,1,0,0), (0,1,1,0), (1,0,1,1),
                   (1,1,1,1), (2,1,1,0), (3,0,0,0)]
    binary_mod = 2**(2+max(m[0] for m in allocations))
    clock = [0]
    for n in range(1,end+1):
        force = sum(Fraction(w,8*(n-1)+t) for t,w in TAPS)
        assert force.denominator % 2
        clock.append((16*clock[-1] + force.numerator*pow(force.denominator,-1,binary_mod))
                     % binary_mod)
    mixed = Counter()
    for group in fibers.values():
        if len(group)<2:
            continue
        step = group[1]-group[0]
        assert valuation(step,2,32) == 2
        for budget in allocations:
            periods = [2**budget[0]]
            words = [[] for _ in group]
            actual = [[] for _ in group]
            for j,n in enumerate(group):
                binary = clock[n+gap+2]%(4*periods[0])//4
                words[j].append(binary)
                actual[j].append(binary)
            for p,m,shift in zip(PRIMES,budget[1:],(gap,gap+3,gap+7)):
                z,mod = data[p][group[0]-shell]
                k = valuation(mod,p,100)
                used = min(1+m,k)
                exponent = max(0,used-valuation(z,p,k)-1-valuation(step,p,k+1))
                periods.append(p**exponent)
                for j,n in enumerate(group):
                    ideal_z = data[p][n-shell][0] * pow(16,shift,mod) % mod
                    words[j].append((ideal_z % p**(m+1))//p)
                    actual[j].append(data[p][n+shift-shell][0] % p**(m+1)//p)
            period = prod(periods)
            buckets = defaultdict(list)
            for j,word in enumerate(words):
                buckets[tuple(word)].append(j)
                n = group[j]
                clean = bisect_right(cuts,n) == bisect_right(cuts,n+gap+7+LAG)
                if clean:
                    assert words[j] == actual[j]
                    mixed["clean_actual_mixed_reads"] += 1
            predicted = {tuple(range(j,len(group),period))
                         for j in range(min(period,len(group)))}
            assert predicted == {tuple(v) for v in buckets.values()}
            mixed["exact_mixed_partitions"] += 1
    return dict(shell=shell, delay=gap, starts=sample, observation_cells=len(fibers),
                hidden_clock_nats_display=round(hidden,7), p=experiments,
                mixed_place_checks=dict(mixed))


if __name__ == "__main__":
    print(json.dumps([run(2053,19),run(4099,47),run(8191,79)], indent=2))

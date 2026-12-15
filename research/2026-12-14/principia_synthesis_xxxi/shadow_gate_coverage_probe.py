#!/usr/bin/env python3
"""PRINCIPIA SYNTHESIS XXXI -- SX-01..04 shadow-gate coverage probe.

Main XXXI research round. Exact integer arithmetic only. No floats in any
decision. Tests whether the RN-71 source-below gate

    (n-2)^2 * 4^r  >  9 * u^2 * 3^r        (r >= 2, u != 4)

together with exact capture (u == 4) is a COMPLETE local certificate of
sub-source descent, by comparing its first firing time against the true
Collatz stopping time sigma(n) = first j>=1 with T^j(n) < n.

Conventions (RN-68/70/71):
  T(n) = n//2 if n even else (3n+1)//2        (shortened map, positive ints)
  r(u):  u == 4            -> CAPTURE (return None)
         u even, u != 4    -> v2(u - 4)
         u odd             -> v2(3u - 1)
A source n is "gate-covered" if some prefix state u_j = T^j(n), reached at or
before the orbit first drops below n, satisfies capture or the gate with r>=2.
A "miss" is a seed whose orbit drops below n (finite stopping time) with NO
capture/gate firing on the prefix [0, sigma). Misses mean the gate is sound
but INCOMPLETE: forward growth outran shadow depth (the RN-73 open regime).

Nothing here claims Collatz. Stopping times are observed, not assumed universal;
the orbit walk is capped and any cap hit is reported, not silently convergent.
"""
import sys

def v2(x):
    # 2-adic valuation of a positive integer
    r = 0
    while x % 2 == 0:
        x //= 2
        r += 1
    return r

def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

def shadow_r(u):
    """RN-68 orientation-selected shadow depth; None marks exact capture u==4."""
    if u == 4:
        return None
    if u % 2 == 0:
        return v2(u - 4)          # u even, u != 4
    return v2(3 * u - 1)          # u odd

def gate_fires(n, u, r):
    """Exact integer RN-71 source-below gate (6). Requires r>=2, u!=4."""
    if r is None:        # capture handled by caller
        return False
    if r < 2:
        return False
    # (n-2)^2 * 4^r > 9 * u^2 * 3^r   -- pure integers, no rounding
    return (n - 2) ** 2 * (4 ** r) > 9 * (u * u) * (3 ** r)

def analyse(n, cap=100000):
    """Return dict describing gate coverage vs stopping time for odd source n>2."""
    u = n
    j = 0
    first_fire_j = None          # first prefix index with capture or gate
    first_fire_kind = None       # 'capture' or 'gate'
    first_fire_r = None
    first_fire_u = None
    sigma = None                 # first j>=1 with u < n
    peak = n                     # max state on the prefix [0, sigma] (or until fire/cap)
    # evaluate the source itself (j=0) too: a deep-shadow source can self-certify
    while j <= cap:
        r = shadow_r(u)
        if first_fire_j is None:
            if u == 4:
                first_fire_j, first_fire_kind, first_fire_r, first_fire_u = j, 'capture', None, u
            elif gate_fires(n, u, r):
                first_fire_j, first_fire_kind, first_fire_r, first_fire_u = j, 'gate', r, u
        if j >= 1 and u < n and sigma is None:
            sigma = j
        if u > peak:
            peak = u
        # stop once we know both the first firing and the stopping time,
        # or we have reached 1
        if (first_fire_j is not None and sigma is not None) or u == 1:
            break
        u = T(u)
        j += 1
    capped = (j >= cap)
    # coverage: did the gate fire at or before the natural sub-n descent?
    if sigma is None:
        covered = (first_fire_j is not None)   # reached 1 by capture w/o going below n (n in {1,2} only)
    else:
        covered = (first_fire_j is not None and first_fire_j <= sigma)
    return dict(n=n, sigma=sigma, fire_j=first_fire_j, fire_kind=first_fire_kind,
                fire_r=first_fire_r, fire_u=first_fire_u, peak=peak, covered=covered,
                capped=capped)

def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    odds = range(3, N + 1, 2)
    total = 0
    covered = 0
    misses = []
    capped = 0
    fire_at_source = 0            # self-certifying sources (fire_j == 0)
    max_fire_r = 0
    # overshoot (peak/n) among COVERED seeds at their firing, as exact rationals compared
    worst_overshoot_num = 1
    worst_overshoot_den = 1
    worst_overshoot_n = None
    for n in odds:
        res = analyse(n)
        total += 1
        if res['capped']:
            capped += 1
            continue
        if res['covered']:
            covered += 1
            if res['fire_j'] == 0:
                fire_at_source += 1
            if res['fire_r'] and res['fire_r'] > max_fire_r:
                max_fire_r = res['fire_r']
            # track worst peak/n overshoot (exact int compare peak*den vs num*n)
            if res['peak'] * worst_overshoot_den > worst_overshoot_num * n:
                worst_overshoot_num, worst_overshoot_den, worst_overshoot_n = res['peak'], n, n
        else:
            if len(misses) < 20:
                misses.append(res)

    miss_count = total - covered - capped
    print(f"seeds (odd 3..{N}): {total}")
    print(f"gate/capture covered by stopping time: {covered}")
    print(f"MISSES (descend below n with gate never firing on the prefix): {miss_count}")
    print(f"self-certifying sources (fire at j=0): {fire_at_source}")
    print(f"max firing shadow-depth r among covered: {max_fire_r}")
    print(f"worst peak/n overshoot among covered: {worst_overshoot_num}/{worst_overshoot_n}"
          f" ~ {worst_overshoot_num/worst_overshoot_n:.3f}" if worst_overshoot_n else "n/a")
    print(f"orbit-cap hits (reported, not assumed convergent): {capped}")
    print("first 20 miss seeds (n, sigma, peak, first_fire_j):")
    for m in misses:
        print(f"  n={m['n']} sigma={m['sigma']} peak={m['peak']} fire_j={m['fire_j']} fire_kind={m['fire_kind']}")
    # verdict
    if miss_count > 0:
        print("VERDICT: proposed rank 'every n>2 gate-covered by its stopping time' is REFUTED;"
              " the gate is sound but INCOMPLETE. Misses are the RN-73 growth>shadow regime.")
    else:
        print("VERDICT: no miss in range (gate covered every stopping time here) -- OBSERVED, range-bounded, not universal.")

if __name__ == "__main__":
    main()

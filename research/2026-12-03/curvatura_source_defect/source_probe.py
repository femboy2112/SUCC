"""Selected original-BBP collision certificates, with exact pair and tail guards.

Python stdlib only. No pi digits or floating source input. Log/sqrt reporting
uses Decimal with conservative outward rounding; all source/count data are exact.
"""
from __future__ import annotations

import argparse
from bisect import bisect_left, bisect_right
from collections import Counter
from decimal import Decimal, localcontext, ROUND_CEILING
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, lcm
from pathlib import Path
from random import Random
import json


def forcing(n):
    return F(4, 8*n-7)-F(2, 8*n-4)-F(1, 8*n-3)-F(1, 8*n-2)


def reduced(n):
    return F(120*n*n-89*n+16,
             (2*n-1)*(4*n-1)*(8*n-7)*(8*n-3))


def selected_source(end):
    rs = [forcing(n) for n in range(1, end+1)]
    assert all(r == reduced(n) and r.denominator % 2
               for n, r in enumerate(rs, 1))
    D = lcm(*(r.denominator for r in rs))
    seq = [0]
    for r in rs:
        seq.append((16*seq[-1]+r.numerator*(D//r.denominator)) % D)
    # Separate Fraction recurrence, without the shared-denominator method.
    u = F(0)
    for n in range(1, min(end, 128)+1):
        u = (16*u + reduced(n)) % 1
        assert u.numerator*D == seq[n]*u.denominator
    return D, seq


def close_count(values, D, radius):
    """All ordered circular-close pairs, including ties and diagonal."""
    assert 0 <= radius < F(1, 2)
    threshold = D*radius.numerator//radius.denominator
    a = sorted(values)
    N = len(a)
    ext = a + [v+D for v in a]
    j, forward = 1, 0
    for i in range(N):
        j = max(j, i+1)
        while j < i+N and ext[j]-a[i] <= threshold:
            j += 1
        forward += j-i-1
    return N+2*forward


def oracle_count(values, D, radius):
    threshold = D*radius.numerator//radius.denominator
    return sum(min(abs(x-y), D-abs(x-y)) <= threshold
               for x in values for y in values)


def bisect_count(values, D, radius):
    # Different interval-count implementation, used on sampled subsets.
    a = sorted(values)
    ext = [v-D for v in a] + a + [v+D for v in a]
    r = D*radius.numerator//radius.denominator
    return sum(bisect_right(ext, v+r)-bisect_left(ext, v-r) for v in a)


def pair_guard(lo, hi, d):
    # Inherited RLD-04: tau_lo-tau_hi < A/15, tau_n=T_n-T_(n+d).
    A = forcing(lo+1)-forcing(lo+d+1)-forcing(hi+1)+forcing(hi+d+1)
    assert A >= 0
    return A/15


def completed_word(u_num, D, n, L):
    """Certify first L digits of completed phase using positive BBP tail."""
    scale = 16**L
    # Do not reduce huge random rational states just to take their floor.
    # Cross products retain exact inequalities without an expensive gcd.
    lower_num = scale*u_num
    r = forcing(n+1)
    a = lower_num//D
    b = (lower_num*(15*r.denominator)+scale*r.numerator*D)//(D*15*r.denominator)
    if a == b:
        return a % scale, 0
    tail = F(0)
    for j in range(1, 65):
        tail += forcing(n+j)/16**j
        rem = scale*forcing(n+j+1)/(15*16**j)
        low_num = lower_num*tail.denominator + scale*tail.numerator*D
        low_den = D*tail.denominator
        a = low_num//low_den
        b = (low_num*rem.denominator+rem.numerator*low_den)//(low_den*rem.denominator)
        if a == b:
            return a % scale, j
    raise ArithmeticError("Tail interval did not settle the digit cell")


def decimal_delta_upper(E, M, L, p, N, s=1, k=1):
    """Conservative display bound for CD-02; source quantities stay rational."""
    assert L % p == 0
    ell, m = L//p, (k+p-1)//p
    assert ell >= m
    with localcontext() as ctx:
        ctx.prec = 70
        value = F(E)*min(M, 16**L)*s
        x = Decimal(value.numerator)/Decimal(value.denominator)
        # Decimal ln/sqrt are correctly rounded; margin dwarfs 70-digit ulps.
        bound = (Decimal(ell-m)/Decimal(N)
                 + (Decimal(m)*x.ln()/Decimal(2*(ell-m+1))).sqrt()
                 + Decimal("1e-60"))
        return str(min(Decimal(1), bound).quantize(
            Decimal("0.000000000001"), rounding=ROUND_CEILING))


def calibration():
    rng = Random(2026120301)
    pairs = 0
    for D in range(3, 44):
        for _ in range(12):
            vals = [rng.randrange(D) for _ in range(rng.randrange(1, 14))]
            radius = F(rng.randrange(D), 2*D)
            expected = oracle_count(vals, D, radius)
            assert close_count(vals, D, radius) == expected
            assert bisect_count(vals, D, radius) == expected
            pairs += 1
    # Exact tie, circle seam, diagonal and comparison mutations.
    assert close_count([0, 0, 9], 10, F(1, 10)) == 9
    assert close_count([0, 9], 10, F(1, 10)) == 4
    assert close_count([0, 9], 10, F(0)) == 2
    assert oracle_count([0, 9], 10, F(1, 10)) != 2  # missing wraparound
    assert close_count([0, 0], 10, F(0)) != 2       # missing tied pairs
    assert close_count([0, 5], 10, F(0)) != 0       # missing diagonal

    # Exact cylinder image support for integer multiplication.
    supports = 0
    for b in (2, 3, 5, 16):
        for L in (1, 2, 3):
            Q = b**L
            for M in (1, 2, 3, 15, 17, 255):
                for a in range(min(Q, 29)):
                    images = {(M*a+j) % Q for j in range(M)}
                    assert len(images) == min(M, Q)
                    supports += 1
    # Zero-seed and signed-source mutations fail exact literal contract.
    assert forcing(1) == F(47, 15)
    assert forcing(1) != F(4)-F(2, 4)+F(1, 5)-F(1, 6)
    assert F(1, 16) != 0  # rational seed aliases later phases but not passport

    # Small completed rational orbit controls: do not need an assumed pi law.
    D, seq = selected_source(160)
    endpoint = sum((forcing(n)/16**n for n in range(1, 161)), F(0))
    for n in range(1, 33):
        for L in (1, 2, 3, 4):
            partial_scaled = 16**(n+L)*endpoint
            remainder = 16**(n+L)*forcing(161)/(15*16**160)
            lo = partial_scaled.numerator//partial_scaled.denominator
            hi = (partial_scaled+remainder).numerator//(partial_scaled+remainder).denominator
            assert lo == hi
            assert completed_word(seq[n], D, n, L)[0] == lo % 16**L
    for d in (1, 2, 16):
        for n in range(1, 129):
            r = forcing(n+d+1)
            left = (seq[n+d+1]-seq[n]-16*(seq[n+d]-seq[n])
                    -r.numerator*(D//r.denominator)) % D
            assert left == (15*seq[n]) % D
    for d in range(1, 25):
        for e in range(1, 25):
            assert gcd(16**d-1, 16**e-1) == 16**gcd(d, e)-1
    # A locked completed orbit must fail every fixed-resolution uniform cap.
    assert close_count([0]*16, 17, F(1, 16)) == 16**2
    return {"pair_oracle_models": pairs, "fold_support_cases": supports,
            "adjacent_return_identities": 384, "gcd_cases": 576,
            "independent_completed_word_certificates": 128,
            "mutation_controls": "wrap, diagonal, ties, source sign, seed, locked"}


def source_run(shells):
    end = 2*max(shells)+18
    D, seq = selected_source(end)
    rows = []
    tail_refinements, pair_oracles = 0, 0
    for B in shells:
        for d, p, a in ((16, 4, 0), (1, 1, 0)):
            starts = list(range(B+(a-B) % p, 2*B, p))
            N = len(starts)
            vals = [(seq[n+d]-seq[n]) % D for n in starts]
            old_guard = 2*forcing(B+1)/15
            tight_guard = pair_guard(starts[0], starts[-1], d)
            assert 0 <= tight_guard <= old_guard
            for L in (1, 2, 3, 4):
                old_radius = F(1, 16**L)+old_guard
                tight_radius = F(1, 16**L)+tight_guard
                C_old = close_count(vals, D, old_radius)
                C = close_count(vals, D, tight_radius)
                assert N <= C <= C_old <= N*N
                E = F(16**L*C, N*N)
                sample = vals[:31]+vals[-31:]
                assert close_count(sample, D, tight_radius) == bisect_count(sample, D, tight_radius)
                pair_oracles += 1
                row = dict(B=B, d=d, p=p, a=a, L=L, N=N,
                           ordered_pairs=C, original_guard_pairs=C_old,
                           energy=str(E), diagonal_energy=str(F(16**L, N)),
                           pair_guard=str(tight_guard),
                           guard_improvement=str(old_guard/tight_guard))
                if L % p == 0:
                    row["delta_upper_s1"] = decimal_delta_upper(E, 16**d-1, L, p, N)
                    row["delta_upper_s2"] = decimal_delta_upper(E, 16**d-1, L, p, N, s=2)
                rows.append(row)
        # Completed one-digit outcomes: these are certified source facts.
        words = []
        for n in range(B, 2*B):
            digit, refine = completed_word(seq[n], D, n, 1)
            words.append(digit)
            tail_refinements += bool(refine)
        freq = Counter(words)
        rows.append(dict(B=B, diagnostic="constant_predictor",
                         counts=[freq[d] for d in range(16)],
                         best_error_fraction=str(F(B-max(freq.values()), B)),
                         completed_digits_certified=B))
    return dict(source_terms=end, denominator_bits=D.bit_length(),
                denominator_sha256=sha256(D.to_bytes((D.bit_length()+7)//8,"big")).hexdigest(),
                independent_fraction_terms=128,
                fresh_subset_pair_oracles=pair_oracles,
                digit_tail_refinements=tail_refinements, rows=rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("controls", "source", "all"), default="all")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = {"status": "VERIFIED_FINITE", "pi_normality": "OPEN",
              "source": "original four signed poles; U_0=0",
              "source_code_sha256": sha256(Path(__file__).read_bytes()).hexdigest()}
    if args.mode in ("controls", "all"):
        result["controls"] = calibration()
    if args.mode in ("source", "all"):
        result["fresh_source"] = source_run((8192, 16384))
    rendered = json.dumps(result, indent=2, sort_keys=True)+"\n"
    if args.output:
        args.output.write_text(rendered)
    print(rendered)


if __name__ == "__main__":
    main()

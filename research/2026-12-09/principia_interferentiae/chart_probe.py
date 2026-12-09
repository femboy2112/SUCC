"""Exact finite charts. Replay with python -B chart_probe.py > chart_receipt.json.

Use prime_probe's OR-02 bank with gamma=1/3. Recompute the rational terminal
by direct weighted pole summation. The changed-seed lock subtracts one common
integer z from that terminal before *any* chart change. B=271 is a holdout.
"""
from collections import Counter
from fractions import Fraction as F
import json

from prime_probe import LANES, source, check, checks

BINS = (2, 4, 16)


def reference(xs, D, M, *, floor_only=False):
    """Unnormalized joint masses at total weight len(xs)*M*D.

    The common sum phase is x/D. Given an independent uniform first bin U,
    the second bin is S-1-U mod M with S stochastically rounded from M*x/D.
    """
    hist = [0]*M
    for x in xs:
        k, r = divmod(M*x, D)
        if floor_only:
            r = 0
        hist[k % M] += D-r
        hist[(k+1) % M] += r
    return [hist[(i+j+1) % M] for i in range(M) for j in range(M)]


def calibrate():
    # Integrate the reference by independent midpoint enumeration. For
    # x=k/(M*L) all bin edges of U and x-U fall on the (M*L)-point mesh.
    L = 8
    for M in BINS:
        D = M*L
        for x in range(D):
            counts = [0]*(M*M)
            for j in range(D):
                a = (2*j+1)//(2*L)
                b = ((2*x-2*j-1) % (2*D))//(2*L)
                counts[M*a+b] += M
            check(counts == reference([x], D, M), "continuous-bin oracle")
            mutated = reference([x], D, M, floor_only=True)
            check(sum(abs(a-b) for a,b in zip(counts, mutated)) == 2*M*M*(x % L),
                  "floor mutation exact error")
        check(reference([0], D, M) == reference([0], D, M, floor_only=True),
              "integral null")
        check(reference([L//2], D, M) != reference([L//2], D, M, floor_only=True),
              "half-bin mutation detected")
        check(reference(list(range(D)), D, M) == [D*L]*(M*M),
              "uniform sum null")


def run(B):
    N = 2*B+1
    Q, c, z, bank = source(B)
    terminal = sum(F(m*16**(N-n), 8*n-8+j) for n in range(1, N+1) for m,j in LANES)
    A, q = terminal.numerator, terminal.denominator
    check((A-c*(q//Q))//q == z, "base floor")
    D = Q*16**B
    row = {"B": B, "charts": len(bank), "results": []}
    for name, drop in (("CM", 0), ("lock", z)):
        a = A-drop*q
        xs = [(((z-drop)*Q+c)*16**(B-t)) % D for t in range(1, B+1)]
        refs = {M: reference(xs, D, M) for M in BINS}
        floors = {M: reference(xs, D, M, floor_only=True) for M in BINS}
        totals = Counter()
        for p, (fp, _) in bank.items():
            J = Q*p
            E = q//J
            C = a*pow(E, -1, J) % J
            new_z = (a-C*E)//q
            w = (new_z + C*pow(J, -1, 16**B)) % 16**B
            check(C == (p*c-Q*fp*pow(16, N, p)) % J, "charge from old pulse")
            check(new_z == (A-C*E)//q-drop, "shared terminal shift")
            check(0 <= a-new_z*q-C*E < q, "chart tail")
            counts = {M: [0]*(M*M) for M in BINS}
            for t, x in enumerate(xs, 1):
                L = 16**t
                u, v = C*pow(16, -t, J) % J, w % L
                y = (u*L+v*J) % (J*L)
                check(y == (new_z*J+C) % (J*L), "chart vertex")
                check((u-c*pow(16, -t, Q)*p+Q*fp*pow(16, N-t, p)) % J == 0,
                      "primary transport")
                err = (y*D-x*J*L) % (D*J*L)
                check(min(err, D*J*L-err) < D*J, "common phase error")
                for M in BINS:
                    i, j = M*u//J, M*v//L
                    counts[M][i*M+j] += 1
                    check(j == M*((y-u*L) % (J*L))//(J*L), "complement bin")
            for M in BINS:
                a1 = [n*M*D for n in counts[M]]
                check(sum(a1) == sum(refs[M]) == B*M*D, "mass")
                for label, ref in (("tv", refs[M]), ("floor_tv", floors[M])):
                    gap = sum(abs(u-v) for u,v in zip(a1, ref))
                    check(gap <= 2*B*M*D, "TV range")
                    totals[M, label] += gap
        for M in BINS:
            scale = 2*B*M*D
            tv = F(totals[M, "tv"], scale*len(bank))
            floor_tv = F(totals[M, "floor_tv"], scale*len(bank))
            change = F(sum(abs(x-y) for x,y in zip(refs[M], floors[M])), scale)
            check(abs(tv-floor_tv) <= change <= tv+floor_tv, "averaged triangle")
            row["results"].append({"tape": name, "M": M, "mean_tv": str(tv),
                                   "mean_floor_tv": str(floor_tv),
                                   "reference_tv_change": str(change),
                                   "mean_tv_millionths_floor": int(10**6*tv)})
    return row


if __name__ == "__main__":
    calibrate()
    rows = [run(B) for B in (32, 109, 271)]
    print(json.dumps({"shells": rows, "checks": checks,
                      "scope": "Rational proxy and a shared changed-seed lock. "
                               "TV is taken separately for each chart before averaging."},
                     indent=2, sort_keys=True))

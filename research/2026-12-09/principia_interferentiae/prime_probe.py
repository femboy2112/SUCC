"""Run python prime_probe.py > prime_receipt.json with Python 3.10+.

Exact finite OR-02/03, CM-05 and NO-08 checks. Signed tapes are the CM
rational proxy, its changed-seed lock, a constant, and one conjugate prime.
No asymptotic assertion. The 157 shell is a holdout after 32,65,109.
"""
import json
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import factorial, isqrt, lcm, prod

S, H = 10**12, 10**15
PI = 3141592653589793
LANES = ((60, 1), (-30, 4), (-15, 5), (-15, 6))
checks = Counter()


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)
    checks[label] += 1


def calibrate():
    def atan(a, k):
        return sum(F((-1)**j, (2*j+1)*a**(2*j+1)) for j in range(k))

    # Machin's formula and alternating bounds for arctan(1/a).
    low = 16*atan(5, 12) - 4*atan(239, 5)
    high = 16*atan(5, 13) - 4*atan(239, 4)
    check(PI < H*low < H*high < PI + 1, "Machin bracket")
    check(F(8, 5)**22 / factorial(22) < F(1, H), "Taylor remainder")
    for r, z in enumerate(((S, 0), (0, S), (-S, 0), (0, -S))):
        check(root(r, 4) == z, "quarter turn")


DEN = factorial(21)*H**21
COEFF = [(-1)**(j//2)*S*(DEN//(factorial(j)*H**j)) for j in range(22)]


@lru_cache(maxsize=None)
def root(r, q):
    """Integer center for S*exp(2 pi i r/q), Euclidean error < 3.

    Exact quadrant reduction, angle truncated with error < 2/H, degree
    21 Taylor error < 1/H per coordinate, final floor error < 1/S.
    """
    turn, r = divmod(4*(r % q), q)
    x = (PI*r)//(2*q)
    u, v = 0, 0
    for j in range(20, -1, -2):
        u, v = u*x*x + COEFF[j], v*x*x + COEFF[j+1]
    u, v = u//DEN, (v*x)//DEN
    return ((u, v), (-v, u), (-u, -v), (v, -u))[turn]


def mul(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u


def conj(z):
    return z[0], -z[1]


def norm_interval(x, y, denominator):
    """Floor/ceiling for the true modulus in units of 1/S.

    Each product of two roots costs < 7/S. For mixed coefficients let
    w_p=1/(p-1), M=sum w_p < 1/2. Each local factor is 1+w_p*v_p
    or -w_p*v_p. Any product of true or rounded factors has norm
    <= exp((1+3/S)M) < 2. Telescoping gives error <= 6M/S < 3/S.
    Multiplying the product (or product minus one) by one further
    rounded phase costs at most 9/S more. We allow 13/S after averaging.
    """
    k = isqrt((x*x+y*y)*S*S)//denominator
    return max(0, k-13), k+14


def mean_product(a, b, scale=S):
    x = y = 0
    for u, v in zip(a, b, strict=True):
        s, t = mul(u, v)
        x += s
        y += t
    return norm_interval(x, y, len(a)*S*scale)


def source(B):
    N = 2*B+1
    R, D, pulses = F(0), 1, {}
    for n in range(1, N+1):
        g = sum(F(c, 8*n-8+j) for c, j in LANES)
        pulses[n] = g
        R = 16*R + g
        if n <= B:
            D = lcm(D, g.denominator)
    A, q = R.numerator, R.denominator
    Q, E = 1, q
    for p in (3, 5):
        while E % p == 0:
            Q, E = Q*p, E//p
    c, u = A*pow(E, -1, Q) % Q, A*pow(Q, -1, E) % E
    z, rem = divmod(A-c*E-u*Q, q)
    check(rem == 0 and q % 2 == 1, "CRT split")
    w = (z+c*pow(Q, -1, 16**B)) % 16**B
    for t in range(1, B+1):
        a = c*pow(16, -t, Q) % Q
        check((a*16**t+Q*w-(z*Q+c)) % (Q*16**t) == 0, "CM vertex")
    bank = {}
    for p in range(B+1, 8*B+1):
        if p <= 5 or p*p <= 8*N or q % p or D % p:
            continue
        if any(p % j == 0 for j in range(2, isqrt(p)+1)):
            continue
        order = next(j for j in range(1, p) if pow(16, j, p) == 1)
        if order**3 < B:
            continue
        birth = {1: (p+7)//8, 5: (p+3)//8}.get(p % 8, (p+1)//4)
        check(birth == min(n for n, g in pulses.items() if g.denominator % p == 0),
              "first birth")
        f = -pow(16, -N, p)*A*pow(q//p, -1, p) % p
        folded = 0
        for n, g in pulses.items():
            if g.denominator % p == 0:
                folded += pow(16, -n, p)*g.numerator*pow(g.denominator//p, -1, p)
        check(f != 0 and (f+folded) % p == 0, "forbidden charge")
        check((f-folded) % p != 0, "reversed charge rejected")
        check((A + 16**N*f*(q//p)) % p == 0, "prime removed")
        bank[p] = (f, order)
    return Q, c, z, bank


def factors(primes, vectors, B, mask=None):
    """Return exact numerators for the rounded product at scale D."""
    terms = [p-1 for p in primes]
    D = S**len(primes)*prod(terms)
    out = []
    for j in range(B):
        v = (1, 0)
        for i, p in enumerate(primes):
            x, y = vectors[p][j]
            if mask is None or (mask >> i) & 1:
                v = mul(v, (S*terms[i]+x, y))
            else:
                v = mul(v, (-x, -y))
        out.append(v)
    return out, D


def bounds(primes, mu_lo):
    """Lower bounds for the analytic RHS, scaled by S, using mu_lo.
    exp(x) >= 1+x+x^2/2. The square root is rounded down as well.
    """
    weights = [F(1, p-1) for p in primes]
    M, s2 = sum(weights), sum(w*w for w in weights)
    check(0 < M < F(1, 2), "roundoff budget")
    lin = F(isqrt(int(S*S*(s2 + F(mu_lo, S)*M*M))), S)
    full = (1+M+M*M/2)*(lin+s2)
    proper = (1+2*M+2*M*M)*(lin+s2/(1-max(weights)))
    return int(S*full), int(S*proper)


def experiment(B, Q, c, z, bank, d, h):
    ell = h*(16**d - 1)
    residues, vectors, resonant = {}, {}, []
    for p, (f, order) in bank.items():
        rs = [(ell*f*pow(16, n, p)) % p for n in range(B+1, 2*B+1)]
        if ell % p == 0:
            check(not any(rs) and (h % p == 0 or d % order == 0), "resonance")
            resonant.append(p)
        else:
            check(all(rs) and len(set(rs)) > 1, "active prime")
            residues[p] = rs
            vectors[p] = [root(r, p) for r in rs]
    P = sorted(vectors)
    pair = {}
    for p, r in combinations(P, 2):
        q = p*r
        # Independent CRT on the two forbidden seed coordinates.
        f = r*bank[p][0]-p*bank[r][0]
        phase = ell*f*pow(16, B+1, q) % q
        for x, y in zip(residues[p], residues[r], strict=True):
            check((r*x-p*y) % q == phase, "two-prime phase")
            phase = (16*phase) % q
        pair[p, r] = mean_product(vectors[p], map(conj, vectors[r]))
    mu_lo = max(a for a, b in pair.values())
    mu_hi = max(b for a, b in pair.values())
    check(mu_hi < S, "strict pair separation")
    twin = [conj(v) for v in vectors[P[0]]]
    lo, hi = mean_product(twin, vectors[P[0]])
    check(lo <= S <= hi and lo > mu_hi, "duplicated prime rejected")
    V, D = factors(P, vectors, B)
    leak = [(x-D, y) for x, y in V]
    limit, _ = bounds(P, mu_lo)
    tapes = {"conjugate_first": twin, "constant": [(S, 0)]*B}
    for name, a in (("CM", z*Q+c), ("lock", c)):
        tapes[name] = [root(ell*a, Q*16**t) for t in range(B, 0, -1)]
    scores = {}
    for name, tape in tapes.items():
        corrs = [mean_product(tape, vectors[p]) for p in P]
        energy = sum(b*b for a, b in corrs)
        check(energy <= S*(S+(len(P)-1)*mu_lo), "Bessel")
        leakage = mean_product(tape, leak, D)
        check(leakage[1] <= limit, "full leakage")
        scores[name] = {
            "mean": mean_product(tape, tapes["constant"]),
            "peak": [max(a for a, b in corrs), max(b for a, b in corrs)],
            "sum_squares_upper": (energy+S-1)//S,
            "leakage": leakage,
        }
    # Exhaust all proper mixed terms on an explicitly smaller experiment.
    K = P[:5]
    k_mu = max(pair[i, j][0] for i, j in combinations(K, 2))
    _, k_limit = bounds(K, k_mu)
    total = 0
    for mask in range((1 << len(K))-1):
        term, denom = factors(K, vectors, B, mask)
        total += mean_product(tapes["CM"], term, denom)[1]
    check(total <= k_limit, "proper absolute sum")
    return {"d": d, "h": h, "active": len(P), "resonant": resonant,
            "coherence": [mu_lo, mu_hi], "full_rhs_lower": limit, "scores": scores,
            "five_prime_bank": K, "proper_l1_upper": total, "proper_rhs_lower": k_limit}


def main():
    calibrate()
    rows = []
    for B in (32, 65, 109, 157):
        Q, c, z, bank = source(B)
        d0 = min(order for f, order in bank.values())
        runs = [experiment(B, Q, c, z, bank, d, h)
                for d, h in ((1, 1), (5, -3), (d0, 1))]
        check(bool(runs[-1]["resonant"]), "forced resonance")
        rows.append({"B": B, "primes": len(bank), "runs": runs})
    print(json.dumps({"scale": S, "checks": checks, "shells": rows,
                      "scope": "Finite rational CM proxy and controls only. "
                               "All modulus intervals and score bounds scaled by 10^12."},
                     sort_keys=True, indent=2))


if __name__ == "__main__":
    main()

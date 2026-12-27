"""Critical-depth exact transducer and return-collision receipts.

Standard library only. No external digits, no float proof certificates.
"""
from collections import Counter
from fractions import Fraction
from math import lcm
import json

POLES = ((7, 4), (4, -2), (3, -1), (2, -1))


def states(N, M):
    """Unreduced historical denominator and canonical carried numerator."""
    if M < 1 or N < 0:
        raise ValueError("positive modulus and nonnegative horizon required")
    L, S = 1, 0
    yield L, S
    for n in range(1, N + 1):
        denominators = [8*n-b for b, c in POLES]
        K = lcm(L, *denominators)
        S = (16*(K//L)*S + sum(c*(K//v) for v, (_, c) in
                               zip(denominators, POLES))) % (M*K)
        L = K
        yield L, S


def floors(N, M):
    return [S//L for L, S in states(N, M)]


def return_words(prefix, d, M, N):
    if d < 1 or M < 2 or (16**d-1) % M:
        raise ValueError("not a return conductor")
    if len(prefix) < N+d:
        raise ValueError("insufficient prefix horizon")
    return [(prefix[n+d]-prefix[n]) % M for n in range(N)]


def collision(values):
    cnt = Counter(values)
    N = sum(cnt.values())
    return Fraction(sum(v*v for v in cnt.values()), N*N)


def factor_prime_powers(M):
    factors = []
    p = 2
    while p*p <= M:
        if M % p == 0:
            q = 1
            while M % p == 0:
                q *= p
                M //= p
            factors.append(q)
        p = 3 if p == 2 else p+2
    if M > 1:
        factors.append(M)
    return factors


def filtration(values, factors):
    """Exact pair survival and nonnegative excess at each CRT refinement."""
    N = len(values)
    prior_mod, prior_c = 1, Fraction(1)
    out = []
    for q in factors:
        mod = prior_mod*q
        rows = Counter((v % prior_mod, v % q) for v in values)
        parents = Counter()
        for (r, b), k in rows.items():
            parents[r] += k
        c = Fraction(sum(k*k for k in rows.values()), N*N)
        # Sparse form of the full sum of squared child deviations.
        variance = Fraction(sum(k*k for k in rows.values()))-Fraction(
            sum(k*k for k in parents.values()), q)
        assert q*c-prior_c == q*variance/(N*N) >= 0
        eta = q*c/prior_c-1
        out.append({"q":q,"modulus":mod,"collision":str(c),
                    "conditional_excess":str(eta),
                    "conditional_survival":str(c/prior_c)})
        prior_mod, prior_c = mod, c
    return out


def receipt():
    # One modular chronological walk suffices for all observed return banks.
    N = 4096
    lengths = (1, 2, 3, 4, 5, 7)
    moduli = [(16**d-1) if d < 7 else (16**d-1)//15 for d in lengths]
    joint = lcm(*moduli)
    prefix = floors(N+max(lengths), joint)
    samples = []
    for d, M in zip(lengths, moduli):
        word = return_words(prefix,d,M,N)
        C = collision(word)
        counts = Counter(word)
        distinct = len(counts)
        P = factor_prime_powers(M)
        rows = filtration(word,P)
        # Include diagonal and distinguish off-diagonal diagnostic, which
        # can vanish in a sparse finite sample; neither proves an asymptotic.
        off = Fraction(sum(k*(k-1) for k in counts.values()),N*(N-1))
        samples.append({"d":d,"M":M,"prime_powers":P,
                        "distinct":distinct,"C":str(C),
                        "MC":str(M*C),"off_diagonal":str(off),
                        "diagonal_lower_MC":str(Fraction(M,N)),
                        "filtration":rows})
    return {"scope":"exact finite rational-prefix computations, diagonal pairs included; no normality claim",
            "N":N,"joint_modulus":str(joint),"rows":samples}


if __name__ == "__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))

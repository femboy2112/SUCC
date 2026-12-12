"""ST15-18 exact CRT checks and finite rational replica distributions."""
from fractions import Fraction as Q
from hashlib import sha256
from math import lcm
import json
from fold import pole
from boundary import marks, prime


def crt(n, h, circuit, extended):
    D = 7
    while h % D == 0:
        D *= 7
    limit = n//(4*D+1 if extended else 8)
    primes = rows = checks = 0
    for p in range(11, limit+1, 3):
        if not prime(p):
            continue
        primes += 1
        if extended:
            c = next(t for t in range(1, 3*D+1) if (8*t*p-1) % D == 0 and t % 3)
            i = next(t for t in range(D) if (4*p+1+8*p*t) % D == 0)
            k = (p-1)//2+i*p
            l = k+c*p
            assert (8*k+5) % D == (8*l+4) % D == 0
        else:
            assert D == 7
            c = 1
            S = {1, 2, 3, 6}
            k = next(t for i in range(7) if (t := (p-1)//2+i*p) % 7 in S
                     and (t+p) % 7 in S)
            l = k+p
        assert k < l < n and pow(16, l-k, p) == pow(16, c, p)
        witnesses = []
        for j in (k, l):
            rows += 1
            edges = {t.denominator for t in marks(j, circuit)}
            assert any(d % p == 0 for d in edges)
            assert any(d % D == 0 for d in edges)
            assert h*pow(16, n-j-1, D) % D
            for d in edges:
                r = h*pow(16, n-j-1, d) % d
                witnesses.append(min(r, d-r)*(16**c+2) >= p)
                checks += 1
        assert any(witnesses)
        assert (pow(16, l-k, D)-pow(16, c, D))*h % D != 0
    assert primes > 0
    return [n, h, circuit, extended, primes, rows, checks]


def polynomial(n, circuit):
    # Independent copies, omit the future cylinder as in ST15b.
    # Integer numerator pgf with shared positive denominator.
    coeff = [1]
    den = 1
    phase = variance = Q(0)
    for k in range(n):
        for g in marks(k, circuit):
            d = g.denominator
            x = pow(16, n-k-1, d)
            phase += Q(x, d)
            variance += Q(x*(d-x), d*d)
            coeff = [(d-x)*i+x*j for i, j in zip(coeff+[0], [0]+coeff)]
            den *= d
    assert sum(coeff) == den
    assert Q(sum(i*w for i, w in enumerate(coeff)), den) == phase
    assert Q(sum(i*i*w for i, w in enumerate(coeff)), den)-phase**2 == variance
    raw = sum(16**(n-k-1)*pole(k+1) for k in range(n))
    assert (phase-raw) % 1 == 0
    return [n, circuit, (phase % 1 * 16**5)//1, (variance*10**6)//1,
            sha256(str(coeff).encode()).hexdigest()]


def terminated():
    # Retain the first five rows and close to a dyadic by replacing just
    # one final marked slot, then setting later acceptance to zero.
    k = 4
    base = sum(pole(i+1)/16**(i+1) for i in range(k+1))
    target = Q((base*16**12)//1, 16**12)
    changed = list(marks(k, "gap"))
    changed[-1] += (target-base)*16**(k+1)
    assert 0 < changed[-1] < 1 and target != base
    for n in (12, 19, 57):
        ps = [16**(n-j-1)*g % 1 for j in range(k+1)
              for g in (marks(j, "gap") if j < k else changed)]
        assert sum(ps) % 1 == 0 and sum(p*(1-p) for p in ps) > 0
    # This finite hostile control tests the lattice identity only.
    return str(target)


if __name__ == "__main__":
    for c in ("adjacent", "gap"):
        ds = {v.denominator for k in range(64) for v in marks(k, c)}
        bad = lcm(*ds)
        assert bad % 7 == 0 and all(bad % d == 0 for d in ds)
    print(json.dumps(dict(
        crt=[crt(n, h, c, ext) for c in ("adjacent", "gap")
             for n, h, ext in ((1024, 1, False), (4096, 11*17, False),
                               (10007, -15, False), (4096, 1, True),
                               (50000, 7, True), (50000, 49, True))],
        finite_laws=[polynomial(n, c) for c in ("adjacent", "gap")
                     for n in (1, 3, 7, 12, 18)],
        zero_residue_mutations=2, terminating_control=terminated()),
        indent=2, sort_keys=True))

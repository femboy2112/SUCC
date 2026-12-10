"""Exact arithmetic and outward-rounded optical bounds. Standard library only."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from math import lcm
import json

checks = Counter()


def check(label, value):
    if not value:
        raise AssertionError(label)
    checks[label] += 1


def force(n):
    return (15*(120*n*n-89*n+16),
            (2*n-1)*(4*n-1)*(8*n-7)*(8*n-3))


def lanes(n):
    return sum(F(c, 8*n-i) for c, i in zip([60, -30, -15, -15], [7, 4, 3, 2]))


def local(n, k):
    mod = 16**k
    value = 0
    for t in reversed(range(k)):
        a, q = force(n-t)
        value = (16*value+a*pow(q, -1, mod)) % mod
    return value


def source(size, k):
    """Carry R_n only modulo M times its running odd denominator."""
    M = 16**k
    D, A, exact = 1, 0, F(0)
    data, seams = [], []
    for n in range(1, size+1):
        a, q = force(n)
        Q = lcm(q, D)
        A = (16*A*(Q//D)+a*(Q//q)) % (Q*M)
        D = Q
        f = A*pow(D, -1, M) % M
        m = (2*A+D)//(2*D)
        z = A-m*D
        w = z*pow(D, -1, M) % M
        check("center and split", -D < 2*z < D and (f-w-m) % M == 0)
        check("clock congruence", n < k or f == local(n, k))
        check("Möbius low digit", f % 16 == n*pow(5*(2*n+1), -1, 16) % 16)
        if n <= 513:
            g = lanes(n)
            check("original lanes", g == F(a, q) and g > 0)
            exact = 16*exact+g
            check("direct rational", (exact - F(A, D)) % M == 0)
        if (D-2*z)*(8*n+1)*(8*n+2) <= 30*D:
            seams.append(n)
        data.append((f, w))
    # Independent terminal replay from the four literal rational lanes.
    for n in [1, 16, 513, 1021, 4093, size]:
        q = D*M
        x = sum(pow(16, n-j, q)*r.numerator*(D//r.denominator)
                for j in range(1, n+1) for r in [lanes(j)]) % q
        f, w = data[n-1]
        check("unrolled marked endpoints", x*pow(D, -1, M) % M == f
              and ((2*x+D)//(2*D)) % M == (f-w) % M)
    return data, seams, D.bit_length()


def walsh(r, i):
    return -1 if (r & i).bit_count() % 2 else 1


class Table:
    """Streaming Frobenius norm of n*counts - row_totals outer col_totals."""
    def __init__(self, M):
        self.M = M
        self.rows, self.cols = defaultdict(Counter), defaultdict(Counter)
        self.c, self.d = Counter(), Counter()
        self.n = self.t = self.u = self.v = self.z = 0

    def add(self, i, j):
        c, d, a = self.c[i], self.d[j], self.rows[i][j]
        self.z += (sum(x*self.d[y] for y, x in self.rows[i].items())
                   + sum(x*self.c[y] for y, x in self.cols[j].items())
                   + a+(c+1)*(d+1))
        self.t += 2*a+1
        self.u += 2*c+1
        self.v += 2*d+1
        self.rows[i][j] += 1
        self.cols[j][i] += 1
        self.c[i] += 1
        self.d[j] += 1
        self.n += 1

    def norm2(self):
        n = self.n
        return n*n*self.t-2*n*self.z+self.u*self.v

    def score(self):
        return F(self.M**2*self.norm2(), self.n**4*(self.M-1)**2)

    def slow(self):
        return sum((self.n*row[j]-self.c[i]*self.d[j])**2
                   for i, row in self.rows.items() for j in self.d)

    def spectral(self):
        # Direct signed products from cell counts, no Frobenius formula.
        M, n = self.M, self.n
        val = 0
        for r in range(1, M):
            for s in range(1, M):
                a = sum(v*walsh(r, i) for i, v in self.c.items())
                b = sum(v*walsh(s, j) for j, v in self.d.items())
                ab = sum(v*walsh(r, i)*walsh(s, j)
                         for i, row in self.rows.items() for j, v in row.items())
                val += (ab*n-a*b)**2
        return F(val, n**4*(M-1)**2)


def controls():
    for k in (1, 2, 3):
        M = 16**k
        check("permutation", len({local(n, k) for n in range(M)}) == M)
        for n in range(48):
            check("clock restriction", local(n, k+1) % M == local(n, k))
    for M in (2, 4, 16):
        lock, product, shifted = Table(M), Table(M), Table(M)
        for i in range(M):
            for j in range(M):
                lock.add(i, i)
                product.add(i, j)
                shifted.add(i, (i+1) % M)
        check("marginals blind", lock.c == product.c and lock.d == product.d)
        check("independence", product.score() == product.spectral() == 0)
        check("lock vs translated lock", lock.score() == shifted.spectral() == F(1, M-1))
        check("sign mutation", walsh(1, 0) != walsh(1, 1))
    # True shift by one changes this signed Walsh covariance from +1 to -1.
    for t, expected in ((lock, 1), (shifted, -1)):
        check("equal power opposite sign",
              sum(v*walsh(1, i)*walsh(1, j) for i, row in t.rows.items()
                  for j, v in row.items()) == expected*t.n)
    # Capacity at k=2. Every phase sees each two-digit word across rows.
    A = [v for a in range(256) for _ in range(128) for v in divmod(a, 16)]
    for j in range(256):
        check("row seam", len({16*A[i-1]+A[i] for i in range(j, len(A), 256)}) == 256)
    # Hostile sign of the tiny completion near a half seam.
    x = F(1, 2)-F(1, 4096)
    check("rounding mutation", int(x+F(1, 2)) != int(x+F(1, 2)+F(1, 2048)))


def run():
    controls()
    size = 8191
    data, seams, bits = source(size, 3)
    tables = {1: Table(16), 2: Table(256)}
    locks = {1: Table(16), 2: Table(256)}
    outside = Counter()
    raw, kicks = [], []
    scale = 2**72
    for n, (f, w) in enumerate(data, 1):
        for k, t in tables.items():
            i, j = f % t.M, w % t.M
            t.add(i, j)
            locks[k].add(i, i)
            if n in (16, 127, 256, 513, 1021, 4093, 8191):
                check("direct score", t.norm2() == t.slow())
                if k == 1:
                    check("Walsh enumeration", t.score() == t.spectral())
        kmax = 1 if n < 256 else 2
        if n in (127, 256, 513, 1021, 2048, 4093, 4096, 8191):
            raw.append(dict(n=n, selected=[str(t.score()) for t in tables.values()],
                            locked=[str(t.score()) for t in locks.values()]))
        L = 1 << (n.bit_length()-1)
        for name, bank in (("selected", tables), ("locked", locks)):
            S = sum(bank[k].score()/2**k for k in range(1, kmax+1))
            check("pulse score range", 0 <= S <= 1)
            p = L*S/(64*n*n)
            outside[name] += int(p*scale)
            if n == 2*L-1:
                lo = F(outside[name], scale)
                hi = F(outside[name]+L, scale)
                check("small gain kick interval", 0 <= lo <= hi < F(1, 4))
                kicks.append(dict(start=L, rail=name, mass_lo=str(lo), mass_hi=str(hi),
                                  kick_lo=str((1-hi)*lo), kick_hi=str(hi)))
                outside[name] = 0
        if n == 2*L-1 and L >= 64:
            check("selected upper below lock lower",
                  F(kicks[-2]["kick_hi"]) < F(kicks[-1]["kick_lo"]))
    return dict(scope="Exact rational prefix tests and enclosing optical inequalities, no asymptotic inference",
                checks=checks, last=size, common_denominator_bits=bits, possible_half_seams=seams,
                digest_of_f_w_mod4096=sha256(json.dumps(data).encode()).hexdigest(),
                ordered_depths=[1, 2], prefix_scores=raw, dyadic_bounds=kicks)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))

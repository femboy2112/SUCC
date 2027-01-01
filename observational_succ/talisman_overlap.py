"""Exact BBP overlap charts and complementary collision charges.

Scope: finite verification of OPERATION TALISMAN's paper identities.
No ensemble replacement, analytic normality test, or proof of decay.
"""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod

from observational_succ.duck_bbp import forcing


def signed_taps(n: int) -> tuple[F, ...]:
    if n < 1:
        raise ValueError("positive source clock required")
    return F(4, 8*n-7), F(-2, 8*n-4), F(-1, 8*n-3), F(-1, 8*n-2)


def prime(p: int) -> bool:
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))


@dataclass(frozen=True)
class Port:
    p: int
    first: int
    last: int
    order: int

    @classmethod
    def make(cls, p: int) -> "Port":
        if p < 17 or p % 8 != 1 or not prime(p):
            raise ValueError("prime p = 8u+1 required")
        u = (p-1)//8
        value, order = 16 % p, 1
        while value != 1:
            value = 16*value % p
            order += 1
        assert u % order == 0
        return cls(p, u+1, 4*u, order)

    def contains(self, n: int) -> bool:
        return self.first <= n <= self.last

    def primary(self, n: int) -> F:
        """Unwrapped authentic contribution; never resample a residue."""
        if not self.contains(n):
            raise ValueError("outside first-port window")
        return F(4*16**(n-self.first), self.p)

    def label(self, n: int) -> int:
        if not self.contains(n):
            raise ValueError("outside first-port window")
        return 4*pow(16, n-self.first, self.p) % self.p

    def certified_good(self) -> bool:
        # Sufficient, not equivalent, to order > sqrt(p)/log(p):
        # log(p) >= (bit_length(p)-1) log(2) > (bit_length(p)-1)/2.
        return (self.order*(self.p.bit_length()-1))**2 > 4*self.p


def certified_bank(X: int) -> tuple[int, ...]:
    """Finite conservative selector, NOT the asymptotic full good-prime bank."""
    if X < 17:
        raise ValueError("X >= 17 required")
    return tuple(p for p in range(X, 5*X//4+1)
                 if p % 8 == 1 and prime(p) and Port.make(p).certified_good())


def aperture(X: int) -> int:
    """16**floor((2/5)*log_16(X)), exact integer comparisons."""
    if X < 1:
        raise ValueError("positive scale")
    M = 1
    while (16*M)**5 <= X**2:
        M *= 16
    return M


@dataclass(frozen=True)
class Row:
    clock: int
    scaled: int            # D*U_n, unwrapped
    winding: int
    quotient: int          # floor(scaled/Q), unwrapped
    cell_quotient: int     # quotient mod L
    residue: int           # scaled mod Q

    def phase(self, D: int) -> F:
        return F(self.scaled % D, D)


@dataclass(frozen=True)
class Overlap:
    ports: tuple[Port, ...]
    start: int
    end: int
    D: int
    Q: int
    L: int
    taps: tuple[tuple[F, ...], ...]
    scaled: tuple[int, ...]  # exact original-zero history through end

    @classmethod
    def replay(cls, primes: tuple[int, ...]) -> "Overlap":
        if not primes or len(set(primes)) != len(primes):
            raise ValueError("nonempty distinct prime bank required")
        ports = tuple(Port.make(p) for p in sorted(primes))
        start, end = max(p.first for p in ports), min(p.last for p in ports)
        if start > end:
            raise ValueError("no common chronological overlap")
        taps = ((),) + tuple(signed_taps(n) for n in range(1, end+1))
        forces = tuple(sum(t, F(0)) for t in taps)
        assert all(forces[n] == forcing(n) for n in range(1, end+1))
        D = lcm(*(r.denominator for r in forces))
        Q = prod(p.p for p in ports)
        assert D % Q == 0 and gcd(D//Q, Q) == 1
        history = [0]
        for r in forces[1:]:
            increment = D*r
            assert increment.denominator == 1
            history.append(16*history[-1]+int(increment))
        return cls(ports, start, end, D, Q, D//Q, taps, tuple(history))

    @property
    def N(self) -> int:
        return self.end-self.start+1

    def row(self, n: int) -> Row:
        if not self.start <= n <= self.end:
            raise ValueError("outside overlap")
        z, b = divmod(self.scaled[n], self.Q)
        w, c = divmod(z, self.L)
        return Row(n, self.scaled[n], w, z, c, b)

    def force(self, n: int) -> F:
        return sum(self.taps[n], F(0))

    def overflow(self, n: int) -> int:
        return 16*self.row(n).residue//self.Q

    def complement_force(self, n: int) -> int:
        """L*r(n+1), valid only when both endpoints in overlap."""
        if not self.start <= n < self.end:
            raise ValueError("no paid successor in overlap")
        f = self.L*self.force(n+1)
        assert f.denominator == 1
        return int(f)

    def frame(self, n: int, subset: tuple[int, ...]) -> tuple[F, F]:
        """Full rational primary and complement, with signed winding."""
        if len(set(subset)) != len(subset) or not set(subset) <= {p.p for p in self.ports}:
            raise ValueError("invalid frame subset")
        source = F(self.row(n).scaled, self.D)
        a = sum((p.primary(n) for p in self.ports if p.p in subset), F(0))
        return a, source-a

    def pair(self, n: int, m: int) -> tuple[int, int, int]:
        """Nonnegative wrapped gap R modulo D and mixed quotient, residue."""
        if not self.start <= n < m <= self.end:
            raise ValueError("ordered distinct overlap clocks")
        R = (self.scaled[m]-self.scaled[n]) % self.D
        s, b = divmod(R, self.Q)
        return R, s, b

    def pair_from_carry(self, n: int, m: int) -> tuple[int, int, int]:
        """Independent forward chronological formula, no endpoint subtraction."""
        if not self.start <= n < m <= self.end:
            raise ValueError("ordered distinct overlap clocks")
        row = self.row(n)
        h = m-n
        high, low = divmod((16**h-1)*row.residue, self.Q)
        f = sum(16**(m-i-1)*self.complement_force(i) for i in range(n, m))
        s = ((16**h-1)*row.cell_quotient+high+f) % self.L
        return self.Q*s+low, s, low

    def quotient_return_horizon(self, h: int) -> int:
        """Paid lag-repulsion horizon (0 means hypotheses do not certify one)."""
        if not 1 <= h < self.N or self.start < 2:
            raise ValueError("nonempty lag in late overlap")
        lower = F(15*h, 32*(self.end+1)**3)
        upper = F(15*h, 4*self.start**3)+F(15, self.L)
        if lower <= F(15, self.L):
            return 0
        k = 0
        while upper*16**(k+1) <= 1:
            k += 1
        return k

    def shifted_quotient(self, n: int, c: int) -> tuple[int, ...]:
        """Wrong-entry control: same subsequent literal force and bank, not U_0=0."""
        if not self.start <= n <= self.end or not 0 <= c < self.L:
            raise ValueError("invalid comparison anchor")
        out = [c]
        for j in range(n, self.end):
            out.append((16*out[-1]+self.overflow(j)+self.complement_force(j)) % self.L)
        return tuple(out)

    def locked_control(self) -> tuple[tuple[int, ...], tuple[F, ...]]:
        """Altered complement anchor AND force; all bank residues remain authentic.

        Returns full scaled unwrapped states and the subsequent positive force.
        Never a BBP normality counterexample.
        """
        if self.L < 3:
            raise ValueError("comparison needs L >= 3")
        entry = self.row(self.start)
        z = self.L*entry.winding+self.L-2
        out = [self.Q*z+entry.residue]
        forces = []
        for n in range(self.start, self.end):
            k = self.overflow(n)
            f = 30-k
            forces.append(F(f, self.L))
            z = 16*z+f+k
            out.append(self.Q*z+self.row(n+1).residue)
        return tuple(out), tuple(forces)


@dataclass(frozen=True)
class Charge:
    clocks: tuple[int, ...]
    bins: tuple[int, ...]
    multiplicity: tuple[int, ...]
    missing: tuple[int, ...]  # weighted count of same-bin, same-port pairs per start
    weights: tuple[int, ...]
    M: int

    def degree(self, i: int) -> F:
        return F(self.M*self.multiplicity[i], len(self.clocks))

    def charged(self, i: int) -> F:
        W = sum(self.weights)
        return F(self.M*(W*self.multiplicity[i]-self.missing[i]), W*len(self.clocks))

    def collision(self) -> F:
        return F(self.M*sum(self.multiplicity), len(self.clocks)**2)


def charge(overlap: Overlap, M: int, *, weights: tuple[int, ...] | None = None,
           scaled: tuple[int, ...] | None = None) -> Charge:
    """Actual same-cell counts, retaining all pair labels (diagonal included).

    Integer weights give exact arithmetic. The proof also permits positive
    real weights, e.g. log(p). A comparison scaled tape is explicitly marked
    by the caller; its residues must agree with the actual bank.
    """
    if M < 1:
        raise ValueError("positive aperture")
    clocks = tuple(range(overlap.start, overlap.end+1))
    states = tuple(overlap.scaled[n] for n in clocks) if scaled is None else scaled
    if len(states) != len(clocks) or any(
        (v-overlap.scaled[n]) % overlap.Q for v, n in zip(states, clocks)
    ):
        raise ValueError("comparison changed bank or clock count")
    w = (1,)*len(overlap.ports) if weights is None else weights
    if len(w) != len(overlap.ports) or any(type(x) is not int or x <= 0 for x in w):
        raise ValueError("positive integer port weights required")
    bins = tuple(M*(v % overlap.D)//overlap.D for v in states)
    totals = Counter(bins)
    missing = [0]*len(clocks)
    for p, weight in zip(overlap.ports, w):
        # Since every primary label is nonzero and evolves by 16,
        # label equality is exactly equality of n modulo order.
        fibers = Counter((j, n % p.order) for j, n in zip(bins, clocks))
        for i, (j, n) in enumerate(zip(bins, clocks)):
            missing[i] += weight*fibers[j, n % p.order]
    return Charge(clocks, bins, tuple(totals[j] for j in bins), tuple(missing), w, M)

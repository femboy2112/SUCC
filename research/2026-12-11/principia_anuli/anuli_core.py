"""PRINCIPIA ANULI — exact arithmetic core (stdlib only).

Conventions: shortened Collatz map T(x) = x/2 or (3x+1)/2; journal bit
b_j(x) = T^j(x) mod 2; journal integer Q_n(x) = sum_j b_j(x) 2^j (CN-01's pure
binary signal).  x -> Q_n(x) is the classical parity bijection of Z/2^n.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import product


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def journal(x: int, n: int) -> int:
    q = 0
    for j in range(n):
        q |= (x & 1) << j
        x = T(x)
    return q


# ---------------------------------------------------------------- portrait / coherence spectrum
def portrait_tables(J: int):
    """Y[j][r] = T^j(r) for 0 <= r < 2^j, built level by level from
    T^j(r + 2^j t) = T^j(r) + 3^{s_j(r)} t.  Returns the list of Y tables."""
    Y, S = [0], [0]
    out = [Y]
    for j in range(J):
        Y2, S2 = [0] * (2 << j), [0] * (2 << j)
        for t in (0, 1):
            off = t << j
            for r in range(1 << j):
                y = Y[r] + (3 ** S[r] if t else 0)
                Y2[r + off] = T(y)
                S2[r + off] = S[r] + (y & 1)
        Y, S = Y2, S2
        out.append(Y)
    return out


def bias_sum(Yj) -> int:
    """A_j = sum_{r<2^j} (-1)^{T^j(r)} = 2^j * eps_j."""
    return sum(1 - 2 * (y & 1) for y in Yj)


def class_sums(Yj, mod: int):
    out = [0] * mod
    for r, y in enumerate(Yj):
        out[r % mod] += 1 - 2 * (y & 1)
    return out


def ternary_recursion_rhs(Aj_i, Aj_i1, j: int, i: int):
    """RHS of AN-04:  A_{j+1}(c; 3^i) = A_j(c/2; 3^i) + sum_{t<3} (-1)^t A_j((3c+1)/2 - 2^j t; 3^{i+1})."""
    m, m1 = 3**i, 3 ** (i + 1)
    inv2, inv2_1 = pow(2, -1, m) if m > 1 else 0, pow(2, -1, m1)
    out = []
    for c in range(m):
        val = Aj_i[(c * inv2) % m]
        base = ((3 * c + 1) * inv2_1) % m1
        for t in range(3):
            val += (-1) ** t * Aj_i1[(base - (t << j)) % m1]
        out.append(val)
    return out


# ---------------------------------------------------------------- Weyl / EPR algebra (exact, monomial vectors)
def weyl_on_basis(a: int, b: int, x: int, d: int):
    """X^a Z^b |x> = w^{b x} |x+a>; returns (new index, phase exponent mod d)."""
    return (x + a) % d, (b * x) % d


def bell_overlap_terms(a, b, c, e, d):
    """<Phi+_{ab} | Phi-_{ce}> * d as a list of phase exponents (mod d), where
    Phi+_{ab} = (X^a Z^b (x) 1) sum_x |x>|x>  and  Phi-_{ce} = (X^c Z^e (x) 1) sum_y |y>|-y>.
    Nonzero terms need x = -y and -y + a = y + c, i.e. 2y = a - c (mod d); the phase is w^{(e+b) y}."""
    return [((e + b) * y) % d for y in range(d) if (2 * y - (a - c)) % d == 0]


def common_weyl_elements(d: int):
    """Pairs (i,j) with (Z(x)Z^-1)^i (X(x)X)^j proportional to an element of <Z(x)Z, X(x)X^-1>."""
    return [(i, j) for i in range(d) for j in range(d) if (2 * i) % d == 0 and (2 * j) % d == 0]


# ---------------------------------------------------------------- digits of pi (exact integer Machin)
def pi_digits(n: int, base: int = 10) -> list[int]:
    """First n fractional base-`base` digits of pi, by Machin's formula in integer
    arithmetic with guard digits."""
    guard = 12
    scale = base ** (n + guard)

    def arctan_inv(q: int) -> int:
        total, term, k, q2 = 0, scale // q, 0, q * q
        while term:
            total += term // (2 * k + 1) if k % 2 == 0 else -(term // (2 * k + 1))
            term //= q2
            k += 1
        return total

    pi_scaled = 16 * arctan_inv(5) - 4 * arctan_inv(239)
    frac = pi_scaled - 3 * scale
    frac //= base**guard
    digs = []
    for _ in range(n):
        frac, r = divmod(frac, base)
        digs.append(r)
    return digs[::-1]


def longest_early_repeat(seq):
    """Largest m such that some length-m window occurs at two different starts,
    with (m, first start i, second start j)."""
    best = (0, 0, 0)
    m = 1
    while True:
        seen, hit = {}, None
        for j in range(len(seq) - m + 1):
            w = tuple(seq[j : j + m])
            if w in seen:
                hit = (m, seen[w], j)
                break
            seen[w] = j
        if hit is None:
            return best
        best = hit
        m += 1


# ---------------------------------------------------------------- dyadic past/future product test
def block_product_defect(seq, L: int, cyclic: bool = True):
    """Exact test of 'past L-block independent of next L-block' for the empirical
    (cyclic) law of a finite word: returns (number of (u,v) cells where
    N(u,v) * total != N(u) * N(v), total)."""
    n = len(seq)
    if type(L) is not int or L < 1 or not n or (not cyclic and n < 2 * L):
        raise ValueError("positive block length and at least one complete sample required")
    # The final start needs 2L-1 extra symbols, possibly several whole periods.
    ext = list(seq) * (1 + (2 * L + n - 2) // n) if cyclic else list(seq)
    total = n if cyclic else n - 2 * L + 1
    joint, left, right = {}, {}, {}
    for i in range(total):
        u, v = tuple(ext[i : i + L]), tuple(ext[i + L : i + 2 * L])
        joint[(u, v)] = joint.get((u, v), 0) + 1
        left[u] = left.get(u, 0) + 1
        right[v] = right.get(v, 0) + 1
    bad = 0
    for u in left:
        for v in right:
            if joint.get((u, v), 0) * total != left[u] * right[v]:
                bad += 1
    return bad, total


def de_bruijn(k: int, n: int):
    a = [0] * (k * n)
    seq = []

    def db(t, p):
        if t > n:
            if n % p == 0:
                seq.extend(a[1 : p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, k):
                a[t] = j
                db(t + 1, t)

    db(1, 1)
    return seq

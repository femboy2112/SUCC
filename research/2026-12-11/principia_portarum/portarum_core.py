"""PRINCIPIA PORTARUM — exact arithmetic core (stdlib only).

The fellowship instruction set of SPECULI SP-01 as a two-register counter
machine with an output port, its analytic mirror on monomials z^m w^n, radix
rails, BBP closed rails, and finite-window predictors.
"""
from __future__ import annotations

from fractions import Fraction
from math import gcd


# ---------------------------------------------------------------- counter machine and its mirror
# program: dict label -> instruction
#   ("inc", reg, nxt) | ("dec", reg, nxt_pos, nxt_zero) | ("emit", digit, nxt) | ("halt",)
def step(prog, state):
    lab, m, n = state
    ins = prog[lab]
    if ins[0] == "inc":
        return (ins[2], m + (ins[1] == 0), n + (ins[1] == 1)), None
    if ins[0] == "dec":
        v = m if ins[1] == 0 else n
        if v == 0:
            return (ins[3], m, n), None
        return (ins[2], m - (ins[1] == 0), n - (ins[1] == 1)), None
    if ins[0] == "emit":
        return (ins[2], m, n), ins[1]
    return state, None                                   # halt: fixed point


def run(prog, state, steps):
    out = []
    for _ in range(steps):
        state, o = step(prog, state)
        if o is not None:
            out.append(o)
    return state, out


def mirror_step(prog, psi):
    """psi: dict (label, m, n) -> Fraction, i.e. the vector of generating functions
    sum psi[l,m,n] |l> z^m w^n.  One application of the analytic operator L:
    inc = multiplication by z (or w); dec = divided difference (f - f(0))/z on the
    positive part and evaluation f(0) on the boundary part; emit/halt = relabelling."""
    new = {}

    def add(key, c):
        new[key] = new.get(key, 0) + c

    for (lab, m, n), c in psi.items():
        ins = prog[lab]
        if ins[0] == "inc":
            add((ins[2], m + (ins[1] == 0), n + (ins[1] == 1)), c)          # times z or w
        elif ins[0] == "dec":
            e = m if ins[1] == 0 else n
            if e == 0:
                add((ins[3], m, n), c)                                      # f(0): boundary projector P_0
            else:
                add((ins[2], m - (ins[1] == 0), n - (ins[1] == 1)), c)      # (f - f(0))/z
        elif ins[0] == "emit":
            add((ins[2], m, n), c)
        else:
            add((lab, m, n), c)
    return {k: v for k, v in new.items() if v != 0}


ADDER = {0: ("dec", 1, 1, 2), 1: ("inc", 0, 0), 2: ("halt",)}                      # m <- m + n
DOUBLER = {0: ("dec", 0, 1, 3), 1: ("inc", 1, 2), 2: ("inc", 1, 0), 3: ("halt",)}  # n <- n + 2m
PARITY = {0: ("dec", 0, 1, 2), 1: ("dec", 0, 0, 3), 2: ("emit", 0, 4), 3: ("emit", 1, 4), 4: ("halt",)}
RING = {0: ("emit", 0, 0)}                                                          # emits 000... forever
# emits 1 at times of the form 1 + 2 + ... + k and 0 otherwise (aperiodic, not normal)
TRIANGLE = {0: ("emit", 1, 1), 1: ("inc", 0, 2), 2: ("dec", 0, 3, 5), 3: ("inc", 1, 4), 4: ("emit", 0, 2),
            5: ("dec", 1, 6, 0), 6: ("inc", 0, 5)}


# ---------------------------------------------------------------- radix rails (Wold decomposition on Fourier indices)
def rail_coordinates(h: int, b: int):
    """Nonzero frequency h = b^k r with b not dividing r: returns (r, k)."""
    if type(h) is not int or h == 0 or type(b) is not int or b < 2:
        raise ValueError("nonzero integer frequency and integer radix >= 2 required")
    k = 0
    while h % b == 0:
        h //= b
        k += 1
    return h, k


def koopman(h: int, b: int) -> int:                      # U_b e_h = e_{b h}
    return b * h


def koopman_adjoint(h: int, b: int):                     # U_b^* e_h = e_{h/b} or 0
    return h // b if h % b == 0 else None


# ---------------------------------------------------------------- closed rails and BBP
def mult_order(b: int, q: int) -> int:
    if type(b) is not int or type(q) is not int or q <= 1 or gcd(b, q) != 1:
        raise ValueError("expected a unit modulo an integer greater than one")
    o, x = 1, b % q
    while x != 1:
        x = x * b % q
        o += 1
    return o


def joint_orbit_size(b: int, moduli) -> int:
    seen = set()
    state = tuple(1 % q for q in moduli)
    while state not in seen:
        seen.add(state)
        state = tuple(s * b % q for s, q in zip(state, moduli))
    return len(seen)


def bbp_fraction(n: int, tail: int = 14) -> Fraction:
    """{16^n pi} from the Bailey-Borwein-Plouffe identity, head terms reduced on
    their closed rails 16^(n-k) mod (8k+j); the tail k > n is truncated after
    `tail` terms (error < 16^-tail)."""
    total = Fraction(0)
    for coeff, j in ((4, 1), (-2, 4), (-1, 5), (-1, 6)):
        s = Fraction(0)
        for k in range(n + 1):
            q = 8 * k + j
            s += Fraction(pow(16, n - k, q), q)
        for k in range(n + 1, n + 1 + tail):
            s += Fraction(1, 16 ** (k - n) * (8 * k + j))
        total += coeff * s
    return total - (total.numerator // total.denominator)


def pi_hex_digits(n: int):
    guard = 12
    scale = 16 ** (n + guard)

    def arctan_inv(q):
        total, term, k, q2 = 0, scale // q, 0, q * q
        while term:
            total += term // (2 * k + 1) if k % 2 == 0 else -(term // (2 * k + 1))
            term //= q2
            k += 1
        return total

    frac = (16 * arctan_inv(5) - 4 * arctan_inv(239) - 3 * scale) // 16**guard
    digs = []
    for _ in range(n):
        frac, r = divmod(frac, 16)
        digs.append(r)
    return digs[::-1]


# ---------------------------------------------------------------- finite-window predictors
def best_window_success(seq, L: int, cyclic: bool = True) -> Fraction:
    """Success frequency of the best deterministic predictor of the next digit from
    the last L digits, on the empirical (cyclic) law of a finite tape:
    sum_v max_j N(v, j) / total."""
    n = len(seq)
    if type(L) is not int or L < 0 or not n or (not cyclic and L >= n):
        raise ValueError("nonnegative aperture and at least one prediction required")
    ext = list(seq) * (1 + (L + n - 1) // n) if cyclic else list(seq)
    total = n if cyclic else n - L
    counts = {}
    for i in range(total):
        v, j = tuple(ext[i : i + L]), ext[i + L]
        counts.setdefault(v, {})
        counts[v][j] = counts[v].get(j, 0) + 1
    return Fraction(sum(max(d.values()) for d in counts.values()), total)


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


def collatz_T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


# ---------------------------------------------------------------- superposition of the first K BBP rails
def bbp_term(k: int) -> Fraction:
    return Fraction(4, 8 * k + 1) - Fraction(2, 8 * k + 4) - Fraction(1, 8 * k + 5) - Fraction(1, 8 * k + 6)


def rail_superposition_discrepancy(K: int):
    """The head sum  y_n = { sum_{k=1..K} sum_j c_j (16^(n-k) mod (8k+j)) / (8k+j) }  is periodic in n.
    Returns (period P, exact star discrepancy of its P values over one period)."""
    terms = [(co, 8 * k + j, k) for k in range(1, K + 1) for co, j in ((4, 1), (-2, 4), (-1, 5), (-1, 6))]
    P, Dn = 1, 1
    for _, q, _ in terms:
        o = q
        while o % 2 == 0:
            o //= 2
        if o > 1:
            oo = mult_order(16, o)
            P = P * oo // gcd(P, oo)
        Dn = Dn * q // gcd(Dn, q)
    base = K + 2                         # exponents >= 2: even conductors are already periodic
    vals = sorted(sum(co * pow(16, n - k, q) * (Dn // q) for co, q, k in terms) % Dn for n in range(base, base + P))
    assert vals == sorted(sum(co * pow(16, n - k, q) * (Dn // q) for co, q, k in terms) % Dn
                          for n in range(base + P, base + 2 * P)), "period"
    N = len(vals)
    D = Fraction(0)
    for i, v in enumerate(vals):
        x = Fraction(v, Dn)
        D = max(D, abs(Fraction(i + 1, N) - x), abs(Fraction(i, N) - x))
    return P, D

"""Exact ternary spline / marked carry calculus; no selected-orbit law."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import importlib.util

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("ternariae_parent",
    HERE.parent / "principia_convolutionis_causalis" / "convolution.py")
CC = importlib.util.module_from_spec(spec)
spec.loader.exec_module(CC)


def conv(a, b):
    out = Counter()
    for i, x in a.items():
        for j, y in b.items():
            out[i+j] += x*y
    return {k: v for k, v in out.items() if v}


def uniform(q, m):
    if q < 1 or m < 0:
        raise ValueError("positive radix, nonnegative integral order")
    p = {0: 1}
    for _ in range(m):
        p = conv(p, dict.fromkeys(range(q), 1))
    return p


def coefficient(q, m, k):
    if q < 1 or m < 1:
        raise ValueError("positive radix and order")
    if not 0 <= k <= m*(q-1):
        return 0
    return sum((-1)**j*comb(m, j)*comb(k-q*j+m-1, m-1)
               for j in range(min(m, k//q)+1))


def differences(p, d):
    if d < 0:
        raise ValueError("nonnegative differences")
    return conv(p, {j: (-1)**j*comb(d, j) for j in range(d+1)})


def fold(p, q):
    if q < 1:
        raise ValueError("positive modulus")
    return {(k % q, k // q): v for k, v in p.items() if v}


def unfold(p, q):
    if q < 1 or any(not 0 <= r < q for r, c in p):
        raise ValueError("noncanonical fold")
    return {r+q*c: v for (r, c), v in p.items() if v}


def sewn_product(a, b, q):
    out = Counter()
    for (r, c), x in a.items():
        for (s, d), y in b.items():
            extra, t = divmod(r+s, q)
            out[t, c+d+extra] += x*y
    return {k: v for k, v in out.items() if v}


def transfer(q, m, r, incoming, outgoing):
    """Uniform local weights with fixed incoming/outgoing carries."""
    return coefficient(q, m, r+q*outgoing-incoming)


def refine_transfer(q, Q, m, r, incoming, outgoing):
    """Independent local computation of two-level block multiplicity."""
    low, high = r % q, r // q
    return sum(transfer(q, m, low, incoming, c) *
               transfer(Q, m, high, c, outgoing) for c in range(m))


def signed_journal(terms, depth):
    """Euclidean ternary digits, signed high quotients, every interdigit carry."""
    terms = tuple(terms)
    if depth < 0 or any(type(x) is not int for x in terms):
        raise ValueError("integer terms and nonnegative depth")
    work = list(terms)
    carry, digits, rows = 0, [], []
    for k in range(depth):
        pairs = [divmod(x, 3) for x in work]
        a = tuple(r for _, r in pairs)
        c, r = divmod(carry+sum(a), 3)
        rows.append((k, a, carry, r, c))
        digits.append(r)
        carry = c
        work = [v for v, _ in pairs]
    rem = sum(r*3**j for j, r in enumerate(digits))
    high = carry+sum(work)
    return dict(terms=terms, rows=rows, digits=digits, high_terms=tuple(work),
                carry=carry, residue=rem, quotient=high, value=rem+3**depth*high)


def native_terms(w, x=None):
    n, A, C, P, _ = CC.mark(w)
    return tuple(3**(n-1-j)*P[j] *
                 (1 if x is None else ((2**a-3)*x-1))
                 for j, a in enumerate(w))


def gamma_rail(s, Q, k):
    """Coefficient of H_Q(z)^s; rational formal order, not always positive."""
    if Q < 1 or k < 0:
        raise ValueError("positive width, nonnegative index")
    s = F(s)
    c = CC.coefficients(s, k+1)
    binom = F(1)
    out = F()
    for j in range(k//Q+1):
        out += (-1)**j*binom*c[k-Q*j]
        binom *= (s-j)/F(j+1)
    return out


def gamma_sew(s, Q, N):
    """Exact full-residue Gamma fold with quotient carry, weight b^N omitted."""
    if Q < 1 or N < 0:
        raise ValueError("positive width and nonnegative age")
    coarse = CC.coefficients(s, N//Q+1)
    return sum(gamma_rail(s, Q, k)*coarse[(N-k)//Q]
               for k in range(N % Q, N+1, Q))


def gamma_journal(s, b, history, forward=True):
    """Linear Gamma on marked rows, retaining original terms and exact inverse.
    Coefficients of the spatial Laurent polynomial are independent linear channels.
    """
    history = tuple(dict(row) for row in history)
    keys = sorted(set().union(*(row.keys() for row in history)))
    out = [dict() for _ in history]
    for key in keys:
        v = CC.order(s, b, [row.get(key, 0) for row in history], forward)
        for i, a in enumerate(v):
            if a:
                out[i][key] = a
    return out


def birth_bound(k):
    """An actual TL raw lane guarantees 3^k in D at this clock (k>=1)."""
    if k < 0:
        raise ValueError("nonnegative depth")
    if k == 0:
        return 0
    e = k+1+(k+1)%2
    return (3**e+7)//8


def masked_ternary(R, N, q):
    """Same-source exact masked turn, with no independent source resampling."""
    if q < 1 or q % 2 == 0:
        raise ValueError("odd port required")
    z = CC.masked_report(R, N, q)*q
    if z.denominator != 1:
        raise ArithmeticError("noninteger residue")
    return int(z)


def first_crossing(word):
    A = 0
    for n, a in enumerate(word, 1):
        A += a
        if 2**A > 3**n:
            return n
    return None


def first_crossing_budget(n, A):
    """Safe carry interval at a first strict coefficient crossing."""
    if n < 1 or A < n or 2**A <= 3**n:
        raise ValueError("positive strict crossing marks required")
    lo, hi = CC.extremes(n, A)
    hi = min(hi, n*3**(n-1))
    q, k = 1, 0
    while q*2**(A+1) <= hi-lo:
        q *= 3
        k += 1
    return lo, hi, k


def suffix_residue(n, A, suffix, k):
    """C mod 3^k from the last k valuation letters and total exponent A."""
    suffix = tuple(suffix)
    if k < 0 or len(suffix) != min(n, k) or n < 1 or A < sum(suffix) or any(a < 1 for a in suffix):
        raise ValueError("incompatible suffix marks")
    q, acc, residue = 3**k, 0, 0
    for i, a in enumerate(reversed(suffix)):
        acc += a
        residue = (residue+3**i*pow(2, A-acc, q)) % q
    return residue


def reconstruct_carry(n, A, x, k, r):
    """Intersection of binary and ternary apertures with first-crossing interval.
    Returns unique candidate; consistency with actual first crossing is a precondition.
    """
    lo, hi, _ = first_crossing_budget(n, A)
    b, q = 2**(A+1), 3**k
    rb = (2**A-3**n*x) % b
    if q == 1:
        t = 0
    else:
        t = ((r-rb)*pow(b, -1, q)) % q
    modulus = b*q
    z = rb+b*t
    first = z+((lo-z+modulus-1)//modulus)*modulus
    if first > hi:
        raise ValueError("empty carry interval")
    if first+modulus <= hi:
        raise ValueError("ambiguous carry interval")
    return first


def first_crossing_receipt(w, x):
    n, A, C, _, _ = CC.mark(w)
    if x <= 0 or x % 2 == 0 or first_crossing(w) != n or CC.itinerary(x, n)[0] != tuple(w):
        raise ValueError("literal first crossing required")
    lo, hi, k = first_crossing_budget(n, A)
    suffix = tuple(w[-k:]) if k else ()
    r = suffix_residue(n, A, suffix, k)
    recovered = reconstruct_carry(n, A, x, k, r)
    word = CC.decode(n, A, recovered)
    D = (2**A-3**n)*x-recovered
    return dict(n=n, A=A, lo=lo, hi=hi, k=k, suffix=suffix, residue=r,
                carry=recovered, word=word, margin=D, agrees=recovered==C)


def normalized_moment(Q, m, r, c, ell):
    """Moment of outgoing carry conditional on a uniform digit tuple and r."""
    if not 0 <= ell < m or not 0 <= c < m or not 0 <= r < Q:
        raise ValueError("moment degree and state")
    return F(sum(d**ell*transfer(Q,m,r,c,d) for d in range(m)),Q**(m-1))


def aperture_moment(Q,m,ell):
    """Unconditional uniform sum moment."""
    return F(sum(k**ell*v for k,v in uniform(Q,m).items()),Q**m)


def moment_formula(Q,m,r,c,ell):
    return sum(F(comb(ell,j)*(c-r)**(ell-j),Q**ell) *
               aperture_moment(Q,m,j) for j in range(ell+1))


def signed_moment(Q,m,r,weights,ell):
    return sum(F(v)*normalized_moment(Q,m,r,c,ell) for c,v in enumerate(weights))


def gamma_moment_rate(B,ell,shape):
    """Rational shape only if integral: exact infinite-age multiplier."""
    B=F(B)
    if not 0<B<1 or ell<0 or type(shape) is not int or shape<0:
        raise ValueError("real contracting age clock, integral shape")
    return ((1-B)/(1-B*F(1,3**ell)))**shape

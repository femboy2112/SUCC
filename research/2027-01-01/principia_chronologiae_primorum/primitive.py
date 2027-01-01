"""Marked integer harmonic carrier; no external numerics or proof dependency."""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, isqrt, prod


def bank(primes):
    p = tuple(sorted(primes))
    if len(set(p)) != len(p) or any(
        type(x) is not int or x < 2 or any(x % d == 0 for d in range(2, isqrt(x)+1))
        for x in p
    ):
        raise ValueError("a bank must contain distinct positive primes")
    return p


def subsets(p):
    return tuple(c for k in range(len(p)+1) for c in combinations(p, k))


def harmonic(n):
    return sum((Q(1, k) for k in range(1, n+1)), Q())


def rho(p):
    return prod((Q(x-1, x) for x in p), start=Q(1))


def masks(n, p):
    """An actual per-integer mark, never an independent prime product."""
    return tuple(x for x in p if n % x == 0)


def ledger(n, primes):
    p = bank(primes)
    if type(n) is not int or n < 1:
        raise ValueError("positive integer cutoff required")
    rows = {s: [] for s in subsets(p)}
    for k in range(1, n+1):
        rows[masks(k, p)].append(k)
    return {s: tuple(v) for s, v in rows.items()}


def marked_masses(rows):
    return {s: sum((Q(1,k) for k in marks), Q()) for s, marks in rows.items()}


def divisible_mass(n, p):
    d = prod(p)
    return harmonic(n//d) / d


def primitive_mass(n, p):
    """Independent divisibility inclusion-exclusion evaluation."""
    p = bank(p)
    return sum(((-1)**len(s)*divisible_mass(n,s) for s in subsets(p)), Q())


def censor(n, p):
    count = sum((-1)**len(s)*(n//prod(s)) for s in subsets(p))
    return Q(count) - rho(p)*n


def corrected_clock(n, p):
    """Rational part F_S(N) - H_N; real log offset kept symbolic."""
    return primitive_mass(n,p)/rho(p) - harmonic(n)


def asymptotic_coeff(n, p):
    p = bank(p)
    return censor(n,p)/rho(p) if p else Q(1,2)


def error_bound(n, p):
    """Bound for F_S(N) - log N - gamma - lambda_S - b_S(N)/N."""
    p = bank(p)
    m = prod(p)
    if n < 2*m:
        raise ValueError("bound requires N >= 2M")
    sigma = prod(x+1 for x in p)
    # Aligned endpoints have no floor-log expansion cost.
    c = Q(1,8) if n % m == 0 else Q(5,2)
    return c*sigma/(rho(p)*n*n)


def mixed(n, p):
    return sum(((-1)**(len(p)-len(s))*primitive_mass(n,s)/rho(s)
                for s in subsets(p)), Q())


def mixed_direct(n, p):
    return sum((prod((Q(int(k % x != 0),1)/rho((x,))-1 for x in p),
                     start=Q(1))/k for k in range(1,n+1)), Q())


def gross(n, p):
    s = primitive_mass(n,p)
    return (1/rho(p)-1)*s, harmonic(n)-s


def gross_direct(n, p):
    a = [Q(int(gcd(k,prod(p)) == 1),1)/rho(p)-1 for k in range(1,n+1)]
    return (sum((max(Q(), x)/k for k,x in enumerate(a,1)), Q()),
            sum((max(Q(),-x)/k for k,x in enumerate(a,1)), Q()))


def log_interval(x, terms=24):
    """Exact rational log enclosure via atanh and power-of-two reduction."""
    x=Q(x)
    if x<=0:
        raise ValueError("positive log argument")
    if x<1:
        lo,hi=log_interval(1/x,terms)
        return -hi,-lo
    def unit(y):
        z=(y-1)/(y+1)
        a=sum((2*z**(2*k+1)/Q(2*k+1) for k in range(terms)),Q())
        e=2*z**(2*terms+1)/(Q(2*terms+1)*(1-z*z))
        return a,a+e
    shift=0
    while x>=2:
        x/=2
        shift+=1
    a,b=unit(x)
    c,d=unit(Q(2))
    return a+shift*c,b+shift*d


def offset_interval(p):
    a=b=Q()
    for x in p:
        l,h=log_interval(x)
        a+=l/(x-1)
        b+=h/(x-1)
    return a,b

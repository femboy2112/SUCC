"""Exact marked finite instruments for the native BBP solenoid tower.

Nothing here evaluates asymptotic normality. The analytic completion and
unwrapped source remain separate from torsion coordinates.
"""
from fractions import Fraction as F
from math import gcd, lcm, prod

LANES = ((7, 4), (4, -2), (3, -1), (2, -1))
BY_RESIDUE = {(-i) % 8: (i, w) for i, w in LANES}


def forcing(n):
    return sum((F(w, 8*n-i) for i,w in LANES), F(0))


def birth(q):
    """First literal denominator multiple of odd q, including composite q."""
    if q < 1 or q % 2 == 0:
        raise ValueError("positive odd address required")
    return (q+7)//8 if q%8==1 else (q+3)//8 if q%8==5 else (2*q+2)//8


def valuation(a,p):
    if not a: raise ValueError("zero has infinite valuation")
    e=0
    while a%p==0:
        a//=p
        e+=1
    return e


def odd_envelope(M,n):
    return lcm(M,2*n-1,4*n-1,8*n-7,8*n-3)


def primes_to(n):
    a=bytearray(b'\x01')*(n+1)
    a[:2]=b'\x00\x00'
    for p in range(2,int(n**.5)+1):
        if a[p]: a[p*p::p]=b'\x00'*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if a[p]]


def modfrac(x,p):
    return x.numerator*pow(x.denominator,-1,p)%p


def fingerprint(q,n):
    """Normalized top-depth rational sum, not itself a p-adic limit."""
    m0=i0=n0=None
    s=F(0)
    for m in range(1,8*n//q+1):
        if m*q%8 not in BY_RESIDUE: continue
        i,w=BY_RESIDUE[m*q%8]
        t=(m*q+i)//8
        if t>n: continue
        if n0 is None: m0,i0,n0=m,i,t
        chi=1 if q%8 in (1,7) else -1
        s+=F(w,m)*chi**((m0-m)%2)*F(2)**((m0+i0-m-i)//2)
    return n0,s


def sheet_prefix(q,n):
    """Independent four-sheet block table, with actual last-lane cut."""
    v=q%8
    coeffs={1:((1,4),(4,-2),(5,-1),(6,-1)),
            5:((1,-1),(4,F(1,2)),(5,F(1,4)),(6,F(1,4))),
            3:((2,-1),(3,F(-1,2)),(4,F(-1,2)),(7,F(1,8))),
            7:((2,-1),(3,F(-1,2)),(4,F(-1,2)),(7,F(1,8)))}[v]
    out=F(0)
    for j in range(8*n//q//8+1):
        for d,w in coeffs:
            m=8*j+d
            i,_=BY_RESIDUE[m*q%8]
            if (m*q+i)//8<=n:
                out+=F(w,m*16**j)
    return out


def pack(residues, moduli):
    """Coordinates a_p/q_p -> diagonal class k/D, and signed lift."""
    if any(q<=1 or gcd(q,6)!=1 for q in moduli):
        raise ValueError("prime-to-6 moduli greater than one required")
    D=prod(moduli)
    if any(gcd(q,D//q)!=1 for q in moduli):
        raise ValueError("pairwise coprime moduli required")
    if len(residues)!=len(moduli):
        raise ValueError("arity mismatch")
    k=sum(a*(D//q) for a,q in zip(residues,moduli))
    return D,k%D,F(k,D)


def unpack(k,moduli):
    D=prod(moduli)
    return tuple(k*pow(D//q,-1,q)%q for q in moduli)


def primary_lift(r,q):
    """Exact p-primary part modulo one when q is full p-power of den(r)."""
    d=r.denominator
    if d%q or gcd(d//q,q)!=1: raise ValueError("not full primary depth")
    return F(r.numerator*pow(d//q,-1,q)%q,q)


def local_fraction(r,p):
    v=valuation(r.denominator,p)
    return primary_lift(r,p**v) if v else F(0)


def character_turn(k,D,h):
    """Character of [k/D,k/D,k/D], h in Z[1/6], in turns."""
    h=F(h)
    d=h.denominator
    if gcd(d,D)!=1: raise ValueError("denominator crosses finite carrier")
    z=d
    for p in (2,3):
        while z%p==0: z//=p
    if z!=1: raise ValueError("character label outside Z[1/6]")
    return F(h.numerator*k*pow(d,-1,D)%D,D)


def order(a,p):
    x=a%p
    if not x: raise ValueError("nonunit")
    k=1
    while x!=1:
        x=x*a%p
        k+=1
    return k


def norm_clock(p):
    return sum((a*a-a*b+b*b)%p==1 for a in range(p) for b in range(p))

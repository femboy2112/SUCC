"""Exact finite prime observer ledgers for marked J*0 coefficient charts.

The source is a normalized unit truncated at a declared degree. Every
operation is exact modular integer arithmetic. No analytic, motivic or
arithmetic independence theorem is inferred from these ledgers.
"""
from math import gcd
from dataclasses import dataclass


def _prime(p):
    if not isinstance(p,int) or p < 2:
        raise ValueError("prime required")
    i=2
    while i*i <= p:
        if p%i == 0:
            raise ValueError("prime required")
        i+=1


def vp(n,p):
    _prime(p)
    if not isinstance(n,int) or n == 0:
        raise ValueError("nonzero integer required")
    n=abs(n); k=0
    while n%p==0:
        k+=1; n//=p
    return k


@dataclass(frozen=True)
class PrecisionLedger:
    p: int
    depth: int
    degree: int
    visible: int
    lost_digits: int
    carry: int

    def restore(self):
        p,k,d=self.p,self.depth,self.degree
        s=self.lost_digits
        if not 0 <= s <= k or s != min(k,vp(2*d,p)):
            raise ValueError("invalid depth ledger")
        modulus=p**(k-s)
        if self.visible % (p**s) or not 0 <= self.visible < p**k:
            raise ValueError("not an attained native report")
        if not 0 <= self.carry < p**s:
            raise ValueError("invalid complementary carry")
        lo=0 if modulus==1 else (self.visible//p**s)*pow(2*d//p**s,-1,modulus)%modulus
        return lo+modulus*self.carry


def precision_ledger(j,d,p,k):
    """j is an integral log coordinate, not an arbitrary log coefficient."""
    _prime(p)
    if not isinstance(j,int):
        raise ValueError("integral log coordinate required; retain denominator separately")
    if not isinstance(d,int) or d<1 or not isinstance(k,int) or k<0:
        raise ValueError("positive degree and nonnegative depth required")
    s=min(k,vp(2*d,p)); m=p**k; j%=m
    return PrecisionLedger(p,k,d,(2*d*j)%m,s,j//(p**(k-s)))


def mul(a,b,m):
    if len(a)!=len(b) or m<2:
        raise ValueError("equal apertures and modulus >= 2 required")
    return tuple(sum(a[i]*b[n-i] for i in range(n+1))%m for n in range(len(a)))


def one(n):
    return (1,)+(0,)*n


def normalized(u,m):
    if not isinstance(m,int) or not u or m<2 or any(not isinstance(x,int) for x in u) or u[0]%m!=1:
        raise ValueError("normalized unit and modulus >= 2 required")
    return tuple(x%m for x in u)


def ghost(u,m):
    """E=t*u'/u, computed via the exact triangular Germinis equation."""
    u=normalized(u,m); e=[0]
    for d in range(1,len(u)):
        e.append((d*u[d]-sum(u[k]*e[d-k] for k in range(1,d)))%m)
    return tuple(e)


def native(u,m):
    return tuple(2*x%m for x in ghost(u,m))


def inverse(u,m):
    u=normalized(u,m); q=[1]
    for d in range(1,len(u)):
        q.append(-sum(u[k]*q[d-k] for k in range(1,d+1))%m)
    return tuple(q)


def factor_coordinates(u,m):
    """Unique finite factorization u=prod_(d>=1)(1-a_d*t^d)^(-1).
    Extract a_d by cancelling its first remaining coefficient; no division.
    """
    v=list(normalized(u,m)); a=[0]
    for d in range(1,len(v)):
        ad=v[d]; a.append(ad)
        for i in range(len(v)-1,d-1,-1):
            v[i]=(v[i]-ad*v[i-d])%m
    assert tuple(v)==one(len(v)-1)
    return tuple(a)


def from_factors(a,m):
    n=len(a)-1; u=one(n)
    if not isinstance(m,int) or m<2 or not a or a[0]!=0 or any(not isinstance(x,int) for x in a):
        raise ValueError("integral positive factor coordinates and modulus >= 2 required")
    for d in range(1,n+1):
        if a[d]%m:
            factor=tuple(pow(a[d],i//d,m) if i%d==0 else 0 for i in range(n+1))
            u=mul(u,factor,m)
    return u


def ghost_by_factors(a,m):
    """Independent divisor-sum identity in the same coordinate convention."""
    return (0,)+tuple(sum(d*pow(a[d],n//d,m) for d in range(1,n+1) if n%d==0)%m
                      for n in range(1,len(a)))


def split_prime(u,p):
    """Canonical section for the ghost quotient over F_p, plus hidden factor."""
    _prime(p); a=factor_coordinates(u,p)
    visible=tuple(0 if d%p==0 else x for d,x in enumerate(a))
    hidden=tuple(x if d%p==0 else 0 for d,x in enumerate(a))
    return from_factors(visible,p),from_factors(hidden,p)


def layer_factors(u,p):
    """Exact factor-coordinate partition by v_p(degree).
    These are coordinate layers, NOT independent physical reservoirs.
    """
    _prime(p); a=factor_coordinates(u,p)
    layers={}
    for d in range(1,len(a)):
        k=vp(d,p)
        layers.setdefault(k,[0]*len(a))[d]=a[d]
    return {k:from_factors(tuple(v),p) for k,v in layers.items()}


def section_carry(v,w,p):
    """Multiply two canonical representatives and return visible product/correction."""
    v0, vh=split_prime(v,p); w0, wh=split_prime(w,p)
    if vh!=one(len(v)-1) or wh!=one(len(w)-1):
        raise ValueError("canonical visible representatives required")
    return split_prime(mul(v0,w0,p),p)


def crt(reports):
    """Pairwise-coprime finite observations of one integer, unique modulo product."""
    x,m=0,1
    for n,r in reports:
        if n<2 or gcd(n,m)!=1:
            raise ValueError("pairwise coprime moduli required")
        x+=m*((r-x)*pow(m,-1,n)%n); m*=n
    return x,m


def bounded_lift(reports,B):
    if B<0: raise ValueError("nonnegative bound required")
    x,m=crt(reports)
    if m<=2*B: raise ValueError("no uniform separation within signed bound")
    x=x if x<=m//2 else x-m
    if abs(x)>B: raise ValueError("no common bounded witness")
    return x

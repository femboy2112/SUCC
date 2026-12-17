"""Long-range Pascal transport: integer/Fraction certificates, no floats."""
from fractions import Fraction as F
from itertools import combinations, product
from math import lcm, isqrt
from functools import lru_cache
import importlib.util
from pathlib import Path
import json

spec = importlib.util.spec_from_file_location(
    'pascal_parent', Path(__file__).resolve().parent.parent/'principia_pascalis/probe.py')
pa = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pa)
SCALES = (1,2,4,8)


def r(n):
    # Independent positive star splitting of the literal pole force.
    u=8*n-7
    return F(6,u*(u+3))+F(4,u*(u+4))+F(5,u*(u+5))


def literal(B, seed=F()):
    """Unwrapped P and marked shift z_n=frac(C_(n+1)/16)."""
    U=seed
    H=1
    raw=[U%1]
    shifted=[]
    for n in range(1,2*B+1):
        U=16*U+r(n)
        H=lcm(H,3,2*n-1)
        C=F((H*U)//1,H)
        shifted.append((C/16)%1)
        raw.append(U%1)
    return raw, shifted


def k(x):
    x=x%1
    return F(1,4)-min(x,1-x)


def isprime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def births(B):
    return [(t,p,c) for t in range(B+1,2*B)
            for p,c in ((8*t-7,4),(8*t-3,-1)) if isprime(p)]


def primary(x,p):
    u=p*x
    return (u.numerator*pow(u.denominator,-1,p))%p


def subset(items):
    for i in range(len(items)+1):
        yield from combinations(items,i)


def remove(x, ps):
    return x-sum((F(primary(x,p),p) for p in ps),F())


def mean_units(x, ps):
    """Exact product projection by inclusion-exclusion plus Bernoulli multiplication."""
    s=F()
    den=1
    for p in ps:
        assert primary(x,p) != 0
        den*=p-1
    for S in subset(ps):
        M=1
        for p in S:
            M*=p
        s+=(-1)**(len(ps)-len(S))*k(M*remove(x,tuple(p for p in ps if p not in S)))/M
    return s/den


def brute_units(x,ps):
    X=remove(x,ps)
    return sum((k(X+sum((F(j*primary(x,p),p) for j,p in zip(A,ps)),F()))
                for A in product(*(range(1,p) for p in ps))),F()) / prod(p-1 for p in ps)


def prod(xs):
    a=1
    for x in xs:
        a*=x
    return a


@lru_cache(maxsize=None)
def bound(ps):
    return F(1,4)*prod(F(p+2,p*p) for p in ps)


@lru_cache(maxsize=None)
def low_bound(ps, d):
    coeff=[1]
    den=4
    for p in ps:
        den*=p*p
        old=coeff
        coeff=[(p+2)*x for x in old]+[0]
        for i,x in enumerate(old):
            coeff[i+1]+=2*p*p*x
    return F(sum(coeff[:d+1]),den)


def anova(x,ps,A):
    """Evaluate Hoeffding component at the authentic unit labels."""
    return sum(((-1)**len(S)*mean_units(x,tuple(p for p in ps if p not in A or p in S))
                for S in subset(A)),F())


def scaled(zs):
    L=lcm(*(x.denominator for x in zs))
    return L, [[(int(x*L)*a)%L for a in SCALES] for x in zs]


def numerator(x,y,L):
    d=abs(x-y)
    return L-4*min(d,L-d)


def action(zs, h=0):
    """Actual ordered lag mask; 4x4 integer Gram sums with historical exposure."""
    B=len(zs); L,rows=scaled(zs)
    C=[[0]*4 for _ in range(4)]
    for n in range(B):
        for m in range(B):
            if abs(n-m)<h:
                continue
            w=B-max(n,m)
            for i,x in enumerate(rows[n]):
                for j,y in enumerate(rows[m]):
                    C[i][j]+=w*numerator(x,y,L)
    return [[F(c,4*L*B**3) for c in row] for row in C]


def shadow(B):
    """A DIFFERENT rational seed for each B. Retain literal force and prime jets."""
    N=3*B+8
    U=F()
    for n in range(1,N+1):
        U=16*U+r(n)
    x=U/16**N
    # Positive rational approximation to a seed that locks the completed ray
    # onto the nearest upper 16^-B grid point.
    target=F((x*16**B)//1+1,16**B)-x
    D=lcm(*range(1,16*B+1))
    M=2**16*3**4
    Q=1+M*D*16**N
    s=F(M*(-((-target*Q/M)//1)),Q)
    assert 0<s<2*F(1,16**B)
    return s


def floors(x):
    return (10**9*x)//1


def ceilppb(x):
    return -((-10**9*x)//1)


def decade_upper(x):
    """Return e such that 0 < x <= 10**e, with exact arithmetic."""
    assert x>0
    e=len(str(x.numerator))-len(str(x.denominator))
    return e+int(x>F(10)**e)


def receipt():
    out=[]
    for B in (16,32,64,128,256):
        raw,z=literal(B)
        marks=births(B); h=B//4
        # Verify same marked shifts with parent's direct four-pole implementation.
        assert z==[q for _,q,_ in pa.source(2*B)]
        # Check every birth at arrival and at last shell clock.
        for t,p,c in marks:
            assert primary(raw[t-1],p)==0
            assert primary(raw[t],p)==c%p
            assert primary(raw[2*B-1],p)==(c*pow(16,2*B-1-t,p))%p
        A=action(z[B:2*B],h)
        R=action(raw[B:2*B],h)
        mr=max(abs((z[n]-raw[n]+F(1,2))%1-F(1,2)) for n in range(B,2*B))
        assert abs(sum(map(sum,A))-sum(map(sum,R)))<=120*mr
        ss=shadow(B)
        raw_s,z_s=literal(B,ss)
        for t,p,c in marks:
            assert primary(raw_s[t-1],p)==0
            assert primary(raw_s[2*B-1],p)==primary(raw[2*B-1],p)
        Sh=action(z_s[B:2*B],h)
        # Bound all pair conditional means, normalized same as A.
        av=low=F()
        minp=2*B
        for n in range(B,2*B):
            for m in range(n+h,2*B):
                ps=tuple(p for t,p,_ in marks if n<t<=m)
                minp=min(minp,len(ps))
                w=2*(2*B-m)*16
                av+=w*bound(ps)
                low+=w*low_bound(ps,len(ps)//2)
        if B in (32,64):
            assert sum(map(sum,R))>low/B**3
        out.append(dict(B=B, lag=h, births=len(marks), min_active=minp,
             selected_macro_ppb=floors(sum(map(sum,A))),
             raw_macro_ppb=floors(sum(map(sum,R))),
             shadow_macro_ppb=floors(sum(map(sum,Sh))),
             raw_projected_bound_ppb=ceilppb(av/B**3),
             raw_low_half_order_bound_ppb=ceilppb(low/B**3),
             raw_projected_bound_decade=decade_upper(av/B**3),
             raw_low_half_order_bound_decade=decade_upper(low/B**3),
             selected_matrix_ppb=[[floors(c) for c in row] for row in A]))
    return out


if __name__=='__main__':
    print(json.dumps(receipt(),indent=2))

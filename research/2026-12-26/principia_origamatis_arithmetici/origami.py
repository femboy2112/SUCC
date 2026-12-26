"""Exact finite Collatz fold charts. No termination or normality inference."""
from fractions import Fraction
from math import lcm


def v(n,p):
    if not n: raise ValueError("zero valuation is infinite")
    n=abs(n);k=0
    while n%p==0:
        n//=p;k+=1
    return k


def T(x):
    if x<1 or x%2!=1: raise ValueError("positive odd seed required")
    a=v(3*x+1,2)
    return (3*x+1)//2**a,a


def B(x,k=1):
    if k<0: raise ValueError("nonnegative fold depth required")
    return 2**k*(x+1)-1


def R(m):
    if m<0: raise ValueError("nonnegative root index required")
    return (4**m-1)//3


def S(x,m=1):
    return 4**m*x+R(m)


def I(y,a):
    if y<1 or y%2!=1 or a<1: raise ValueError("invalid inverse")
    n=2**a*y-1
    if n%3: raise ValueError("inverse not integral")
    return n//3


def branch(y):
    """Primitive base, minimum valuation, multiplier of the root template."""
    if y<1 or y%2!=1 or y%3==0: raise ValueError("no odd inverse")
    a=2 if y%3==1 else 1
    c=I(y,a)
    return c,a,3*c+1


def primitive(x):
    y,a=T(x)
    m=(a-1)//2
    c,_,_=branch(y)
    assert S(c,m)==x
    return c,m


def terminal_anchor(y):
    c,a,A=branch(y)
    m=(-c)%3
    return S(c,m),m


def root_mod(m,r):
    """R_m modulo 3^r without materializing 4^m."""
    if m<0 or r<0: raise ValueError("nonnegative parameters")
    return (pow(4,m,3**(r+1))-1)//3


def clock(x,r):
    """Finite inverse R chart: log_4(1+3x) in Z_3 without analytic logs."""
    m=0
    for j in range(r):
        q=3**j
        m=next(m+t*q for t in range(3)
               if root_mod(m+t*q,j+1)==x%3**(j+1))
    return m


def phase(c,target,r):
    return (clock(target,r)-clock(c,r))%3**r


def word_affine(w):
    B0=A=0
    for a in w:
        if a<1: raise ValueError("positive depth required")
        B0,A=3*B0+2**A,A+a
    return B0,A


def cylinder(w):
    C,A=word_affine(w)
    mod=2**(A+1)
    return (2**A-C)*pow(3**len(w),-1,mod)%mod,mod


def target_class(w):
    C,A=word_affine(w)
    mod=3**len(w)
    return C*pow(2**A,-1,mod)%mod,mod


def inverse_word(y,w):
    x=y
    for a in reversed(w):
        x=I(x,a)
    return x


def common_target_classes(w,u):
    a,q=target_class(w); b,p=target_class(u)
    if (a-b)%min(p,q): return None
    return (a,q) if q>=p else (b,p)


def lifted_fold(x,w,m):
    """Conjugate S^m; legal on w iff 3^len(w) divides m, given legal x."""
    C,A=word_affine(w);r=len(w)
    if m<0 or m%3**r: raise ValueError("must protect every inverse depth")
    return 4**m*x+R(m)*(3*C+2**A)//3**r


def center(w):
    C,A=word_affine(w);r=len(w)
    return -Fraction(3*C+2**A,3**(r+1))


def runway(x):
    r=v(x+1,2)-1
    t=2*3**r*((x+1)//2**(r+1))-1
    z,a=T(t)
    return r,t,z,a


def inverse_pair(z,r):
    """All B-to-S coalescing pairs obtained by r degree-one inverse edges."""
    if z<1 or z%2!=1 or z%3!=1 or r<0 or (2*z+1)%3**(r+1):
        raise ValueError("illegal inverse pair")
    x=2**(r+1)*((2*z+1)//3**(r+1))-1
    return x,B(x)


def order4(q):
    if q==1: return 1
    x=4%q;k=1
    while x!=1:
        x=x*4%q;k+=1
    return k


def protected_stride(y,r,ports):
    """Protect fixed r inverse depths and prime-power reports at leaf."""
    m=3**r
    for p,e in ports:
        if p<5 or e<0: raise ValueError("ports must be prime>=5 and nonnegative depths")
        d=max(0,e-v(3*y+1,p))
        m=lcm(m,order4(p**d))
    return m

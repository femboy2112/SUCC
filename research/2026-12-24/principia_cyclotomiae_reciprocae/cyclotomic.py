"""Source-faithful BBP lane CRT marks and exact finite cyclotomic Green budgets."""
from fractions import Fraction as Q
from math import gcd,lcm,isqrt,floor
from functools import lru_cache

B=16
LANES=((1,4),(4,-2),(5,-1),(6,-1))

def nat(n,lo=0):
    if type(n) is not int or n<lo:raise ValueError("integer domain")
    return n

def divs(n):
    nat(n,1)
    lo=[d for d in range(1,isqrt(n)+1) if n%d==0]
    return lo+[n//d for d in reversed(lo) if d*d!=n]

@lru_cache(None)
def mobius(n):
    nat(n,1)
    v=n;p=2;s=1
    while p*p<=v:
        if v%p==0:
            v//=p;s=-s
            if v%p==0:return 0
        p+=1
    return -s if v>1 else s

def j2(n):
    nat(n,1)
    return sum(mobius(n//d)*d*d for d in divs(n))

def twopart(d):
    nat(d,1)
    s=1
    while d%2==0:s*=2;d//=2
    return s,d

def crt_fraction(c,d):
    """Raw signed rational, CRT residue representatives, and integer sewing."""
    nat(d,1)
    q,m=twopart(d)
    r2=(c*pow(m,-1,q))%q if q>1 else 0
    ro=(c*pow(q,-1,m))%m if m>1 else 0
    x=Q(c,d);a=Q(r2,q);b=Q(ro,m)
    deck=x-a-b
    assert deck.denominator==1
    return dict(numerator=c,denominator=d,two=q,odd=m,r2=r2,ro=ro,deck=int(deck),
                phase2=str(a),phaseodd=str(b),odd_orientation=m%4,
                order=d//gcd(c,d),odd_order=m//gcd(c,m))

def lanes(n):
    nat(n)
    return [dict(offset=a,weight=c,**crt_fraction(c,8*n+a)) for a,c in LANES]

def force(n):
    nat(n)
    return sum((Q(c,8*n+a) for a,c in LANES),Q())

def twist_lane(n,a,g):
    nat(n);nat(g)
    c=dict(LANES)[a];d=8*n+a
    birth=crt_fraction(c,d)
    step=crt_fraction(c*B**g,d)
    assert step["r2"]==birth["r2"]*B**g%birth["two"]
    assert step["ro"]==birth["ro"]*pow(B,g,birth["odd"])%birth["odd"]
    assert step["odd_order"]==birth["odd_order"]
    return dict(n=n,a=a,g=g,birth=birth,transport=step)

def grid(J,indices):
    """One common UNREDUCED conductor containing all marked source denominators.
    X_{n,J}=16^n sum_{j=1}^J 16^-j r_j, with native omitted upper bounds.
    """
    nat(J,1)
    if not indices:raise ValueError("no rows")
    for n in indices:nat(n)
    if max(indices)>J:raise ValueError("horizon")
    d=B**J*lcm(*(8*n+a for n in range(J) for a,c in LANES))
    src=sum((force(i)/B**(i+1) for i in range(J)),Q())
    cells=[]
    for n in indices:
        v=B**n*src
        u=v*d
        assert u.denominator==1
        e=force(J)/((B-1)*B**(J-n))
        cells.append(dict(n=n,raw=str(v),deck=floor(v),residue=int(u)%d,error=str(e)))
    return d,cells

def B2(x):
    t=x%1
    return t*t-t+Q(1,6)

def green(rows,D):
    nat(D,1)
    if not rows:raise ValueError("empty grid")
    return sum((B2(Q(x-y,D)) for x in rows for y in rows),Q())/len(rows)**2

def green_finite(rows,D):
    return green(rows,D)-Q(1,6*D*D)

def cumulative(rows,D,e):
    nat(D,1);nat(e,1)
    if D%e:raise ValueError("not divisor")
    return Q(e*e,D*D)*green_finite([x%e for x in rows],e)

def primitive(rows,D,d):
    nat(D,1);nat(d,1)
    if D%d:raise ValueError("not divisor")
    return sum((mobius(d//e)*cumulative(rows,D,e) for e in divs(d)),Q())

def budget(rows,D,m):
    nat(D,1);nat(m,1)
    if D%m:raise ValueError("not divisor")
    whole=green_finite(rows,D)
    fold=cumulative(rows,D,D//m)
    trans=whole-fold
    assert 0<=fold<=whole and trans>=0
    assert trans==green(rows,D)-green([x%(D//m) for x in rows],D//m)/m**2
    return whole,fold,trans

def kernel_grid(D):
    return [B2(Q(i,D))-Q(1,6*D*D) for i in range(D)]

def laplace_grid(D):
    """Independent rational linear solve using integrated second difference."""
    nat(D,1)
    if D==1:return [Q()]
    # For i!=0, slope_{i+1}-slope_i=2/D^2.
    # Periodicity gives slope_1=-(D-1)/D^2. Center at mean zero.
    v=[Q()];s=-Q(D-1,D*D)
    for i in range(1,D):
        v.append(v[-1]+s);s+=Q(2,D*D)
    mean=sum(v,Q())/D
    return [x-mean for x in v]

def mobius_kernel(D,d,i):
    """Primitive order sector kernel, via restricted finite Green."""
    return sum((mobius(d//e)*Q(e*e,D*D)*
                (B2(Q(i,e))-Q(1,6*e*e)) for e in divs(d)),Q())

def sector_kernel_energy(rows,D,d):
    return sum((mobius_kernel(D,d,x-y) for x in rows for y in rows),Q())/len(rows)**2

def order_fibers(D,b):
    nat(D,1);nat(b,1)
    out={}
    for h in range(D):
        h1=b*h%D
        d=D//gcd(D,h)
        d1=D//gcd(D,h1)
        assert d1==d//gcd(d,b)
        out.setdefault(h1,[]).append((h,d,d1))
    return out

def exact_marked_trace(t):
    """Parity convention d even -> +1 for singleton. Return four Fourier values.
    Each frequency uses all four original roots and retains primitive trace tags.
    """
    t=Q(t)
    # For h=0..3, sum all roots, trace of +-i, singleton signs.
    return [sum((4*(h==0),-t**3*(0 if h%2 else (2 if h==0 else -2)),
                 -t**4,-t**5*(-1)**h),Q()) for h in range(4)]

def raw_odd_chart(J):
    """Exact raw U chronology on an odd common conductor retaining lane marks."""
    nat(J,1)
    D=lcm(*(twopart(8*n+a)[1] for n in range(J) for a,c in LANES))
    v=Q();rows=[dict(n=0,raw="0",deck=0,residue=0)]
    for n in range(J):
        v=B*v+force(n)
        x=v*D
        assert x.denominator==1
        rows.append(dict(n=n+1,raw=str(v),deck=floor(v),residue=int(x)%D))
    return D,rows

def refinement_check(rows,D,L):
    nat(D,1);nat(L,1)
    a=green_finite(rows,D)
    b=green_finite([L*x for x in rows],D*L)
    correction=Q(1,6*D*D)*(1-Q(1,L*L))
    assert b==a+correction
    for x in range(D):
        assert kernel_grid(D*L)[L*x]==kernel_grid(D)[x]+correction
    return a,b,correction

def verify_lanes(n,rows):
    """Source grammar includes ordered lane labels, not merely total phase."""
    return rows==lanes(n)

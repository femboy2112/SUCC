"""Dirichlet Gamma factor fibers and a native Hermitian lag intertwiner.

No statistical substitution: lift actual pair marks through a positive,
normalized divisor kernel. Difference-of-squares keeps both norm legs.
"""
from collections import defaultdict, Counter
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, isqrt

from observational_succ.talisman_logarithm import (
    gamma_coefficients, formal_exp, euler_log, dirichlet_product,
)
from observational_succ.talisman_pascal_growth import pair_lags, native_pair


@dataclass(frozen=True)
class Factor:
    a: int
    b: int
    forward: F
    reverse: F
    plus: F
    minus: F
    symmetric: F


@dataclass(frozen=True)
class FactorRail:
    alpha: F
    left: tuple
    right: tuple
    A: tuple
    B: tuple
    square_root: tuple
    fibers: tuple


def factor_rail(N,alpha=F(1,2)):
    """Positive split and exact hyperbolic norm difference on each lag fiber."""
    alpha=F(alpha)
    if N<1 or not 0<=alpha<=1:
        raise ValueError("positive split requires 0<=alpha<=1")
    u=gamma_coefficients(N,alpha);v=gamma_coefficients(N,1-alpha)
    A=tuple((x+y)/2 for x,y in zip(u,v));B=tuple((x-y)/2 for x,y in zip(u,v))
    j=gamma_coefficients(N,F(1,2));J=(F(0),)+(F(1),)*N
    assert dirichlet_product(u,v)==dirichlet_product(j,j)==J
    P=dirichlet_product(A,A);Q=dirichlet_product(B,B)
    assert tuple(x-y for x,y in zip(P,Q))==J
    fibers=[[] for _ in range(N+1)]
    for a in range(1,N+1):
        for b in range(1,N//a+1):
            forward=u[a]*v[b];reverse=v[a]*u[b]
            plus=A[a]*A[b];minus=B[a]*B[b];sym=(forward+reverse)/2
            assert min(forward,reverse,plus,minus,sym)>=0 and plus-minus==sym
            fibers[a*b].append(Factor(a,b,forward,reverse,plus,minus,sym))
    for n,fs in enumerate(fibers[1:],1):
        assert sum(x.forward for x in fs)==sum(x.reverse for x in fs)==sum(x.symmetric for x in fs)==1
        assert sum(x.plus for x in fs)==P[n] and sum(x.minus for x in fs)==Q[n]
    return FactorRail(alpha,u,v,A,B,j,tuple(map(tuple,fibers)))


def formal_hyperbolic(N,t):
    """Arbitrary rational shape; signed outside positive factor range."""
    L=euler_log(N);t=F(t)
    u=formal_exp(tuple((F(1,2)+t)*x for x in L))
    v=formal_exp(tuple((F(1,2)-t)*x for x in L))
    A=tuple((a+b)/2 for a,b in zip(u,v));B=tuple((a-b)/2 for a,b in zip(u,v))
    J=(F(0),)+(F(1),)*N
    assert dirichlet_product(u,v)==J
    plus=dirichlet_product(A,A);minus=dirichlet_product(B,B)
    assert tuple(a-b for a,b in zip(plus,minus))==J
    return A,B,plus,minus


def lifted_norm(rail,values,weights=None):
    """Squared norms of real signed test vector (a Hilbert isometry)."""
    x=tuple(map(F,values));N=len(x)
    if N!=len(rail.fibers)-1:raise ValueError("matched lag cut")
    mu=(F(1),)*N if weights is None else tuple(map(F,weights))
    if len(mu)!=N or min(mu)<0:raise ValueError("positive base measure")
    ref=sum(w*v*v for w,v in zip(mu,x))
    forward=plus=minus=F(0);records=[]
    for h,(w,v) in enumerate(zip(mu,x),1):
        q=w*v*v
        f=sum(q*r.forward for r in rail.fibers[h])
        a=sum(q*r.plus for r in rail.fibers[h])
        b=sum(q*r.minus for r in rail.fibers[h])
        assert f==a-b==q
        records.append((h,w,v,f,a,b));forward+=f;plus+=a;minus+=b
    assert forward==plus-minus==ref
    return ref,forward,plus,minus,tuple(records)


@dataclass(frozen=True)
class ChildLag:
    N:int
    m:int
    diagonal:F
    coefficients:tuple
    signed:tuple
    parent_counts:tuple
    raw_counts:tuple


def child_lag(parent,child,m=16):
    """Native positive-lag child-difference trace, before the root sum.

    Raw counts per (h, parent size, child difference) recover all pair
    weights; orientation E[n+h]-E[n] is declared.
    """
    W,Y=tuple(parent),tuple(child);N=len(Y)
    if not N or len(W)!=N or m<2 or any(type(y)!=int or not 0<=y<m for y in Y):
        raise ValueError("invalid occurrence chart")
    fibers=defaultdict(list)
    for i,w in enumerate(W):fibers[w].append(i)
    hist=[Counter() for _ in range(N)]
    for locs in fibers.values():
        t=len(locs)
        for index,i in enumerate(locs):
            for k in locs[index+1:]:
                hist[k-i][t,(Y[k]-Y[i])%m]+=1
    coeff=[(F(0),)*m];signed=[F(0)];raw=[]
    for h in range(1,N):
        row=[F(0)]*m
        for (t,e),c in hist[h].items():row[e]+=F(2*c,N*t)
        coeff.append(tuple(row));signed.append(m*row[0]-sum(row))
        raw.append(tuple((t,e,c) for (t,e),c in sorted(hist[h].items())))
    diag=F((m-1)*len(fibers),N)
    check=pair_lags(W,Y,m=m)
    assert check.diagonal==diag and check.signed_lags==tuple(signed)
    return ChildLag(N,m,diag,tuple(coeff),tuple(signed),
                    tuple((w,tuple(ids)) for w,ids in fibers.items()),tuple(raw))


@dataclass(frozen=True)
class MatrixCell:
    u:int
    v:int
    orientation:int
    dephase:int
    forward:tuple
    reverse:tuple
    plus:tuple
    minus:tuple


@dataclass(frozen=True)
class Intertwiner:
    order:int
    selected_lags:tuple
    direct:tuple
    oriented:tuple
    plus:tuple
    minus:tuple
    signed:tuple
    cells:tuple
    envelope_sq:F
    active_rows:int
    active_cols:int
    rank_bound:int
    forward_frobenius_sq:F
    symmetric_frobenius_sq:F
    forward_bound_sq:F
    symmetric_bound_sq:F


def factor_intertwiner(trace,rail,order,excluded=()):
    """Exact lifted child-Hermitian trace at a declared prime-clock order.

    A cell at (u,v) records child phase e and port exponent -(uv)
    separately; multiplying by the actual bilinear port phase
    xi^(uv) restores exponent zero on every ordered factor mark.
    """
    m=trace.m;N=trace.N
    if order<1 or len(rail.fibers)!=N:
        raise ValueError("unmatched factors or order")
    ex=set(excluded)
    if any(not 1<=h<N for h in ex):raise ValueError("unpaid lag")
    target=[F(0)]*m;cells={}
    kept=tuple(h for h in range(1,N) if h not in ex)
    for h in kept:
        row=trace.coefficients[h]
        if not any(row):continue
        for e,x in enumerate(row):target[e]+=x
        for f in rail.fibers[h]:
            if not (f.forward or f.reverse or f.plus or f.minus):continue
            u,v=f.a%order,f.b%order
            assert (u*v)%order==h%order
            cell=cells.setdefault((u,v),[[F(0)]*m for _ in range(4)])
            for channel,w in enumerate((f.forward,f.reverse,f.plus,f.minus)):
                if w:
                    for e,x in enumerate(row):
                        if x:cell[channel][e]+=x*w
    sums=[[F(0)]*m for _ in range(4)]
    records=[];sq=F(0);frob=F(0);symfrob=F(0)
    H=isqrt(N-1);small={a%order for a in range(1,H+1)}
    for (u,v),channels in sorted(cells.items()):
        orient=u*v%order;dephase=(-orient)%order
        assert (orient+dephase)%order==0
        a,b,p,n=channels
        for e in range(m):
            assert p[e]-n[e]==(a[e]+b[e])/2
        for i,c in enumerate(channels):
            for e,t in enumerate(c):sums[i][e]+=t
        sq+=sum(a)**2  # triangle envelope for each child Fourier mode
        lam=m*a[0]-sum(a);mu=m*(p[0]-n[0])-sum(x-y for x,y in zip(p,n))
        frob+=lam*lam;symfrob+=mu*mu
        # h<=N-1 implies a_factor<=H OR b_factor<=H.
        assert u in small or v in small
        records.append(MatrixCell(u,v,orient,dephase,*map(tuple,channels)))
    a,b,p,n=tuple(map(tuple,sums));target=tuple(target)
    assert a==b==tuple(x-y for x,y in zip(p,n))==target
    score=lambda t:m*t[0]-sum(t)
    assert score(target)==sum(trace.signed[h] for h in kept)
    assert score(p)-score(n)==score(target)
    nr,nc=len({u for u,v in cells}),len({v for u,v in cells})
    rank=min(order,nr,nc,2*H)
    # Primitive Fourier matrix has spectral norm sqrt(order); the
    # dephased matrix is supported on the union of H rows and H columns.
    fbound=order*rank*frob;sbound=order*rank*symfrob
    assert score(target)**2<=min(fbound,sbound)
    return Intertwiner(order,kept,target,a,p,n,
        (score(target),score(a),score(p),score(n)),tuple(records),sq,
        nr,nc,rank,frob,symfrob,fbound,sbound)


def native_intertwiner(o,trace,rail,port,excluded=()):
    """Authenticate the clock phase using the actual port's ratio labels."""
    if trace.N!=o.N or port not in o.ports:raise ValueError("wrong native port")
    r=port.order;p=port.p
    start=port.label(o.start);inv=pow(start,-1,p)
    phase=[]
    for h in range(1,o.N):
        ratio=port.label(o.start+h)*inv%p
        assert ratio==pow(16,h%r,p)
        phase.append((h,h%r,ratio,ratio==1))
    out=factor_intertwiner(trace,rail,r,excluded)
    for c in out.cells:
        assert pow(16,c.orientation+c.dephase,p)==1
    return out,tuple(phase)


def row_inner(r,k,u,v):
    """Integer geometric-sum certificate for Fourier rows, arbitrary modulus.

    Preserve nonunit frequency k; row Gram entry is r or 0.
    """
    if r<1:raise ValueError("positive order")
    step=k*(u-v)%r;g=gcd(step,r);period=r//g
    # Exponents of the row inner product visit every subgroup point g times.
    counts=Counter(step*b%r for b in range(r))
    assert counts==Counter({g*i:g for i in range(period)})
    return (r if period==1 else 0),tuple(sorted(counts.items()))


def rectangular_control(r,k=1):
    """Uniform independent factors vs phase-aligned coherent coupling."""
    if r<1:raise ValueError("positive order")
    hist=Counter(k*u*v%r for u in range(r) for v in range(r))
    # Sum over v cancels unless r divides k*u.
    expected=F(gcd(r,k),r)
    zero_rows=sum((row_inner(r,k,u,0)[0] for u in range(r)),0)
    assert F(zero_rows,r*r)==expected
    # aligned D_uv=xi^(-kuv)/r^2: every consecutive exponent is zero.
    aligned=Counter((k*u*v-k*u*v)%r for u in range(r) for v in range(r))
    assert aligned==Counter({0:r*r})
    return expected,F(1),tuple(sorted(hist.items())),tuple(sorted(aligned.items()))


def gauge_debt_bound(rail):
    """Uniform rational bound on the negative hyperbolic leg.

    For positive shapes, coefficients ratio <=(max/min)^Omega(n).
    No assertion that a small gauge debt makes the selected lag sum small.
    """
    N=len(rail.fibers)-1
    a=rail.alpha;b=1-a
    if min(a,b)<=0:raise ValueError("strictly positive shapes for bound")
    R=(max(a,b)/min(a,b))**(N.bit_length()-1)
    rho=(R-1)/(R+1);bound=rho*rho/(1-rho*rho)
    assert 0<=rho<1
    debt=tuple(sum(x.minus for x in row) for row in rail.fibers[1:])
    assert all(0<=q<=bound for q in debt)
    return rho,bound,debt


def nonreturn_control(r):
    """Rank-one nonreturn support; phase alignment can erase cancellation.

    Abstract comparator, not a native selected tape.
    """
    if r<2:raise ValueError("nontrivial order")
    # u=1, v=1..r-1, all primitive clock phases nonreturn. Untwisted
    # constant row has sum -1/(r-1) at a primitive root; dephased
    # phase-aligned row gives total 1. Geometric sum is exact.
    untwisted=tuple((v,F(1,r-1)) for v in range(1,r))
    aligned=tuple((v,(-v)%r,F(1,r-1)) for v in range(1,r))
    assert all((v+s)%r==0 for v,s,w in aligned)
    return F(-1,r-1),F(1),F(1,r-1),untwisted,aligned

"""Bernoulli coded apertures on the paid BBP/Gamma circle.

Haar formulas and historical-grid bounds are not selected-origin theorems.
All finite certificates below are exact rational or certified intervals.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, ceil, floor, prod
from itertools import combinations

from observational_succ.talisman_redistribution import merge_count
from observational_succ.talisman_realization import lanes, newton_tail
from observational_succ.talisman_activation import native_birth, energy_intervals
from observational_succ.talisman_extension import historical_conductor
from observational_succ.talisman_tensor import source_states
from observational_succ.duck_bbp import tail_interval
from observational_succ.talisman_overlap import prime


def saw(x):
    return F(x)%1-F(1,2)


def b2(x):
    x=F(x)%1
    return x*x-x+F(1,6)


def transfer_saw(m,y):
    if m<1 or not 0<=y<1:
        raise ValueError("transfer domain")
    return saw(y)/m


def wavefront(m,x):
    """Pointwise affine split; no statistical assumption on the entry."""
    if m<2:
        raise ValueError("radix")
    y=F(x)%1;digit=floor(m*y)
    inherited=saw(m*y)/m
    contrast=F(2*digit-m+1,2*m)
    assert saw(x)==inherited+contrast
    return digit,inherited,contrast


def bernoulli_overlap(a,b,u=0,v=0):
    """Haar integral of saw(ax+u) saw(bx+v), signed."""
    if min(a,b)<1:
        raise ValueError("positive integer frequencies")
    g=gcd(a,b);p=a//g;q=b//g
    return b2(q*F(u)-p*F(v))/ (2*p*q)


@dataclass(frozen=True)
class Mask:
    a:int
    alpha:F
    u:F=F(0)
    def __post_init__(self):
        if type(self.a)!=int or self.a<1 or not 0<self.alpha<F(1,2):
            raise ValueError("proper periodic aperture")
    def inside(self,x):
        # Closed arcs for exact grid and seam tests. Haar endpoints null.
        return abs(saw(self.a*F(x)+self.u+F(1,2)))<=self.alpha


def overlap(A,B):
    """Exact Haar intersection by signed four-corner Bernoulli transport."""
    cov=sum(s*t*bernoulli_overlap(A.a,B.a,A.u+s*A.alpha,B.u+t*B.alpha)
            for s in (-1,1) for t in (-1,1))
    mass=4*A.alpha*B.alpha+cov
    assert max(0,2*A.alpha+2*B.alpha-1)<=mass<=2*min(A.alpha,B.alpha)
    return mass,cov


def covariance_bound(A,B):
    """Conditional grid discrepancy; compare both orientations."""
    g=gcd(A.a,B.a)
    return min(F(g,B.a)*min(2*B.alpha,1-2*B.alpha),
               F(g,A.a)*min(2*A.alpha,1-2*A.alpha))


def independent_seam(A,B):
    """Independent rational breakpoint integration for small frequencies."""
    cuts={F(0),F(1)}
    for M in (A,B):
        for s in (-1,1):
            c=(s*M.alpha-M.u)%1
            cuts.update((j+c)/M.a for j in range(M.a))
    cuts=sorted(cuts)
    return sum((b-a for a,b in zip(cuts,cuts[1:]) if A.inside((a+b)/2) and B.inside((a+b)/2)),F(0))


@dataclass(frozen=True)
class Cut:
    s:int
    k:int
    run:int
    epsilon:F=F(1,64)
    def __post_init__(self):
        if self.s<0 or self.k<1 or self.run<1 or not 0<self.epsilon<F(1,30):
            raise ValueError("valid root-run cut")
    def mask(self):
        return Mask(15*self.k*16**self.s,15*self.epsilon/16**(self.run-1))


def sew(cuts):
    """Merge overlapping same-mode, same-epsilon chronological intervals.
    No merging merely adjacent disjoint runs or different epsilons.
    Returns compressed cuts and their original index groups.
    """
    cuts=tuple(cuts)
    if not cuts:
        raise ValueError("nonempty cuts")
    groups={}
    for i,c in enumerate(cuts):
        groups.setdefault((c.k,c.epsilon),[]).append((c.s,c.s+c.run-1,i))
    out=[]
    for (k,e),v in sorted(groups.items()):
        accum=[]
        for a,b,i in sorted(v):
            if accum and a<=accum[-1][1]:
                s,t,ids=accum[-1];accum[-1]=(s,max(t,b),ids+(i,))
            else:accum.append((a,b,(i,)))
        out.extend((Cut(a,k,b-a+1,e),ids) for a,b,ids in accum)
    return tuple(sorted(out,key=lambda z:(z[0].s,z[0].k,z[0].run,z[0].epsilon)))


def aligned_intersection(masks):
    """Exact common centered mask when unequal lattice centers cannot meet.
    None = no certificate by this criterion (not an empty intersection).
    """
    masks=tuple(masks)
    if not masks or any(F(m.u)%1 for m in masks):
        raise ValueError("centered masks only")
    for A,B in combinations(masks,2):
        if B.a*A.alpha+A.a*B.alpha>=gcd(A.a,B.a):
            return None
    g=gcd(*(m.a for m in masks));radius=min(m.alpha/m.a for m in masks)
    return Mask(g,g*radius)


def grid_screen(D,Q,residue,M,tail):
    """Historical-grid exact closed-arc possible/certain counts.
    Work in the image grid after multiplying by M.a, preserving multiplicity.
    """
    lo,hi=map(F,tail)
    if D<1 or Q<1 or D%Q or not 0<=residue<Q or lo>hi:
        raise ValueError("grid domain")
    L=D//Q;g=gcd(M.a,L);S=L//g
    off=(F(M.a*residue,D)+M.a*lo+M.u)%1;E=M.a*(hi-lo)
    def count(certain):
        a,b=(-M.alpha,M.alpha-E) if certain else (-M.alpha-E,M.alpha)
        if a>b:return 0,()
        if b-a>=1:return S,((0,S-1),)
        hits=[]
        for w in range(ceil(off-b),floor(off+F(S-1,S)-a)+1):
            hits.append((max(0,ceil(S*(a+w-off))),min(S-1,floor(S*(b+w-off)))))
        return merge_count(hits)
    p,pm=count(False);c,cm=count(True)
    assert c<=p<=S
    uniform_upper=min(L,g*(floor(2*M.alpha*S)+1))
    assert c*g<=uniform_upper
    return dict(D=D,Q=Q,residue=residue,mask=M,tail=(lo,hi),distinct=S,multiplicity=g,
                possible=p*g,certain=c*g,uniform_upper=uniform_upper,
                intervals=(pm,cm))


def joint_screen(D,Q,residue,cuts,tail):
    groups=sew(cuts);masks=tuple(c.mask() for c,_ in groups)
    M=aligned_intersection(masks)
    return dict(groups=groups,masks=masks,intersection=M,
                screen=None if M is None else grid_screen(D,Q,residue,M,tail),
                pairwise=tuple((i,j,*overlap(a,b)) for i,a in enumerate(masks)
                               for j,b in enumerate(masks) if i<j))


def native_joint(o,n,cuts,scaled=None):
    cuts=tuple(cuts)
    end=max(c.s+c.run-1 for c in cuts)
    if not o.start<=n<=n+end<=o.end:
        raise ValueError("unpaid joint cut")
    D=historical_conductor(o,n);native=F(o.scaled[n],o.D)*D
    assert native.denominator==1 and D%o.Q==0
    vals=source_states(o) if scaled is None else tuple(scaled)
    a=F(vals[n-o.start],o.D)*D
    if a.denominator!=1 or (int(a)-int(native))%o.Q:
        raise ValueError("nonhistorical origin")
    T=newton_tail(n,4);T2=tail_interval(n,end+12)
    tail=max(T.low,T2[0]),min(T.high,T2[1])
    x=(F(a,D)+tail[0],F(a,D)+tail[1])
    J=joint_screen(D,o.Q,int(native)%o.Q,cuts,tail)
    per=tuple(grid_screen(1,1,0,c.mask(),x) for c in cuts)
    selected=None if J["intersection"] is None else grid_screen(1,1,0,J["intersection"],x)
    if selected:
        assert selected["possible"]<=min(r["possible"] for r in per)
        assert selected["certain"]>=min(r["certain"] for r in per)
    return dict(n=n,entry=int(a),authentic=int(native),cuts=cuts,tail=tail,newton=T,
                paid_tail=T2,selected=selected,individual=per,joint=J)


def complementary_primes(B,D,Q):
    """Explicit disjoint 5 mod 8 factor lower bound on D_B/Q."""
    if B<1 or D%Q:
        raise ValueError("carrier domain")
    marks=[]
    for p in range(4*B+1,8*B+1):
        if p%8==5 and prime(p):
            n=(p-5)//8
            row=lanes(n)
            assert sum(row).denominator%p==0 and D%p==0 and Q%p!=0
            marks.append((p,n,row))
    P=prod(p for p,_,_ in marks)
    assert (D//Q)%P==0
    return P,tuple(marks)


def moderate_grid(Lc,h,N,tau,order=64):
    """Uniform upper fraction for completed mean-square >= tau on a
    translated historical grid. Bound valid for arbitrary exact offset.
    Rational certificate 4*(1+x/order)^(-order) >= 4*exp(-x).
    """
    tau=F(tau)
    if Lc<1 or h<1 or N<2 or not 0<tau<=1 or order<1:
        raise ValueError("moderate domain")
    g=gcd(Lc,h);S=Lc//g;d=16**(N-1)-1
    x=N*tau/4
    haar=min(F(1),4/(1+x/order)**order)
    grid=F(2*d+1,S)
    return dict(Lc=Lc,h=h,N=N,tau=tau,distinct=S,multiplicity=g,
                degree=d,haar_upper=haar,grid_debt=grid,upper=min(F(1),haar+grid))


def native_moderate(o,B,N,t,K,L,scaled=None,grid=4096,
                    thresholds=(F(1,2),F(3,4))):
    """Direct selected block mean-square bands and uniform candidate bound.
    Anchor all candidates at the historical entry at B, not a future grid.
    """
    if not 2<=L<=N or K<1 or not o.start<=B<=B+N-1+t<=o.end:
        raise ValueError("unpaid block")
    vals=source_states(o) if scaled is None else tuple(scaled)
    D=historical_conductor(o,B);assert D%o.Q==0
    Lc=D//o.Q;assert Lc%2==1
    P,primes=complementary_primes(B,D,o.Q)
    rows=tuple(native_birth(o,n,t,vals,4) for n in range(B,B+N))
    records=[]
    for i in range(0,N,L):
        j=min(i+L,N);rs=rows[i:j];l=j-i
        er=energy_intervals(tuple(r.completed for r in rs),K,grid)
        for k,eps,re,im,lo,hi in er[2]:
            marks=[]
            for tau in thresholds:
                m=None if l<2 else moderate_grid(Lc,k*16**(t+i),l,tau)
                if m:assert m["multiplicity"]==gcd(Lc,k)
                state="inside" if lo>=tau else ("outside" if hi<tau else "ambiguous")
                marks.append((tau,state,m))
            records.append((i,j,k,lo,hi,(eps,re,im),tuple(marks)))
    return dict(B=B,N=N,t=t,K=K,L=L,D=D,Q=o.Q,Lc=Lc,P=P,prime_marks=primes,
                rows=rows,records=tuple(records))

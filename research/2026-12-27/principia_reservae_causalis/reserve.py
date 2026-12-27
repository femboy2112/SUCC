"""Exact first passage of signed debt before strict seed descent.

A finite frontier compiler, not a universal termination theorem.
All path ordering, marks, carries, and deck quotients survive.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from pathlib import Path
from itertools import count
from heapq import heappush, heappop
from functools import lru_cache
import importlib.util
import sys

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("reserve_orientation",HERE.parents[1]/"2026-12-26/principia_orientationis_mixtae/orientation.py")
OM=importlib.util.module_from_spec(spec);sys.modules[spec.name]=OM;spec.loader.exec_module(OM)
RT,GT,FR,GC,DT=OM.RT,OM.GT,OM.FR,OM.GC,OM.DT
PP=GT.PP

def ceildiv(a,b):
    assert b>0
    return -((-a)//b)

@lru_cache(maxsize=None)
def horizon(k,m=3):
    """Last possible turn of first reserve-k passage before any strict descent.
    Both necessary product envelopes apply to the preceding prefix.
    """
    if type(k) is not int or k<1 or type(m) is not int or m<3:raise ValueError("positive reserve and floor>=3")
    # r_i<=k-1 until first passage; immediate descent or hit by h.
    # n<k-1: r_i<=i and the shifted exponent V-n>=0.
    b=Q(4*m,3*m+1);g=Q(3*(m+1),2*(2*m+1));R=Q(2*m+1,m+1)
    assert b>1 and g<1
    n=k-1
    while b**n<=2**(k-1) and g**n*R**(k-1)>=1:
        n+=1
    return n

@dataclass(frozen=True)
class Node:
    word: object
    mark: object
    lo: int
    hi: int | None
    @property
    def r(self):return 2*self.mark.n-self.mark.V
    @property
    def first(self):return 2*self.word.source(self.lo)+1
    def contains(self,x):
        if x%2!=1 or x<self.first:return False
        q,rem=divmod((x-1)//2-self.word.U,self.word.P)
        return not rem and q>=self.lo and (self.hi is None or q<=self.hi)
    def count(self,X):
        hi=(X-1-2*self.word.U)//(2*self.word.P)
        if self.hi is not None:hi=min(hi,self.hi)
        return max(0,hi-self.lo+1)

def root(m=3,cap=None):
    if type(m) is not int or m<3:raise ValueError("floor>=3")
    return Node(PP.Word(),GT.Mark(),ceildiv(m-1,2),None if cap is None else (cap-1)//2)

def extend(z,a):
    """Diagonally transport interval through native Oily-Macaroni extension."""
    w,birth,_=z.word.extend(a);d=2**a
    mark=z.mark.then(GT.Mark.step(a))
    assert w.C==mark.C and w.P==mark.P and w.H==mark.H
    lo=max(0,ceildiv(z.lo-birth,d))
    hi=None if z.hi is None else (z.hi-birth)//d
    # Same original source, not current-state threshold.
    slope=w.H-w.P;intercept=w.W-w.U
    if slope>0:lo=max(lo,ceildiv(-intercept,slope))
    elif slope<0:
        h=intercept//(-slope)
        hi=h if hi is None else min(hi,h)
    elif intercept<0:return None
    if hi is not None and lo>hi:return None
    return Node(w,mark,lo,hi)

def children(z):
    # No-descent prefix has r>0, so a<=r+1. At root a=1 only.
    for a in range(1,z.r+2):
        u=extend(z,a)
        if u is not None:
            assert u.first>=z.first and u.r>=1
            yield u

def frontier(k,m=3,cap=None):
    """Complete disjoint first-hit cylinders, optionally clipped to finite source cap."""
    h=horizon(k,m);z=root(m,cap);stack=[z] if z.hi is None or z.lo<=z.hi else []
    while stack:
        z=stack.pop()
        if z.r==k:
            yield z
        else:
            assert z.r<k and z.mark.n<h
            stack.extend(children(z))

def minimum(k,m=3):
    """Exact minimum by source-ordered branch and bound, no bounded scan assumption."""
    h=horizon(k,m);serial=count();todo=[];z=root(m)
    heappush(todo,(z.first,next(serial),z));visited=0
    while todo:
        _,_,z=heappop(todo);visited+=1
        if z.r==k:return z,visited
        assert z.r<k and z.mark.n<h
        for c in children(z):heappush(todo,(c.first,next(serial),c))
    raise AssertionError("nonempty: arbitrarily large all-one cylinders")

def literal(x,k,m=3):
    """Independent integer orbit, exact horizon; stops at first descent or debt hit."""
    if x<m or x%2!=1:raise ValueError("positive odd seed above floor")
    y=x;r=0;word=[];states=[x]
    for i in range(4*k):
        p=3*y+1;a=(p&-p).bit_length()-1;y=p>>a
        r+=2-a;word.append(a);states.append(y)
        if y<x:return False,tuple(word),tuple(states)
        if r==k:return True,tuple(word),tuple(states)
    raise AssertionError("proved horizon exhausted")

def direct_interval(labels,m=3,cap=None):
    """Independent prefix affine inequalities and modular inversion, no PP.extend."""
    P=H=1;C=0;upper=cap
    for a in labels:
        C=3*C+P;P*=2**a;H*=3
        if P>H:
            b=C//(P-H);upper=b if upper is None else min(b,upper)
    t=(P-C)*pow(H,-1,2*P)%(2*P)
    assert t%2
    lo=max(0,ceildiv(m-t,2*P));hi=None if upper is None else (upper-t)//(2*P)
    return t,2*P,lo,hi

def r2(x):
    v=x+1
    return (v&-v).bit_length()-2

def v3(n):
    r=0
    while n%3==0:n//=3;r+=1
    return r

def renewal(states,word):
    """Run fuel r2 and ternary mark v3(x+1); exact chronological reset tape."""
    acc=0;out=[]
    for x,y,a in zip(states,states[1:],word):
        r,s=r2(x),r2(y);t,u=v3(x+1),v3(y+1)
        delta=2-a;injection=0 if a==1 else s-(a-2)
        assert delta+s-r==injection
        if a==1:
            assert r>=1 and s==r-1 and u==t+1 and 2*(y+1)==3*(x+1)
        else:
            assert r==0
            assert 2**a*(y+1)==3*x+1+2**a
            if a%2==0:assert u==0
            else:assert u>=1
        acc+=injection
        out.append((r,s,t,u,injection))
    assert sum(2-a for a in word)+r2(states[-1])-r2(states[0])==acc
    return out

def free_recharge(k):
    """Positive actual above-seed word (1,2,1^(k-1)), k=5 mod 6."""
    if k<5 or k%6!=5:raise ValueError("k=5 mod6")
    x=4*(2**(k+1)-1)//9-1
    hit,w,states=literal(x,k)
    assert hit and w==(1,2)+(1,)*(k-1) and states[2]==2**k-1
    assert r2(states[1])==0 and r2(states[2])==k-1
    return x,w,states

def authenticate(z,x=None,row=None):
    """Native complete mark/event, Gamma inverse, masked Talisman carry, Fibonacci coordinates."""
    if x is None:x=z.first
    assert z.contains(x)
    w=z.word.labels;n=len(w)
    q=(x-(2*z.word.U+1))//(2*z.word.P)
    e=DT.event(w,q)
    assert e.states[0]==x and all(y>=x for y in e.states)
    hist=OM.prefix_history(x,n);assert hist["event"]==e and hist["word"]==w
    assert hist["E"]==34*z.r-13*n
    assert GT.address(z.mark)["x"]==2*z.word.U+1
    gamma=OM.gamma(hist)
    rr=[2-a for a in w];grossB=[5*(a==1) for a in w];grossF=[5*max(a-2,0) for a in w]
    ms=hist["marks"][1:]
    raw=dict(r=rr,b=grossB,f=grossF,d=[5*t for t in GC.apply(1,Q(1),rr)],
             q=[((x-1)//2-GT.address(m)["U"])//m.P for m in ms],
             U=[GT.address(m)["U"] for m in ms],W=[GT.address(m)["W"] for m in ms],
             C=[m.C for m in ms],x=list(e.states[1:]),
             V=[m.V for m in ms],P=[m.P for m in ms],H=[m.H for m in ms],
             F0=[m.F0 for m in ms],E=[55*m.n-34*m.V for m in ms],
             L=[3*m.V+2*m.n for m in ms],L1=[5*m.V+3*m.n for m in ms],
             B=GC.apply(1,Q(1),grossB),F=GC.apply(1,Q(1),grossF))
    raw["T"]=[b+f for b,f in zip(raw["B"],raw["F"])]
    assert raw["d"]==[b-f for b,f in zip(raw["B"],raw["F"])]
    renew=renewal(e.states,w)
    raw.update(b2=[r[1] for r in renew],c3=[r[3] for r in renew],J=[r[-1] for r in renew])
    for k,lane in raw.items():
        filtered=GC.apply(Q(3,2),Q(2,7),lane)
        assert GC.apply(Q(-3,2),Q(2,7),filtered)==lane
    assert raw["d"][-1]==5*z.r and gamma["E"][-1]==34*z.r-13*n
    for i,m in enumerate(ms):
        assert raw["d"][i]*34==5*(gamma["E"][i]+13*m.n)
        assert raw["q"][i]>=0
        f=FR.coordinates(m.n,m.V,9)
        assert f["D"]==55*m.n-34*m.V
    if row is not None:
        RT.ports(w,q,row)
        for lane in raw.values():
            for val in lane:
                val=int(val);bound=abs(val)
                port=FR.DB.masked_seam(val,bound,row,81*143,(2*bound).bit_length()+1)
                assert port["decoded"]==val
    return dict(event=e,raw=raw,gamma=gamma,renewal=renew)

def asymptotic_density(k):
    """Exact natural odd-source density: unbounded q fibres only.
    DP counts deficient words by their exact rank, not fixed-integer probabilities.
    """
    if type(k) is not int or k<1:raise ValueError("positive level")
    states={0:1};density=Q(0);hist=[]
    for n in range(1,3*k+1):
        nxt={};hits=0
        for r,count in states.items():
            for a in range(1,r+2):
                rr=r+2-a;V=2*n-rr;P=2**V
                if P>3**n:continue
                if rr==k:hits+=count
                else:nxt[rr]=nxt.get(rr,0)+count
        if hits:density+=Q(hits,2**(2*n-k))
        hist.append((n,hits));states=nxt
        if not states:break
    assert not states
    bound=3*k*Q(12500,13824)**k
    assert density<=bound
    return density,hist

def density_by_frontier(k,m=3):
    """Full carry enumeration for small levels, independent of rank DP."""
    nodes=list(frontier(k,m))
    infinite=[z for z in nodes if z.hi is None]
    finite=[z for z in nodes if z.hi is not None]
    assert all(z.hi is None or z.hi>=z.lo for z in nodes)
    return dict(density=sum((Q(1,z.word.P) for z in infinite),Q(0)),
                finite_fibres=len(finite),infinite_fibres=len(infinite),
                finite_seeds=sum(z.hi-z.lo+1 for z in finite),
                max_finite_seed=max((2*z.word.source(z.hi)+1 for z in finite),default=None))

def uniform_carry_constants():
    """Exact rational constants for origin occupancy refinement of old C-0366."""
    assert 3**17<2**27
    # With log2(3)<27/17, two positive exponent margins after target X^-1/25.
    gap1=1-Q(3,5)*Q(27,17)-Q(1,25)
    gap2=Q(13,20)-Q(1,25)-Q(10,17)
    assert gap1*256>1 and gap2*256>1
    # Markov binomial tail at s>=3N/5, t=3/2, 40th-power comparison.
    t=Q(3,2)
    assert ((1+t)/2)**40/t**24<Q(1,2)
    assert 2**256<128**40 # trivial occupancy for smaller dyadic windows
    assert Q(64,63)**40<2 # geometric tail inverse bounded by 64
    return dict(N0=256,large_occupancy=3,all_occupancy=128,
                all_harmonic_cap=32768,large_harmonic_cap=768,
                gap1=gap1,gap2=gap2)

def finite_origin_lamp(N):
    """Exact finite calibration; not a witness of a hypothetical injective orbit."""
    if not 1<=N<=18:raise ValueError("finite diagnostic depth 1..18")
    X=2**N;odd_hist=[0]*(N+1);max_c=0
    # Shortcut map, directly simulate each residue and its full integer carry.
    for x in range(1,X+1):
        y=x;s=0;C=0
        for j in range(N):
            if y%2:s+=1;C=3*C+2**j;y=(3*y+1)//2
            else:y//=2
        assert X*y==3**s*x+C and 0<=C<=3**N-X
        max_c=max(max_c,C);odd_hist[s]+=1
    from math import comb
    assert odd_hist==[comb(N,s) for s in range(N+1)]
    heavy=sum(odd_hist[s] for s in range(N+1) if 5*s>3*N)
    assert heavy**40<=2**(39*N)
    return dict(N=N,X=X,heavy=heavy,max_c=max_c)

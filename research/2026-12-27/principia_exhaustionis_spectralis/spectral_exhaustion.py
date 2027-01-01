"""Exact anchored spectral exhaustion on the MC/RP marked Pascal tree.

An anchor is the least actual source of a nonempty SAFE cell, not
necessarily its residue representative before the floor restriction.
All coordinates below use accelerated odd time. No root cut in affine marks.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from pathlib import Path
from math import ceil
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"principia_mensurae_continuae"))
from continuum import (gamma, paid_turns, first_birth, bucket, carry, Signal,
                       OddCylinder, safe_interval, safe_extremal, survivor_cells,
                       reciprocal_bounds, survivor_mass, points_through)
sys.path.pop(0)

RHO=Q(24,25)
assert Q(21,34)**34*Q(55,42)**55<RHO**34

@dataclass(frozen=True)
class Cell:
    w: tuple
    first: int
    endpoint: int
    P: int
    H: int
    C: int
    B: int
    D: int
    count: int | None # number of source lifts, None for infinite
    @property
    def stride(self):return 2*self.P
    @property
    def n(self):return len(self.w)
    @property
    def V(self):return sum(self.w)
    def __post_init__(self):
        if (self.first<13 or self.first%2!=1 or self.endpoint<self.first
            or self.endpoint%2!=1 or self.count is not None and self.count<1):
            raise ValueError("nonempty safe positive odd cell required")
        if (any(type(a) is not int or a<1 for a in self.w) or self.C!=carry(self.w)
            or self.P!=2**self.V or self.H!=3**self.n or self.C!=self.B+self.D
            or self.D-self.B!=self.P-self.H or self.P*self.endpoint!=self.H*self.first+self.C):
            raise ValueError("inconsistent unwrapped affine mark")
    def source(self,k):
        if type(k) is not int or k<0 or self.count is not None and k>=self.count:
            raise ValueError("outside realized source interval")
        return self.first+self.stride*k
    def y(self,k):
        self.source(k)
        return self.endpoint+2*self.H*k
    def record(self):
        return dict(word=self.w,first=self.first,endpoint=self.endpoint,P=self.P,
                    H=self.H,C=self.C,B=self.B,D=self.D,count=self.count)
    @classmethod
    def from_native(cls,w,I):
        s=Signal.word(w)
        count=None if I["upper"] is None else I["upper"]-I["lower"]+1
        return cls(w,I["first"],I["endpoint"],s.P,s.H,s.C,s.B,s.D,count)

def origin(floor=13):
    if type(floor) is not int or floor<13:raise ValueError("floor>=13 required")
    a=floor+(1-floor)%2
    return Cell((),a,a,1,1,0,0,0,None)

@dataclass(frozen=True)
class Arc:
    parent: Cell
    child: Cell
    a: int
    q: int  # rebase in the PARENT deck
    def __post_init__(self):
        if self.a<1 or not 0<=self.q<2**self.a:
            raise ValueError("canonical child rebase required")
        p,c=self.parent,self.child
        if (c.w!=p.w+(self.a,) or c.first!=p.source(self.q)
            or c.P!=2**self.a*p.P or c.H!=3*p.H or c.C!=3*p.C+p.P
            or 2**self.a*c.endpoint!=3*p.y(self.q)+1):
            raise ValueError("incorrect marked child transport")
    @property
    def displacement(self):return self.parent.stride*self.q

def child(parent,a):
    """Direct local deck refinement, not a replay of safe_interval."""
    if type(a) is not int or a<1:raise ValueError("positive valuation required")
    n=parent.n+1;V=parent.V+a
    if 34*V>=55*n:return None # FR strict rank window for all safe prefixes
    m=2**a
    q=(2**(a-1)-(3*parent.endpoint+1)//2)*pow(3*parent.H,-1,m)%m
    if parent.count is not None and q>=parent.count:return None
    x=parent.first+parent.stride*q
    y=(3*(parent.endpoint+2*parent.H*q)+1)//m
    assert y%2==1 and m*y==3*parent.y(q)+1
    P=m*parent.P;H=3*parent.H;C=3*parent.C+parent.P
    B=(H+C-P)//2;D=(P+C-H)//2
    if y<x:return None # any later lift also unsafe if first is unsafe
    if bucket(n,V,C%H).carry!=C:return None
    stride=2*P
    count=None if parent.count is None else (parent.count-1-q)//m+1
    if P>H:
        upper=C//(P-H)
        if upper<x:return None
        cap=(upper-x)//stride+1
        count=cap if count is None else min(count,cap)
    return Arc(parent,Cell(parent.w+(a,),x,y,P,H,C,B,D,count),a,q)

def children(p):
    for a in range(1,(55*(p.n+1)-1)//34-p.V+1):
        s=child(p,a)
        if s is not None:yield s

def step(layer):
    """Disjoint labelled children, anchor births, deaths, and persistence."""
    arcs=[s for p in layer for s in children(p)]
    old={p.first:p for p in layer}; new={s.child.first:s for s in arcs}
    if len(old)!=len(layer) or len(new)!=len(arcs):
        raise AssertionError("non-disjoint anchors")
    born=[s for s in arcs if s.q>0]
    kept=[s for s in arcs if s.q==0]
    assert set(new)-set(old)=={s.child.first for s in born}
    assert set(new)&set(old)=={s.child.first for s in kept}
    dead=[old[x] for x in old if x not in new]
    return [s.child for s in arcs],born,dead,kept

def death_receipt(p):
    """An actual first lost anchor: descent or strict co-terminal carry."""
    x=p.first;y=p.endpoint
    z=3*y+1;m=z&-z;a=m.bit_length()-1;end=z//m
    P=m*p.P;H=3*p.H;C=3*p.C+p.P
    out=dict(parent=p.record(),a=a,y=end,P=P,H=H,C=C,
             B=(H+C-P)//2,D=(P+C-H)//2)
    assert P*end==H*x+C
    if end<x:
        out["reason"]="strict descent";return out
    b=bucket(p.n+1,p.V+a,C%H)
    assert b.carry>C
    e=(b.carry-C)//H
    rival=x-e
    assert rival>=1 and e>0 and e%2==0 and C+H*e==b.carry
    r=rival;states=[r]
    for v in b.word:
        z=3*r+1;assert z&-z==2**v;r=z//2**v;states.append(r)
    assert r==end
    out.update(reason="strict carry innovation",winner=b.word,rival=rival,
               winner_C=b.carry,displacement=e,winner_states=states)
    return out

def density(layer):return sum((Q(1,p.stride) for p in layer),Q())
def density_cap(n):return RHO**n/2

def length_proxy(layer,power=2):
    """Exact sum of inverse source strides (scaled by 2), all marks retained."""
    if type(power) is not int or power<2:raise ValueError("integer power>=2")
    return sum((Q(1,(2*c.stride)**power) for c in layer),Q())

def remainder_bound(layer,power=2):
    """Exact zeta integral majorant over non-anchor lifts."""
    if type(power) is not int or power<2:raise ValueError("integer power>=2")
    return Q(power,power-1)*length_proxy(layer,power)

def uniform_remainder(n,power=2):
    if n<0 or power<2:raise ValueError("valid depth/power")
    return Q(power,power-1)*Q(1,4**power)*Q(1,(2**power-1)**n)

def weight_bounds(xs,power=2,bits=80):
    """Outward rational dyadic sums of distinct actual anchor weights."""
    grid=2**bits;lo=hi=0
    for x in xs:
        v=Q(grid,(2*x-1)**power);lo+=v.__floor__();hi+=ceil(v)
    return Q(lo,grid),Q(hi,grid)

def lift_bounds(layer,power=2,terms=8,bits=80):
    grid=2**bits;lo=hi=0
    for p in layer:
        if p.count==1:continue
        count=None if p.count is None else p.count-1
        l,h=reciprocal_bounds(p.first+p.stride,p.stride,count,terms,power)
        lo+=(l*grid).__floor__();hi+=ceil(h*grid)
    return Q(lo,grid),Q(hi,grid)

def local_pgf(p,z):
    """Exact finite rational PGF at rational 0<z<1 (small exponents only)."""
    z=Q(z)
    if not 0<z<1:raise ValueError("real rational z in (0,1)")
    r=z**(2*p.stride)
    return z**(2*p.first-1)*(1 if p.count is None else 1-r**p.count)/(1-r)

def tail_fraction(p,z):
    """Conditional non-anchor mass of one cell (bounded by z^(2d))."""
    z=Q(z)
    if not 0<z<1:raise ValueError("real rational z in (0,1)")
    r=z**(2*p.stride)
    return r if p.count is None else (r-r**p.count)/(1-r**p.count)

def local_pgf_bounds(p,z,cap):
    """Uncapped cell PGF enclosure via small exponents plus global tail.

    For a far-away first point use a cap-dependent majorant instead of
    constructing an astronomically large rational power.
    """
    z=Q(z)
    if not 0<z<1 or cap<13:raise ValueError("valid aperture")
    if p.first>cap:return Q(),z**(2*cap+1)/(1-z**4)
    num=(cap-p.first)//p.stride+1
    if p.count is not None:num=min(num,p.count)
    q=z**(2*p.stride) if num>1 or p.stride<=cap else None
    low=z**(2*p.first-1) if num==1 else z**(2*p.first-1)*(1-q**num)/(1-q)
    if p.count==num:return low,low
    return low,low+z**(2*cap+1)/(1-z**4)

def deck_gamma(arcs):
    """Native chronology on a contiguous anchor lineage; no sewing by value."""
    if not arcs:raise ValueError("nonempty marked history")
    for a,b in zip(arcs,arcs[1:]):
        if a.child!=b.parent:raise ValueError("unsewn parent/child mark")
    impulses=[0]+[a.displacement for a in arcs]
    cumulative=gamma(impulses,1,1)
    assert tuple(cumulative)==(0,)+tuple(s.child.first-arcs[0].parent.first for s in arcs)
    assert gamma(cumulative,-1,1)==tuple(impulses)
    # Raw q alone never represents the physical source displacement.
    return dict(raw=impulses,cumulative=list(map(int,cumulative)),
                raw_q=[s.q for s in arcs],valuations=[s.a for s in arcs],
                marks=[arcs[0].parent.record()]+[a.child.record() for a in arcs])

def paid_deck(p,qs,d):
    """Talisman raw endpoint read requires n+d, quotient read only d.

    These are two separately supplied operands/menus, not free phase lifts.
    No bounded decoder is attempted unless 0<=q<3**d.
    """
    if d<1 or any(type(q) is not int or not 0<=q<3**d for q in qs):
        raise ValueError("strict quotient aperture required")
    raw=[p.y(q) for q in qs]
    baseline=p.endpoint
    rows=paid_turns(p.n+d,[baseline]+raw)
    turns=[Q(r["turn"]) for r in rows]
    for q,t in zip(qs,turns[1:]):
        assert ((t-turns[0])%1)==Q((2*q)%3**d,3**d)
        assert (int((t-turns[0])%1*3**d)*pow(2,-1,3**d))%3**d==q
    shallow=paid_turns(p.n,[baseline]+raw) if p.n else []
    if shallow:assert len({r["turn"] for r in shallow})==1
    return dict(raw=rows,quotient=paid_turns(d,qs),aliased=shallow,
                raw_epoch=first_birth(3,p.n+d),quotient_epoch=first_birth(3,d))

def all_one_control(n):
    """Actual hostile local contraction witness, even n>=4."""
    if n<4 or n%2:raise ValueError("even n>=4")
    x=2**(n+1)-1;y=2*3**n-1
    w=(1,)*n;s=Signal.word(w)
    c=Cell(w,x,y,s.P,s.H,s.C,s.B,s.D,None)
    # This particular child has exactly one 2, hence unique C mod 3^(n+1)
    # among rank words (span of all carry values strictly <3^(n+1)).
    out=child(c,2)
    assert out is not None and out.q==0 and out.child.first==x
    return out

"""Exact ramified Fibonacci wraps and actual Pascal seam innovation.

Three clocks are distinct: actual odd chronology, Fibonacci block index,
and paid Talisman birth epoch. No new source is silently prescribed.
"""
from fractions import Fraction as Q
from dataclasses import dataclass
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
RP=Path(__file__).resolve().parents[1]/"principia_reticuli_pascaliani"
sys.path.insert(0,str(RP))
from extremal_pascal import (carry, literal, meet, row, history, gamma,
                            gamma_gap, gamma_sectors, paid_ternary, safe_interval,
                            words, bucket, fibre,)
sys.path.remove(str(RP))
from observational_succ.ascensio_observers import first_birth

def v3(z):
    """Exact valuation of rational operand, None at zero."""
    z=Q(z)
    if not z:return None
    def ord3(a):
        r=0
        while a%3==0:a//=3;r+=1
        return r
    return ord3(z.numerator)-ord3(z.denominator)

def beta_depth(a,b):
    """v_(1-omega)(a+b omega), integral coefficients; None at zero."""
    if not a and not b:return None
    k=min(v3(z) for z in (a,b) if z)
    return 2*k+int((a//3**k+b//3**k)%3==0)

def residue(c,m):
    """Scalar subdeck of O-hat_beta; denominator must be a 3-unit."""
    c=Q(c)
    if m<0 or c.denominator%3==0:raise ValueError("invalid scalar 3-adic aperture")
    q=3**m
    return (c.numerator*pow(c.denominator,-1,q))%q

def covers(c,m):
    """Three typed lifts to C/(3^m O); scalar horizontal line."""
    c=Q(c);q=3**m;r=residue(c,m)
    return dict(m=m,q=q,r=r,arch=str(c%q),deck=str((-Q(r))%q),
                paired=str((c-r)%q))

def rational_order(turn,m):
    """Order of scalar rational point in C/(3^m O)."""
    from math import gcd
    z=Q(turn);q=3**m
    return q*z.denominator//gcd(abs(z.numerator),q*z.denominator)

F=((1,1),(1,0));I=((1,0),(0,1))
def matmul(A,B,m=None):
    C=tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    return C if m is None else tuple(tuple(x%m for x in r) for r in C)
def matpow(A,k,m=None):
    if k<0:raise ValueError("nonnegative power")
    R=I
    while k:
        if k&1:R=matmul(R,A,m)
        A=matmul(A,A,m);k//=2
    return R
def rank_period(m):
    if m<1:raise ValueError("positive depth")
    q=3**m;t=8*3**(m-1)
    assert matpow(F,t,q)==I
    for d in (2,3):
        if t%d==0:assert matpow(F,t//d,q)!=I
    return t

@dataclass(frozen=True)
class Mark:
    n:int=0
    V:int=0
    C:int=0
    @property
    def P(self):return 2**self.V
    @property
    def H(self):return 3**self.n
    @property
    def B(self):return (self.H+self.C-self.P)//2
    @property
    def D(self):return (self.P+self.C-self.H)//2
    @property
    def c(self):return Q(self.C,self.P)
    @property
    def h(self):return Q(self.H,self.P)
    def then(self,v):
        return Mark(self.n+v.n,self.V+v.V,v.H*self.C+self.P*v.C)
    @classmethod
    def word(cls,w):
        return cls(len(w),sum(w),carry(w))
    def packed(self):
        assert self.B+self.D==self.C and self.D-self.B==self.P-self.H
        return dict(n=self.n,V=self.V,P=self.P,H=self.H,C=self.C,
                    B=self.B,D=self.D,c=str(self.c),h=str(self.h))

def fibonacci_blocks(K,A=(1,),B=(2,)):
    if K<2 or not A or not B:raise ValueError("two nonempty seeds")
    ww=[(),tuple(A),tuple(B)]
    mm=[Mark(),Mark.word(A),Mark.word(B)]
    for _ in range(3,K+1):
        ww.append(ww[-1]+ww[-2]);mm.append(mm[-1].then(mm[-2]))
    return ww,mm

def quarter_commutator(a,b):
    ab=a.then(b);ba=b.then(a)
    return ab.C-ba.C,ab.c-ba.c

def limit_bracket(mm,k):
    """Exact FR-06 geometric tail, no floating approximations."""
    if k<6 or k>=len(mm):raise ValueError("k>=6 within standard Fib tape")
    c,h=mm[k].c,mm[k].h
    assert mm[k-1].h<1
    upper=c+Q(842,13)*h/(1-mm[k-1].h)
    return c,upper

def reverse_prefix_carry(c,a):
    c=Q(c)
    if a not in (1,2) or (2**a*residue(c,1)-1)%3:
        raise ValueError("nonminimal or incompatible reverse letter")
    return (2**a*c-1)/3

def seam_profile(w,u):
    """Unique finest synchronous rank cuts. Raw transported operands retained."""
    w,u=tuple(w),tuple(u)
    if len(w)!=len(u) or sum(w)!=sum(u):raise ValueError("same rank required")
    n,V=len(w),sum(w)
    cuts=[0];v=z=0;terms=[]
    for j,(a,b) in enumerate(zip(w,u),1):
        v+=a;z+=b
        if v!=z:continue
        i=cuts[-1];cuts.append(j)
        A,B=Mark.word(w[i:j]),Mark.word(u[i:j])
        d=B.C-A.C
        term=d*2**sum(w[:i])*3**(n-j)
        terms.append(dict(i=i,j=j,Vpre=sum(w[:i]),suffix=n-j,
                          w=w[i:j],u=u[i:j],C_w=A.C,C_u=B.C,
                          delta=d,transport=term,depth=v3(term)))
    assert cuts[-1]==n
    total=sum(t["transport"] for t in terms)
    assert total==carry(u)-carry(w)
    depths=[t["depth"] for t in terms if t["depth"] is not None]
    low=min(depths) if depths else None
    units=[] if low is None else [t["transport"]//3**low for t in terms]
    # For a cancelling leading layer the additive residue, not just |term|, matters.
    if low is not None and len([d for d in depths if d==low])==1:
        assert v3(total)==low
    merged=total%3**n==0
    assert merged==(meet(w,u) is not None)
    # Backwards cut-displacement relay, independent of actual common y.
    # delta_j=x_w(j)-x_u(j). Start at common terminal; price each cut.
    delta=0;relay=[];closed=True
    for t in reversed(terms):
        Pblock=2**sum(t["w"]);Hblock=3**(t["j"]-t["i"])
        numerator=Pblock*delta+t["delta"]
        if numerator%Hblock:
            closed=False;relay.append(dict(i=t["i"],j=t["j"],out=delta,
                                         numerator=numerator,H=Hblock,closed=False))
            break
        d0=numerator//Hblock
        assert d0%2==0
        relay.append(dict(i=t["i"],j=t["j"],out=delta,
                          numerator=numerator,H=Hblock,enter=d0,closed=True))
        delta=d0
    assert closed==merged
    if merged:
        assert delta==total//3**n
        nonzero=[t for t in terms if t["delta"]]
        if nonzero:
            t=nonzero[-1]
            assert v3(t["delta"])>=t["j"]-t["i"]
    raw=[0]+[t["transport"] for t in terms]
    tape=gamma(raw,1,1);assert gamma(tape,-1,1)==tuple(raw)
    assert tape[-1]==total
    return dict(w=w,u=u,n=n,V=V,cuts=cuts,terms=terms,total=total,
                depth=v3(total),low=low,units=units,merged=merged,
                displacement=total//3**n if merged else None,
                seam_gamma=list(map(str,tape)),relay=relay,relay_closed=closed)

def priced_splice(p,w,u,s=()):
    """Same-clock block replacement after a fixed prefix and before common suffix."""
    p,w,u,s=map(tuple,(p,w,u,s))
    if len(w)!=len(u) or sum(w)!=sum(u):raise ValueError("same block rank required")
    L,R=p+w+s,p+u+s
    d=carry(u)-carry(w);H=3**(len(p)+len(w))
    ok=(d%H==0)
    assert ok==(meet(L,R) is not None)
    gap=2**sum(p)*d
    return dict(p=p,w=w,u=u,s=s,d=d,depth=v3(d),required=len(p)+len(w),
                intersects=ok,source_displacement=gap//H if ok else None,
                total_delta=gap*3**len(s))

def candidate_innovation(x,w,u):
    """Actual same-rank candidate > incumbent => forced positive innovation."""
    w,u=tuple(w),tuple(u)
    if not w or len(w)!=len(u) or sum(w)!=sum(u):raise ValueError("nonempty equal rank")
    old=row(x,w[:-1]);end=row(x,w)
    H,P=end["H"],end["P"]
    C=carry(u)
    if (C-end["C"])%H:raise ValueError("candidate terminal mismatch")
    incumbent=3*old["M"]+old["P"]
    increment=(C-incumbent)//H
    assert (C-incumbent)%H==0
    # Full signed bound must be proved from exact integer inputs, not inferred
    # from an aliased mask. Candidate source is positive by terminal-cylinder theorem.
    candidate_source=x-(C-end["C"])//H
    assert literal(candidate_source,u)[-1]==end["y"]
    assert end["displacement"]-old["displacement"]>=max(0,increment)
    return dict(old=old,end=end,candidate=u,candidate_C=C,
                incumbent_C=incumbent,candidate_source=candidate_source,
                lower_innovation=max(0,increment),
                exact_innovation=end["displacement"]-old["displacement"],
                source_relative_cap=x-1,
                raw_depth_needed=end["n"]+ternary_digits(x-1))

def ternary_digits(bound):
    if bound<0:raise ValueError("nonnegative bound")
    d=0
    while 3**d<=bound:d+=1
    return d

def exact_gap_phase(r,d):
    """Known nonnegative extremal gap c*−c, reconstructed from deep integer masks.

    Arithmetic calculation, not a paid raw Talisman reading.
    """
    H,P=r["H"],r["P"];n=r["n"];q=3**(n+d)
    a=residue(Q(r["C"],P),n+d);b=residue(Q(r["M"],P),n+d)
    delta=(b-a)%q
    assert delta%H==0
    e=(delta//H*P)%3**d
    assert e==r["displacement"]%3**d
    return dict(n=n,d=d,raw_depth=n+d,selected=a,winner=b,
                quotient=delta//H,displacement_residue=e,
                paid_raw=False,required_birth=first_birth(3,n+d) if n+d else None)


def fixed_relay(w,u,h,source_cap):
    """Repeated rank-matched block relay: exact finite-source rigidity bound."""
    w,u=tuple(w),tuple(u)
    if len(w)!=len(u) or sum(w)!=sum(u) or not w or h<1 or source_cap<1:
        raise ValueError("positive repeated equal-rank blocks and source cap")
    a,b=Mark.word(w),Mark.word(u)
    d=b.C-a.C;g=a.H-a.P
    assert g!=0
    fixed=Q(d,g)
    bound=max(abs(d),abs(g*(source_cap-1)-d))
    forced=a.P**h>bound
    feasible_fixed=fixed.denominator==1 and fixed.numerator%2==0 and 0<=fixed<=source_cap-1
    return dict(w=w,u=u,h=h,P=a.P,H=a.H,delta=d,g=g,fixed=str(fixed),
                cap=source_cap,bound=bound,modulus=a.P**h,
                forced=forced,forbidden=forced and not feasible_fixed)


def relay_family(h):
    """Infinite safe rank-resonance family (moving source, not fixed-source proof)."""
    if h<1:raise ValueError("positive preload count")
    W=(1,)*8+(2,6,1)
    U=(3,)+(1,)*5+(2,2,1,1,3)
    assert len(W)==len(U)==11 and sum(W)==sum(U)==17
    w=(1,2)*h+W;u=(2,1)*h+U
    M,N=Mark.word(w),Mark.word(u)
    assert N.C-M.C==2*M.H
    f=meet(w,u);assert f is not None and f["x"]-f["z"]==2
    assert all(2**sum(w[:i])<=3**i for i in range(1,len(w)+1))
    p=seam_profile(w,u)
    assert all(t["enter"]==2 for t in p["relay"])
    X,Y=f["x"],f["z"]
    return dict(h=h,w=w,u=u,fibre=f,mark=M.packed(),rival=N.packed(),
                x=X,z=Y,selected=literal(X,w),rival_states=literal(Y,u),
                seam=p,relay_fixed=fixed_relay((1,2),(2,1),h,X))

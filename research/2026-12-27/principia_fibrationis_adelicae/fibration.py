"""Exact adelic windows and least-component-source counterexample forms."""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd
from pathlib import Path
import sys
GB=Path(__file__).resolve().parents[1]/"principia_gradationis_bipolaris"
sys.path.insert(0,str(GB))
from gradation import (Signal,actual_step,check,chi,v,phases,gamma_sectors,
                       gamma_receipt,decode_terminal,paid_ternary,point,a0)
sys.path.remove(str(GB))

def ceildiv(a,b):
    return -((-a)//b)

def s_norm(x):
    """Product of the three native norms; reject non-S-integral rationals."""
    x=Q(x)
    if not x:return Q()
    d=x.denominator
    for p in (2,3):
        while d%p==0:d//=p
    if d!=1:raise ValueError("not Z[1/6]")
    N=abs(x)*Q(2)**(-v(x,2))*Q(3)**(-v(x,3))
    assert N.denominator==1 and N>=1
    return N

def crt(r,b,t,m):
    if b<0 or m<0:raise ValueError("nonnegative depths")
    A,B=2**b,3**m
    return (r+A*((t-r)*pow(A,-1,B)%B))%(A*B),A*B

def window(lo,hi,r,b,t,m):
    """Exact integer pullback of a closed real interval and two finite masks.
    Empty or all candidates represented by one finite index interval.
    """
    lo,hi=Q(lo),Q(hi);c,M=crt(r,b,t,m)
    L=-((-(lo-c)/M).__floor__());U=((hi-c)/M).__floor__()
    return dict(r=c,M=M,L=L,U=U,count=max(0,U-L+1),
                first=None if L>U else c+M*L,last=None if L>U else c+M*U)

def zero_gate(x,w,b,m,upper):
    """Certify root from actual endpoint mask + independently DECLARED real bound.
    Reject invalid bound; acceptance uses strict quantized separation.
    """
    check(x)
    if b<0 or m<0:raise ValueError("nonnegative depths")
    s=Signal.word(w);s.native()
    k=(x-1)//2;end=Q(s.H*k+s.B,s.P)
    if end.denominator!=1 or end<0:raise ValueError("unrealized word")
    states=decode_terminal(w,2*int(end)+1)
    if states[0]!=x:raise ValueError("wrong source")
    e=Q(k)+Q(s.B,s.H);M=2**b*3**m
    limit=Q(s.P*M,s.H);upper=Q(upper)
    if upper<abs(e):raise ValueError("invalid real upper bound")
    mask=(int(end)%M==0);accepted=mask and upper<limit
    assert not accepted or end==0
    return dict(x=x,w=w,P=s.P,H=s.H,C=s.C,B=s.B,D=s.D,endpoint=states[-1],
                e=str(e),mask=mask,limit=str(limit),upper=str(upper),accepted=accepted)

@dataclass(frozen=True)
class Deck:
    s:Signal
    U:int
    W:int
    @property
    def P(self):return self.s.P
    @property
    def H(self):return self.s.H
    def row(self):return dict(w=self.s.w,U=self.U,W=self.W,P=self.P,H=self.H,
                             C=self.s.C,B=self.s.B,D=self.s.D,grade=self.s.V%2)

@lru_cache(maxsize=50000)
def deck(w):
    s=Signal.word(w);U=(-s.B*pow(s.H,-1,s.P))%s.P
    W=(s.H*U+s.B)//s.P
    assert 0<=W<s.H and s.P*W==s.H*U+s.B
    return Deck(s,U,W)

def bounded_words(n):
    """All positive n-letter words with total valuation <=2n-1."""
    if n<1:return
    def rec(k,B,prefix):
        if not k:
            yield prefix;return
        for a in range(1,B-k+2):yield from rec(k-1,B-a,prefix+(a,))
    yield from rec(n,2*n-1,())

@lru_cache(None)
def bank(n):
    """For each terminal half-coordinate mod 3^n, two exact minimizers.
    q=0 chooses least U; q>=1 chooses lex least (P,U).
    Only needed to find an ancestor strictly smaller than endpoint.
    """
    bins={}
    for w in bounded_words(n):
        d=deck(w);a,b=bins.get(d.W,(d,d))
        if (d.U,d.P,d.s.w)<(a.U,a.P,a.s.w):a=d
        if (d.P,d.U,d.s.w)<(b.P,b.U,b.s.w):b=d
        bins[d.W]=(a,b)
    return bins

def minimum_exact_depth(y,n):
    """Returns (smallest < y ancestor at depth n, deck), or None.
    Truncation is complete for strict smaller-than-endpoint competitors.
    """
    check(y)
    if n<1:return None
    q,r=divmod((y-1)//2,3**n);pair=bank(n).get(r)
    if pair is None:return None
    d=pair[q>0];x=2*(d.U+d.P*q)+1
    return (x,d) if x<y else None

def lower_ancestor(y,d):
    check(y)
    result=(y,None,0)
    for n in range(1,d+1):
        z=minimum_exact_depth(y,n)
        if z and z[0]<result[0]:result=(z[0],z[1],n)
    return result

def rejection(m,h,d):
    """Actual forward ray and lower-ancestor probes. Stop first rejection."""
    check(m)
    if m<3:raise ValueError("nontrivial seed")
    y=m;w=[]
    for i in range(h+1):
        z,D,l=lower_ancestor(y,d)
        if z<m:
            alt=() if D is None else D.s.w
            assert decode_terminal(alt,y)[0]==z
            s=deck(tuple(w));assert decode_terminal(w,y)[0]==m
            return dict(m=m,y=y,i=i,d=l,z=z,w=tuple(w),alt=alt,
                        forward=s.row(),alternate=deck(alt).row())
        if i<h:
            a,y=actual_step(y);w.append(a)
    return None

def prefix_interval(w,lo=3,hi=None):
    """RC normal form, in final deck quotient (not new RC theorem)."""
    d=deck(w);L=max(0,ceildiv(ceildiv(lo-1,2)-d.U,d.P))
    U=None if hi is None else ((hi-1)//2-d.U)//d.P
    s=Signal()
    for a in w:
        s=s.append(a)
        if s.P>s.H:
            cap=s.C//(s.P-s.H)
            b=((cap-1)//2-d.U)//d.P
            U=b if U is None else min(U,b)
    return d,L,U

def forbidden(w,i,vword):
    """For prefix i of w and alternate inverse word v, exact forbidden q class.
    Domain: q>=0, x=2(U+Pq)+1; endpoint of real prefix. Returns inclusive
    q interval and residue q mod M; alternative source strictly smaller.
    """
    full=deck(w);p=deck(w[:i]);a=deck(vword)
    if not 0<=i<=len(w):raise ValueError("prefix outside word")
    alpha=p.H*(full.P//p.P)
    num=p.H*full.U+p.s.B
    beta,rem=divmod(num,p.P);assert not rem
    g=gcd(alpha,a.H);rhs=a.W-beta
    if rhs%g:return None
    M=a.H//g;r=rhs//g*pow(alpha//g,-1,M)%M
    # source half-coordinate difference H_v*(z_k-k).
    A=a.P*alpha-a.H*full.P
    B=a.P*beta-a.s.B-a.H*full.U
    # require A*q+B <= -1
    L,U=0,None
    if A>0:U=(-1-B)//A
    elif A<0:L=max(0,ceildiv(B+1,-A))
    elif B>=0:return None
    first=L+(r-L)%M
    if U is not None and first>U:return None
    return dict(i=i,w=tuple(w),v=tuple(vword),r=r,M=M,L=L,U=U,A=A,B=B,
                alpha=alpha,beta=beta,forward=full.row(),alternate=a.row())

def in_rule(q,R):
    return R is not None and q>=R["L"] and (R["U"] is None or q<=R["U"]) and q%R["M"]==R["r"]

def cycle_form(w):
    """Candidate for a positive odd closed cycle (uncut), or no candidate."""
    if not w:return None
    s=Signal.word(w);D=s.P-s.H
    if D<=0 or s.C%D:return None
    x=s.C//D
    if x<1 or x%2==0:return None
    try:states=decode_terminal(w,x)
    except ValueError:return None
    if states[0]!=x:return None
    return dict(x=x,states=states,w=tuple(w),P=s.P,H=s.H,C=s.C,B=s.B,D=s.D)

def asymptotic_rays(w,d):
    """Exact eventual source quotient classes for a fixed finite prefix.
    After cut Q0, all q in interval satisfy forward non-descent, and
    the finite forbidden union is periodic with conductor 3^d.
    """
    full,L,U=prefix_interval(w)
    M=3**d
    if U is not None:return dict(w=w,d=d,M=M,Q0=max(L,U+1),rays=(),rules=0)
    Q0=L;rays=set(range(M));used=0
    for i in range(len(w)+1):
        for n in range(1,d+1):
            for alt in bounded_words(n):
                R=forbidden(w,i,alt)
                if R is None:continue
                used+=1
                if R["U"] is None:
                    Q0=max(Q0,R["L"]);rays.difference_update(range(R["r"],M,R["M"]))
                else:Q0=max(Q0,R["U"]+1)
    return dict(w=w,d=d,M=M,Q0=Q0,rays=tuple(sorted(rays)),rules=used,
                deck=full.row())

def shielded_source(h,d,t=0):
    """Arbitrarily large source in an exact hostile finite-horizon family."""
    if h<1 or d<0 or t<0:raise ValueError("positive horizon, nonnegative depth/index")
    r,M=crt(-1,h+1,0,d)
    assert r>=3
    return r+M*t

def virtual_witness(m,i,d,w):
    """Prove the affine comparison with the virtual zero on a lawful inverse word.
    Only for actual all-one prefix and m divisible by 3^d; w length <=d.
    """
    if i<0 or len(w)>d or m%3**d or (m+1)%2**(i+1):raise ValueError("outside shield")
    y=Q(3,2)**i*(m+1)-1
    assert y.denominator==1
    r=Q(3,2)**i-1
    z=y;vstates=[r]
    for j,a in enumerate(reversed(w),1):
        z=(2**a*z-1)/3
        if z.denominator!=1 or z<1:raise ValueError("illegal actual inverse")
        r=(2**a*r-1)/3
        assert r==0 or v(r,3)>=0
        if j<=i:assert r>=Q(3,2)**(i-j)-1>=0
        else:assert r.denominator==1 and r>=1
        if j==i:assert r.denominator==1
        vstates.append(r)
    A=Q(2**sum(w),3**len(w))*Q(3,2)**i
    assert z==A*m+r and r>=0 and A>=r+1>=1 and z>=m
    return dict(m=m,i=i,d=d,w=tuple(w),endpoint=int(y),ancestor=int(z),
                slope=str(A),intercept=str(r),virtual=list(map(str,vstates)))

"""Exact atlas collision gate and flat-source hostile controls.

The deformation is explicitly NOT the native four-pole BBP source.
Every correction is separately marked. No source reset is performed.
"""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from math import floor, lcm, gcd, isqrt

from observational_succ.duck_bbp import forcing, source_tail_budget
from observational_succ.talisman_chronological import epoch, verify_tower
from observational_succ.talisman_transcendence import conductor_tower


def word_aperture(K):
    if K<1:
        raise ValueError("positive Fourier aperture")
    M=1
    while M<2*K:
        M*=16
    return M


@dataclass(frozen=True)
class Word:
    clock:int
    D:int
    scaled:int
    M:int
    quotient:int
    remainder:int
    residue:int


def raw_word(clock,D,scaled,M):
    if min(D,M)<1 or clock<0:
        raise ValueError("valid historical chart")
    q,r=divmod(M*scaled,D)
    return Word(clock,D,scaled,M,q,r,q%M)


def quotient_step(a,b,force):
    """Full signed Gamma quotient, residue and fractional remainder."""
    if b.clock!=a.clock+1 or b.M!=a.M or b.D%a.D:
        raise ValueError("adjacent marked Gamma charts")
    if F(b.scaled,b.D)!=16*F(a.scaled,a.D)+force:
        raise ValueError("raw history mismatch")
    carry=floor(16*F(a.remainder,a.D)+a.M*force)
    if b.quotient!=16*a.quotient+carry:
        raise ValueError("lost quotient carry")
    return carry



def lag_collision(a,b,forces):
    """Exact RO-5, with unwrapped carry and ordered force segment."""
    forces=tuple(map(F,forces));d=b.clock-a.clock
    if d<1 or len(forces)!=d or a.M!=b.M or b.D%a.D:
        raise ValueError("paid lag segment")
    f=F(0)
    for x in forces:f=16*f+x
    if F(b.scaled,b.D)!=16**d*F(a.scaled,a.D)+f:
        raise ValueError("incompatible lag source")
    carry=floor(16**d*F(a.remainder,a.D)+a.M*f)
    diff=(16**d-1)*a.quotient+carry
    assert diff==b.quotient-a.quotient
    return f,carry,diff,diff%a.M==0


def floor_bracket(interval,M):
    lo,hi=map(F,interval)
    if lo>hi or M<1:
        raise ValueError("interval")
    a,b=floor(M*lo),floor(M*hi)
    return a if a==b else None


def count_atlas(words,completed,L,K,H=1,*,pair_marks=False):
    """Exact ordered collision histogram and paid short/long lag census.

    For positive completed tail with M*T<1, completed quotients differ
    from the raw quotient by 0 or 1. Compare actual flows, not guessed
    boundary signs. All input words and completion quotient are kept.
    """
    words=tuple(words);completed=tuple(completed)
    N=len(words);M=word_aperture(K)
    if not 1<=L<=N or N%L or H<0 or len(completed)!=N:
        raise ValueError("complete equal atlas cells")
    if any(w.M!=M for w in words):
        raise ValueError("wrong word aperture")
    if any(b.clock!=a.clock+1 for a,b in zip(words,words[1:])):
        raise ValueError("noncontiguous atlas")
    if any(c is None or c-w.quotient not in (0,1) for w,c in zip(words,completed)):
        raise ValueError("uncertified completion or unpaid seam")
    cells=[];r2=c2=short=long=0;carry_count=0
    for i in range(0,N,L):
        block=words[i:i+L];cw=completed[i:i+L]
        raw=Counter(w.residue for w in block)
        comp=Counter(c%M for c in cw)
        s=sum(n*n for n in raw.values());t=sum(n*n for n in comp.values())
        assert s<=2*t and t<=2*s
        flow=Counter((w.residue,c%M,c-w.quotient) for w,c in zip(block,cw))
        pairs=[];a=b=0
        # Sparse occurrence lists: enumerate only actual matching pairs.
        loc={}
        for j,w in enumerate(block):
            loc.setdefault(w.residue,[]).append(j)
        for w,inds in sorted(loc.items()):
            for j0,j in enumerate(inds):
                for k in inds[j0+1:]:
                    if k-j<=H:a+=2
                    else:b+=2
                    if pair_marks:pairs.append((i+j,i+k,w,k-j,k-j<=H))
        assert s==L+a+b
        r2+=s;c2+=t;short+=a;long+=b
        carry_count+=sum(c!=w.quotient for w,c in zip(block,cw))
        cells.append(dict(i=i,raw=tuple(sorted(raw.items())),completed=tuple(sorted(comp.items())),
                          flows=tuple(sorted(flow.items())),short=a,long=b,pairs=tuple(pairs)))
    factor=F(M,N*L)
    return dict(M=M,N=N,L=L,K=K,H=H,raw_sq=r2,completed_sq=c2,short=short,long=long,
                raw_charge=factor*r2,completed_charge=factor*c2,diag_charge=factor*N,
                short_charge=factor*short,long_charge=factor*long,
                carry_count=carry_count,cells=tuple(cells),words=words,completed=completed)


def spectral_collision_bounds(charge):
    """For weighted completed M*C_M, bounds on 1+A.
    M from word_aperture(K). Proof in RO-01, conservative constants.
    """
    charge=F(charge)
    if charge<0:raise ValueError("nonnegative charge")
    return charge/192,261*charge


def digits_for_scale(scale):
    """Least d such that 16^-d <= scale; positive rational scale."""
    scale=F(scale)
    if scale<=0:raise ValueError("positive scale")
    d=max(0,(scale.denominator.bit_length()-scale.numerator.bit_length())//4)
    while F(1,16**d)>scale:d+=1
    while d and F(1,16**(d-1))<=scale:d-=1
    return d


def native_origin_interval(tower,depth):
    s=tower[depth]
    lo=F(s.scaled,s.D*16**depth)
    return lo,lo+source_tail_budget(depth)/16**depth


@dataclass(frozen=True)
class SparseOrigin:
    prefix_depth:int
    prefix:int

    def interval(self,depth):
        """Prefix followed by a 1 at each square after prefix."""
        p=self.prefix_depth
        if p<1 or depth<p:raise ValueError("sparse interval depth")
        j=isqrt(depth-p)
        lo=F(self.prefix,16**p)+sum((F(1,16**(p+k*k)) for k in range(1,j+1)),F(0))
        # Every future position is >=depth+1; bound by all such digits.
        return lo,lo+F(1,15*16**depth)


def choose_sparse_origin(tower,s):
    """Same BBP prefix at scale satisfying |Delta| <= a_(s-1)."""
    if s<2 or s>=len(tower):raise ValueError("splice cut")
    a=F(1,16**(s-1)*tower[(s-1)//8].D)
    p=max(1,digits_for_scale(a))
    depth=p+2
    while depth<len(tower):
        lo,hi=native_origin_interval(tower,depth)
        z=floor_bracket((lo,hi),16**p)
        if z is not None:return SparseOrigin(p,z)
        depth+=8
    raise ValueError("unresolved original prefix")


@dataclass(frozen=True)
class FlatStep:
    n:int
    D:int
    correction_grid:int
    coefficient:int
    correction:F
    modified_force:F
    scaled:int
    accumulated:F
    precision:int
    delta_interval:tuple
    residual_interval:tuple


def flat_source(tower,s,end,target=None,*,check=True):
    """Canonical greedy compensated force, same zero origin, same D_n.

    Precision at each n is stage-local, so extending a replay cannot
    change previous correction receipts. Grid D_floor(n/8) is old.
    """
    if not 2<=s<=end<len(tower):raise ValueError("finite splice range")
    if check:verify_tower(tower)
    target=choose_sparse_origin(tower,s) if target is None else target
    prev=0;acc=F(0);out=[]
    for n in range(1,end+1):
        u=tower[n];D=u.D;g=tower[n//8].D
        if n<s:
            z=0;dep=0;di=ri=()
        else:
            a=F(1,16**n*g)
            dep=max(target.prefix_depth,digits_for_scale(a/16))
            if dep>=len(tower):raise ValueError("unpaid compensation precision")
            lo,hi=native_origin_interval(tower,dep)
            tl,th=target.interval(dep)
            di=(tl-hi,th-lo)
            assert di[1]-di[0]<=a/4
            z=floor(((di[0]+di[1])/2-acc)/a+F(1,2))
            acc+=z*a
            ri=(di[0]-acc,di[1]-acc)
            assert max(map(abs,ri))<=a
        e=F(z,g);f=u.force+e
        assert lcm(tower[n-1].D,f.denominator)==D
        assert D%g==0
        assert abs(e)<=F(17,tower[(n-1)//8].D)
        inc=D*f;assert inc.denominator==1
        v=16*u.ratio*prev+int(inc)
        assert F(v,D)-F(u.scaled,D)==16**n*acc
        out.append(FlatStep(n,D,g,z,e,f,v,acc,dep,di,ri))
        prev=v
    return target,tuple(out)


def completed_native(tower,n,depth):
    """Propagate original zero-origin interval with no integer reduction."""
    lo,hi=native_origin_interval(tower,depth)
    return 16**n*lo,16**n*hi


def completed_sparse(target,n,depth):
    lo,hi=target.interval(depth)
    return 16**n*lo,16**n*hi


def jet(num,den,order):
    """Power series coefficients of P(1/z)/Q(1/z) after clearing
    common z^deg(Q), for degree(num)<=degree(den). Ascending n powers.
    """
    num=tuple(map(F,num));den=tuple(map(F,den))
    if not den or den[-1]==0 or order<0 or len(num)>len(den):
        raise ValueError("proper rational jet")
    d=len(den)-1
    q=den[::-1];p=(F(0),)*(d-len(num)+1)+num[::-1]
    out=[]
    for j in range(order+1):
        out.append(((p[j] if j<len(p) else 0)-sum(q[i]*out[j-i]
                    for i in range(1,min(j,len(q)-1)+1)))/q[0])
    return tuple(out)


def poly_mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return tuple(out)


def native_rational():
    q=(F(1),)
    for p in ((-1,2),(-1,4),(-7,8),(-3,8)):q=poly_mul(q,p)
    return (16,-89,120),q


def sharp_jet_alias(epsilon=F(1,225)):
    """Distinct degree-(2,4) rational force agreeing through n^-7.
    Integer Bezout identity A*Q+C*P=225; preserve the n^-8 seam.
    """
    e=F(epsilon)
    if not e:raise ValueError("nonzero rational alias")
    P,Q=native_rational()
    A=(-6739,18645)
    C=(8859,-61958,128856,-79552)
    aq=poly_mul(A,Q);cp=poly_mul(C,P)
    assert tuple(a+b for a,b in zip(aq,cp))==(225,0,0,0,0,0)
    p=tuple(F(x)+e*(A[i] if i<len(A) else 0) for i,x in enumerate(P))
    q=tuple(F(x)-e*(C[i] if i<len(C) else 0) for i,x in enumerate(Q))
    j=jet(P,Q,8);u=jet(p,q,8)
    assert j[:8]==u[:8] and u[8]-j[8]==225*e/(Q[-1]**2)
    return p,q,j,u,(A,C)

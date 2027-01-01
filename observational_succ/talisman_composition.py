"""Categorical character revelation, native prime anchors and signed lag release.

All operations occur in one centered late conductor chart. A relation is
not a witnessed trajectory, and a CRT anchor is not the completed phase.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, lcm, prod, floor

from observational_succ.duck_bbp import tail_interval
from observational_succ.talisman_overlap import prime, signed_taps
from observational_succ.talisman_recursive import phase_table
from observational_succ.talisman_transcendence import CoarseLock


def conductor(D, m):
    if D < 1 or D % 2 == 0:
        raise ValueError("positive odd conductor")
    return D // gcd(D, m)


def reveal_cut(E, q):
    """Least divisor cut, including the already-resolved level zero."""
    if not E or q < 1 or E[-1] % q:
        raise ValueError("unresolved character")
    lo, hi = 0, len(E)-1
    while lo < hi:
        mid = (lo+hi)//2
        if E[mid] % q:
            lo = mid+1
        else:
            hi = mid
    return lo


@dataclass(frozen=True)
class Relation:
    k: int
    lag: int
    q: int
    cut: int


def revelation_table(D, E, K, L):
    """One relation orbit per (k,d), never one discovery per time j."""
    E = tuple(E)
    if not E or E[-1] != D or min(*E, K, L) < 1 or D % 2 == 0:
        raise ValueError("terminal conductor and positive aperture")
    if any(b % a for a,b in zip(E,E[1:])):
        raise ValueError("non-nested conductor")
    return tuple(Relation(k,d,q,reveal_cut(E,q))
                 for k in range(1,K+1) for d in range(1,L)
                 for q in (conductor(D,k*(16**d-1)),))


def orbit_residue(D, numerator, m):
    """Exact unwrapped raw turn = integer + remainder/q.

    Preserve both; after applying raw character m the remainder alone
    determines its unit phase, but does not give completion or provenance.
    """
    q = conductor(D,m)
    turn = F(m*numerator,D)
    winding = floor(turn)
    rem = (turn-winding)*q
    assert rem.denominator == 1
    return q,winding,int(rem)


@dataclass(frozen=True)
class Anchor:
    p: int
    birth: int
    taps: tuple
    residue: int
    short_order: int  # L means no return with 1<=d<L
    blocks: bool


def p_unit(FractionValue,p):
    """Reduction of a p-integral rational; reject a nonintegral input."""
    x=F(FractionValue)
    if x.denominator%p==0:
        raise ValueError("not p-integral")
    return x.numerator*pow(x.denominator,-1,p)%p


def late_anchors(tower,B,K,L):
    """All p=5 mod 8 in (7B,8B], independent of observed phase.

    At p>7B only one lane occurrence is possible in the first B
    steps, and v_p(D_B)=1. This checks native residue, not only support.
    """
    if not 1<=B<len(tower) or min(K,L)<1:
        raise ValueError("historical anchor domain")
    end=tower[B]
    out=[]
    for p in range(7*B+1,8*B+1):
        if p%8!=5 or not prime(p):
            continue
        r=(p-5)//8+1
        assert 1<=r<=B and tower[r-1].D%p!=0
        assert end.D%p==0 and end.D%(p*p)!=0
        taps=signed_taps(r)
        assert taps[2]==-F(1,p)
        u=p_unit(F(p*end.scaled,end.D),p)
        assert u==(-pow(16,B-r,p))%p and u
        short=L
        v=1
        for d in range(1,L):
            v=v*16%p
            if v==1:
                short=d
                break
        out.append(Anchor(p,r,taps,u,short,p>K and short==L))
    return tuple(out)


def anchored_lock(o,tower,B,b,N,t,K,anchors,extra=10):
    """Finite lock matching bank, early conductor AND all late anchors."""
    if B!=o.start or B>=len(tower) or not 0<=b<=B or min(N,K,extra)<1 or t<0 or B+N-1+t>o.end:
        raise ValueError("unpaid lock")
    D=tower[B].D
    P=prod(a.p for a in anchors)
    E=lcm(o.Q,tower[b].D,P)
    if D%E or o.D%D:
        raise ValueError("nonhistorical anchor")
    S=D//E
    if S<2:
        raise ValueError("no free comparison entry")
    H=N-1+t
    lo,hi=tail_interval(B,H+extra)
    U=F(o.scaled[B],o.D)
    x=U+(lo+hi)/2
    target=floor(x)+1
    z=floor(S*(target-x))
    if z%S==0:
        z+=1
    shift=F(z,S)
    turn=16**H*(F(2,S)+hi-lo)
    assert max(abs(U+shift+lo-target),abs(U+shift+hi-target))*16**H<=turn
    chord=min(F(2),8*K*turn)
    lower=max(F(0),1-chord)**2
    v=o.D*(U+shift)
    assert v.denominator==1 and shift%1 and (D*shift)%E==0
    vals=[int(v)]
    for n in range(B+1,o.end+1):
        force=o.D*o.force(n)
        assert force.denominator==1
        vals.append(16*vals[-1]+int(force))
    for n,v in enumerate(vals,B):
        diff=F(v-o.scaled[n],o.D)
        assert diff==16**(n-B)*shift and (v-o.scaled[n])%o.Q==0
        for a in anchors:
            assert p_unit(diff,a.p)==p_unit(16**(n-B)*shift,a.p)
            assert p_unit(a.p*diff,a.p)==0
    return CoarseLock(B,b,D,E,S,0,shift,int(D*shift),H,target,(lo,hi),turn,chord,lower,tuple(vals))


def signed_lag_path(E,relations,intervals,K,L,grid=4096):
    """Certified direct signed lag sums, not subtraction of energies.

    Phases are already completed (raw and tail kept by caller).
    Mark every ordered positive lag exactly once; factor 2 accounts
    for conjugate, and every terminal block uses its own true length.
    """
    N=len(intervals)
    if not N or not 1<=L<=N or K<1:
        raise ValueError("signed paid window")
    D=E[-1]
    if tuple(relations)!=revelation_table(D,E,K,L):
        raise ValueError("altered reveal table")
    table,S,eps=phase_table(grid)
    by_clock=[[F(0),F(0)] for _ in E]
    by_lag=[]
    mu=F(K*((N+L-1)//L),N)
    for rel in relations:
        k,d,r=rel.k,rel.lag,rel.cut
        a=b=F(0)
        details=[]
        for i in range(0,N,L):
            l=min(L,N-i)
            w=F(2,N*l)
            for j in range(i,i+l-d):
                x,y=intervals[j]
                u,v=intervals[j+d]
                lo,hi=k*(u-y),k*(v-x)
                assert lo<=hi
                mid=(lo+hi)/2
                idx=floor(mid*grid)%grid
                val=F(table[idx][0],S)
                err=eps+4*(hi-lo)
                cl=max(F(-1),val-err);ch=min(F(1),val+err)
                a+=w*cl;b+=w*ch
                details.append((i,l,j,w,lo,hi,idx,cl,ch))
        by_clock[r][0]+=a
        by_clock[r][1]+=b
        by_lag.append((rel,a,b,tuple(details)))
    initial=(mu+by_clock[0][0],mu+by_clock[0][1])
    final=(initial[0]+sum((x[0] for x in by_clock[1:]),F(0)),
           initial[1]+sum((x[1] for x in by_clock[1:]),F(0)))
    positive=tuple(sum((max(F(0),x[i]) for x in by_clock[1:]),F(0)) for i in (0,1))
    return dict(mu=mu,initial=initial,final=final,positive=positive,
                shells=tuple(map(tuple,by_clock)),lags=tuple(by_lag))


def moment_aliases(S,k,l,m):
    """Exact integer counts for equal-cardinality m-fold power sums.

    Return both full modular equality count and diagonal multiset count.
    For very large l or m this enumerative audit is intentionally finite.
    """
    from collections import Counter
    from itertools import combinations_with_replacement
    from math import factorial
    if min(S,k,l,m)<1 or S%2==0:
        raise ValueError("positive odd moment domain")
    masses=Counter();diagonal=0;f=factorial(m)
    for inds in combinations_with_replacement(range(l),m):
        multiplicity=f//prod(factorial(c) for c in Counter(inds).values())
        diagonal+=multiplicity*multiplicity
        residue=sum(pow(16,i,S)*k for i in inds)%S
        masses[residue]+=multiplicity
    return sum(c*c for c in masses.values()),diagonal

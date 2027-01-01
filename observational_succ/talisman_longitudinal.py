"""Exact longitudinal pressure flow on the TC/OT chronology.

No resampling of starts, no erased signed force, no inferred selected spectral bound.
Integer bank weights are finite calibration weights, not log-prime approximations.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from math import lcm

from observational_succ.talisman_overlap import Overlap, signed_taps
from observational_succ.talisman_tensor import source_states, tent_numerator
from observational_succ.talisman_memory import lag_deletion, debruijn16


def tent(x, m):
    x=F(x)
    return F(tent_numerator(x.numerator,x.denominator,m),2*x.denominator)


def bernoulli(x):
    x=F(x)%1
    return x*x-x+F(1,6)


def green_tent(x,m):
    a=F(2,m)
    return a+(2*bernoulli(x)-bernoulli(x+a)-bernoulli(x-a))/(2*a)


def alias_weights(gap,D,m):
    """All 16 inverse branches, evaluated without reducing an unwrapped tape."""
    if D<1 or m<4:raise ValueError("invalid scale")
    q,r=divmod(16*(gap%D),D)
    d=min(r,D-r)
    j=q if r<=D-r else (q+1)%16
    out=[0]*16
    out[j]=max(0,32*D-16*m*d)
    return tuple(out)


@dataclass(frozen=True)
class Flow:
    coarse:F
    branches:tuple[F,...]
    error:F
    imbalance:F
    bound:F
    signed_detuning:tuple[F,...]  # signed per-lane sums over marked internal edges
    absolute_lane_detuning:tuple[F,...]  # diagnostic; no inter-lane cancellation
    force_mismatch_count:int

    @property
    def fine(self):
        return self.branches[0]


def flow(o:Overlap,m:int,H:int,*,scaled=None)->Flow:
    """All branches; compare chronologically shifted starts on the same I.

    The returned analytic bound is applicable ONLY when force_mismatch_count=0.
    At authenticated or wrong-entry literal tapes all four lanes are paid.
    """
    if m<4 or not 1<=H<o.N:raise ValueError("invalid scales")
    states=source_states(o) if scaled is None else tuple(scaled)
    if len(states)!=o.N or any((v-o.scaled[n])%o.Q for n,v in zip(range(o.start,o.end+1),states)):
        raise ValueError("changed bank or chronology")
    D=o.D;N=o.N
    coarse=0; branches=[0]*16
    mismatch=0; lane_abs=[0]*4; lane_signed=[0]*4
    taps=tuple(signed_taps(n) for n in range(o.start+1,o.end+1))
    denoms=tuple(lcm(*(t[j].denominator for t in taps)) for j in range(4))
    lanes=tuple(tuple(t[j].numerator*(denoms[j]//t[j].denominator) for j in range(4)) for t in taps)
    ds=tuple(states[i+1]-16*states[i] for i in range(N-1))
    residues=tuple(v%D for v in states)
    for d,t in zip(ds,taps):
        mismatch+=int(F(d,D)!=sum(t))
    for h in range(1,H+1):
        for i in range(N-h):
            g=residues[i+h]-residues[i]
            coarse+=tent_numerator(g,D,m)
            w=alias_weights(g,D,m)
            assert sum(w)==16*tent_numerator(16*g,D,m)
            for j,v in enumerate(w): branches[j]+=v
            if i<N-h-1:
                # Exact lagged Gamma recurrence, not a fitted detuning.
                delta=tuple(y-x for x,y in zip(lanes[i],lanes[i+h]))
                for j,d in enumerate(delta):
                    lane_abs[j]+=abs(d);lane_signed[j]+=d
                # The unwrapped lagged recurrence is the difference
                # of the two individually checked one-step force records.
                # This check preserves the integer winding, even though
                # the final tent only uses the residues.
                assert states[i+h+1]-states[i+1]-16*(states[i+h]-states[i])==ds[i+h]-ds[i]
    p=F(coarse,2*D*N)
    b=tuple(F(v,32*D*N) for v in branches)
    E=sum(b)-p; A=b[0]-sum(b)/16
    bound=F(H,N)+F(15*m*H*(H+1),16*o.start**3)
    if not mismatch: assert abs(E)<=bound
    assert b[0]==p/16+A+E/16
    return Flow(p,b,E,A,bound,tuple(F(v,d) for v,d in zip(lane_signed,denoms)),tuple(F(v,d) for v,d in zip(lane_abs,denoms)),mismatch)


def telescope(rows:tuple[Flow,...])->tuple[F,F,F]:
    """Recompose successive 16-adic levels; returns base, alias, error."""
    if not rows:raise ValueError("need at least one level")
    base=rows[0].coarse;A=E=F(0)
    for i,row in enumerate(rows):
        if i and row.coarse!=rows[i-1].fine:raise ValueError("nonmatching pressure ladder")
        base/=16
        A=A/16+row.imbalance
        E=E/16+row.error/16
    assert base+A+E==rows[-1].fine
    return base,A,E


@dataclass(frozen=True)
class RankEnergy:
    harmonic:F
    rank:F
    chronological:F
    square_rank:F
    stretch:F
    epsilon:F
    occupied:int


def rank_energy(o:Overlap,labels,weights)->RankEnergy:
    """Unordered same-cell pairs; equivalent to ordered /(2N) convention.

    Store actual time lag AND ordinal rank; never replace chronology silently.
    Aggregate integer weights first, then construct exact rational energies.
    """
    if len(labels)!=o.N:raise ValueError("wrong partition")
    missing=lag_deletion(o,weights);W=sum(weights);N=o.N
    cells=defaultdict(list)
    for i,l in enumerate(labels):cells[l].append(i)
    by_rank=Counter();by_time=Counter();counts=Counter()
    for visits in cells.values():
        for i,a in enumerate(visits):
            for j in range(i+1,len(visits)):
                h=visits[j]-a;r=j-i
                w=W-missing[h]
                by_rank[r]+=w;by_time[h]+=w;counts[r]+=1
    bare=sum((F(c,r*N) for r,c in counts.items()),F(0))
    rank=sum((F(c,r*N*W) for r,c in by_rank.items()),F(0))
    time=sum((F(c,h*N*W) for h,c in by_time.items()),F(0))
    square=sum((F(c,r*r*N*W) for r,c in by_rank.items()),F(0))
    eps=F(max(missing[1:]),W)
    assert 0<=time<=rank<=bare and bare-rank<=eps*bare
    return RankEnergy(bare,rank,time,square,rank-time,eps,len(cells))


def duplicated_word(d):
    """Finite hostile family: one de Bruijn cycle, duplicate each block."""
    s=debruijn16(d);L=16**(d//2)
    doubled=tuple(x for i in range(0,len(s),L) for x in s[i:i+L]*2)
    return s,L,doubled


def cyclic_words(s,d):
    return tuple(sum(s[(i+j)%len(s)]*16**(d-1-j) for j in range(d))
                 for i in range(len(s)))

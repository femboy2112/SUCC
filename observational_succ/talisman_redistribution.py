"""Four-pole chronological contrast and selected-origin cage diagnostics.

All floor certificates are rational. Neither the contrast floor nor the
cage count implies a selected-source occupation theorem.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, ceil, floor

from observational_succ.talisman_realization import lanes, beta_unit, newton_tail
from observational_succ.talisman_activation import energy_intervals, native_birth
from observational_succ.talisman_extension import historical_conductor
from observational_succ.talisman_tensor import source_states


def variance(values):
    """Real centered second moment, not circular variance."""
    v = tuple(map(F, values))
    if not v:
        raise ValueError("empty block")
    m = sum(v)/len(v)
    return sum((x-m)**2 for x in v)/len(v)


@dataclass(frozen=True)
class ForceContrast:
    B: int
    N: int
    h: int
    taps: tuple
    turns: tuple
    differences: tuple
    beta_low: F
    beta_high: F
    alias_free: bool
    q_lower: F
    q_upper: F
    raw_lower: F
    compensator_upper: F


def force_contrast(B, N, h):
    """All N-1 genuine signed forces; no raw source position assumed."""
    if B < 1 or N < 3 or h < 1 or type(h) != int:
        raise ValueError("positive block, integer character")
    m = N-1
    taps = tuple(lanes(n) for n in range(B,B+m))
    turns = tuple(h*sum(row) for row in taps)
    gaps = tuple(a-b for a,b in zip(turns,turns[1:]))
    low = 4*h*beta_unit(B+m-2,2)
    high = 120*h*beta_unit(B,2)
    assert all(low <= d <= high for d in gaps)
    alias = turns[0]-turns[-1] <= F(1,2)
    if alias:
        V = variance(turns)
        qlo, qhi = 16*V, min(F(1),64*V)
        assert qlo >= F(4,3)*low**2*(m*m-1)
    else:
        # Distance to Z for every pair, not the unwrapped chord bound.
        ds = tuple(abs((a-b+F(1,2))%1-F(1,2))
                   for i,a in enumerate(turns) for b in turns[i+1:])
        V = sum(d*d for d in ds)/m**2
        qlo, qhi = 16*V, min(F(1),64*V)
    rawlo = F(m,N)*qlo/289
    # RC source tail derivative at n>=B; upper on V(e(-h*T(n))).
    upper = min(F(1),64*F(h,32*B**3)**2*F(N*N-1,12))
    return ForceContrast(B,N,h,taps,turns,gaps,low,high,alias,qlo,qhi,rawlo,upper)


def phase_variance_band(intervals, grid=4096):
    lo,hi,marks = energy_intervals(intervals,1,grid)
    return 1-hi,1-lo,marks


def merge_count(intervals):
    """Cardinality of a union of closed integer intervals."""
    merged = []
    for a,b in sorted(intervals):
        if a>b:
            continue
        if merged and a<=merged[-1][1]+1:
            merged[-1] = (merged[-1][0],max(b,merged[-1][1]))
        else:
            merged.append((a,b))
    return sum(b-a+1 for a,b in merged),tuple(merged)


@dataclass(frozen=True)
class Cage:
    D: int
    Q: int
    residue: int
    h: int
    run: int
    epsilon: F
    radius: F
    tail: tuple
    multiplicity: int
    distinct: int
    possible: int
    certain: int
    upper: int
    possible_intervals: tuple
    certain_intervals: tuple


def cage_screen(D,Q,residue,h,run,epsilon,tail):
    """Count bank-compatible raw entries whose completed orbit can stay
    in ONE radius-epsilon arc about a fixed point j/15 for run vertices.

    Tail is a closed enclosure; possible/certain bound the true count.
    Entries counted modulo D, not as observations or probabilities.
    """
    epsilon=F(epsilon);lo,hi=map(F,tail)
    if D<1 or Q<1 or D%Q or not 0<=residue<Q or h<1 or run<1 or not 0<epsilon<F(1,30) or lo>hi:
        raise ValueError("invalid cage")
    L=D//Q;g=gcd(h,L);S=L//g
    eta=epsilon/16**(run-1)
    offset=(F(h*residue,D)+h*lo)%1
    E=h*(hi-lo)
    def count(certain):
        if not certain and 2*eta+E>=1:
            return S,((0,S-1),)
        hits=[]
        for j in range(15):
            r=F(j,15)
            a,b=(r-eta,r+eta-E) if certain else (r-eta-E,r+eta)
            if a>b:
                continue
            for w in range(ceil(offset-b),floor(offset+F(S-1,S)-a)+1):
                hits.append((max(0,ceil(S*(a+w-offset))),min(S-1,floor(S*(b+w-offset)))))
        return merge_count(hits)
    p,pm=count(False);c,cm=count(True)
    upper=min(L,15*g*(floor(2*eta*S)+1))
    assert 0<=g*c<=min(g*p,upper)<=L
    return Cage(D,Q,residue,h,run,epsilon,eta,(lo,hi),g,S,g*p,g*c,upper,pm,cm)


def native_cage(o,n,h,run,epsilon=F(1,64),order=4,scaled=None):
    from observational_succ.duck_bbp import tail_interval
    if not o.start<=n<=n+run-1<=o.end:
        raise ValueError("unpaid run")
    D=historical_conductor(o,n)
    a=F(o.scaled[n],o.D)*D
    assert a.denominator==1 and D%o.Q==0
    # The signed Newton bracket and independent paid rational sum.
    t=newton_tail(n,order)
    u=tail_interval(n,run+8)
    tail=max(t.low,u[0]),min(t.high,u[1])
    cage=cage_screen(D,o.Q,int(a)%o.Q,h,run,epsilon,tail)
    vals=source_states(o) if scaled is None else tuple(scaled)
    v=F(vals[n-o.start],o.D)*D
    if v.denominator!=1 or (int(v)-int(a))%o.Q:
        raise ValueError("nonhistorical entry")
    # Direct interval test for this candidate, not inference from count.
    individual=cage_screen(1,1,0,h,run,epsilon,
                           (F(v,D)+tail[0],F(v,D)+tail[1]))
    return cage,individual,t,u,int(v),int(a)


def native_contrast(o,B,N,t,K,L,*,scaled=None,grid=4096,order=4):
    """Length-weighted block evidence, including terminal short block.
    All force taps, exact birth rows and phase intervals remain replayable.
    """
    if not 1<=L<=N or K<1 or not o.start<=B<=B+N-1+t<=o.end:
        raise ValueError("unpaid window")
    vals=source_states(o) if scaled is None else tuple(scaled)
    rows=tuple(native_birth(o,n,t,vals,order) for n in range(B,B+N))
    blocks=[]
    for a in range(0,N,L):
        b=min(a+L,N);rs=rows[a:b];m=b-a
        modes=[]
        for k in range(1,K+1):
            h=k*16**t
            floor_cert=force_contrast(B+a,m,h) if m>=3 else None
            raw=tuple((k*r.inherited%1,)*2 for r in rs)
            birth=tuple((k*x,k*y) for x,y in (r.relative for r in rs))
            complete=tuple((k*x,k*y) for x,y in (r.completed for r in rs))
            rv=phase_variance_band(raw,grid)
            zv=phase_variance_band(birth,grid)
            vv=phase_variance_band(complete,grid)
            if floor_cert:
                assert rv[1]>=floor_cert.raw_lower
                assert zv[0]<=floor_cert.compensator_upper
            modes.append((k,floor_cert,rv,zv,vv))
        blocks.append((a,b,tuple(modes)))
    aggregate=[]
    for index in range(K):
        total=F(0); compensation=F(0); bands=[[F(0),F(0)] for _ in range(3)]
        for a,b,ms in blocks:
            _,fc,*vs=ms[index];weight=F(b-a,N)
            if fc:
                total+=weight*fc.raw_lower
                compensation+=weight*fc.compensator_upper
            else:
                compensation+=weight*min(F(1),64*F((index+1)*16**t,32*(B+a)**3)**2*F((b-a)**2-1,12))
            for s,v in zip(bands,vs):
                s[0]+=weight*v[0];s[1]+=weight*v[1]
        aggregate.append((index+1,total,compensation,tuple(map(tuple,bands))))
    return dict(B=B,N=N,t=t,K=K,L=L,rows=rows,blocks=tuple(blocks),aggregate=tuple(aggregate))


def coherence_run(N,variance_upper,delta=F(1,32)):
    """Near-perfect mean => a consecutive run about a single fixed root.
    If the good set has no adjacent pair, no root certificate is claimed.
    Return the conservative bad count, guaranteed run length, cage radius.
    """
    v=F(variance_upper);delta=F(delta)
    if N<2 or not 0<=v<1 or not 0<delta<=F(1,32):
        raise ValueError("invalid coherence bound")
    bad=min(N,floor(2*N*v/delta**2))
    if 2*bad>=N-1:
        return bad,0,None
    return bad,ceil(F(N-bad,bad+1)),F(8,15)*delta

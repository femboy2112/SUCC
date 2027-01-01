"""Birth-relative activation, discrete dephasing and origin resonance.

Uses the authentic RC tail and IR phase table.  No birth ensemble is
substituted for the fixed-origin carrier, and no origin bound is assumed.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt

from observational_succ.talisman_realization import newton_tail, mixed_tail, beta_unit, lanes
from observational_succ.talisman_recursive import phase_table, clock_period, collision_bound, phase_split
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_existential import origin_ledger


def floor_power_age(cap):
    """Largest t>=0 with 16^t<=cap, exact integer/rational."""
    cap=F(cap)
    if cap<1:raise ValueError("empty nonnegative age budget")
    t=0
    while 16**(t+1)<=cap:t+=1
    return t


def alias_safe_age(B,K):
    """Largest alias-safe explicit age: K*16^t<=16*B^3.

    The bound follows from the exact RC moment gap, not a sampled phase.
    """
    if B<1 or K<1 or K>16*B**3:raise ValueError("age domain")
    return floor_power_age(F(16*B**3,K))


def power_age(B,p=21,q=10):
    """floor((p/q)log_16 B), no float."""
    if B<1 or p<1 or q<1:raise ValueError("age domain")
    t=0
    while 16**(q*(t+1))<=B**p:t+=1
    return t


def delta_bracket(n,K=3):
    """Strictly positive decreasing T_n-T_(n+1) from RC mixed tail."""
    lo,hi,L,H,marks=mixed_tail(n,(1,),K)
    # 1-x^8 >=8*x^7*(1-x) sharpens the independent lower bracket.
    lower=F(4,(8*n+8)*(8*n+9)*(8*n+10))
    lo=max(lo,lower)
    assert 0<lo<=hi
    return lo,hi,L,H,marks,lower


@dataclass(frozen=True)
class Gap:
    B:int
    N:int
    age:int
    low:F
    high:F
    lower_receipt:tuple
    upper_receipt:tuple


def gap(B,N,t,order=3):
    """All N adjacent gaps (including the endpoint after last start)."""
    if not 1<=N<=B or t<0:raise ValueError("birth window")
    first=delta_bracket(B,order);last=delta_bracket(B+N-1,order)
    lo=16**t*last[0];hi=16**t*first[1]
    assert 0<lo<=hi and hi<=F(16**t,32*B**3)
    return Gap(B,N,t,lo,hi,last,first)


def finite_pressure(B,N,t,K,order=3):
    """Two certified per-mode bounds: small-history lock and no-alias sum.

    Lower bound centered at the midpoint of the unwrapped phase range.
    An unsafe alias mode is explicitly given the trivial upper bound 1.
    """
    if K<1:raise ValueError("positive aperture")
    g=gap(B,N,t,order);rows=[]
    for k in range(1,K+1):
        width=(N-1)*k*g.high
        low=max(F(0),1-8*width*width)**2
        safe=k*g.high<=F(1,2)
        high=min(F(1),1/(N*k*g.low)**2) if safe else F(1)
        assert low<=high
        rows.append((k,width,safe,low,high))
    return g,sum((r[-2] for r in rows),F(0)),sum((r[-1] for r in rows),F(0)),tuple(rows)


def corridor_distance(ell,lo,hi,N):
    """Circular distance from integer frequency ell to lifted interval."""
    if not 0<=ell<N or not 0<=lo<=hi<=N:raise ValueError("frequency domain")
    return min(max(F(0),lo-(ell+j*N),ell+j*N-hi) for j in (-1,0,1))


@dataclass(frozen=True)
class Corridor:
    k:int
    low:F
    high:F
    buffer:int
    indices:tuple
    leakage_bound:F
    count_bound:int


def corridor(g,k,R):
    """The origin DFT must overlap the negative-birth derivative corridor."""
    if k<1 or R<1 or type(R)!=int or k*g.high>F(1,2):
        raise ValueError("unsafe alias or buffer")
    lo=g.N*k*g.low;hi=g.N*k*g.high
    indices=tuple(ell for ell in range(g.N) if corridor_distance(ell,lo,hi,g.N)<=R)
    # At most four integer frequencies in any distance annulus of width 1.
    cap=min(F(1),F(8,R))
    count=min(g.N,2*R+(hi-lo).__ceil__()+2)
    assert len(indices)<=count
    return Corridor(k,lo,hi,R,indices,cap,count)


def corridor_bound(g,K,R):
    """Uniform count + aggregate origin-overlap sufficient condition."""
    if K<1:raise ValueError("band")
    rows=tuple(corridor(g,k,R) for k in range(1,K+1))
    return rows,sum(r.count_bound for r in rows),sum((r.leakage_bound for r in rows),F(0))


def square_component(re,im,eps):
    # Every true unit-phase average has amplitude <=1.
    lo=max(F(0),abs(re)-eps)**2+max(F(0),abs(im)-eps)**2
    hi=min(F(1),(abs(re)+eps)**2+(abs(im)+eps)**2)
    assert lo<=hi
    return lo,hi


def quantized_intervals(intervals,H=2**40):
    """Midpoint quantization with a rigorous circular/real phase budget."""
    intervals=tuple(intervals)
    if not intervals or H<1:raise ValueError("phase intervals")
    q=[];err=F(0)
    for lo,hi in intervals:
        lo,hi=F(lo),F(hi)
        if lo>hi:raise ValueError("reversed interval")
        mid=(lo+hi)/2
        q.append(int(mid*H//1)%H)
        err=max(err,(hi-lo)/2+F(1,H))
    return tuple(q),H,err


def mode_bounds(quant,k,indices,grid=4096,*,direction=-1):
    """Certified DFT of exp(2pi i k phi_j).

    direction=-1 gives ordinary DFT; +1 gives the reflected frequency.
    Input phases may be exact rationals or rigorous analytic brackets.
    """
    z,H,err=quant;N=len(z);table,S,eps=phase_table(grid)
    eps+=8*abs(k)*err
    rows=[]
    for ell in indices:
        if not 0<=ell<N:raise ValueError("frequency index")
        a=b=0
        for j,v in enumerate(z):
            idx=(((k*v*N+direction*ell*j*H)%(H*N))*grid)//(H*N)
            u,w=table[idx];a+=u;b+=w
        re=F(a,N*S);im=F(b,N*S)
        lo,hi=square_component(re,im,eps)
        rows.append((ell,a,b,lo,hi))
    return eps,tuple(rows)


def energy_intervals(intervals,K,grid=4096):
    q=quantized_intervals(intervals)
    rows=[]
    for k in range(1,K+1):
        eps,u=mode_bounds(q,k,(0,),grid)
        rows.append((k,eps,*u[0][1:]))
    return sum((r[-2] for r in rows),F(0)),sum((r[-1] for r in rows),F(0)),tuple(rows)


def tail_intervals(B,N,t,order=4):
    if not 1<=N<=B or t<0:raise ValueError("birth window")
    marks=tuple(newton_tail(n,order) for n in range(B,B+N))
    return tuple((16**t*a.low,16**t*a.high) for a in marks),marks


def spectral_overlap(g,K,R,relative,origin,grid=4096):
    """Certified finite origin band energies, birth leakage and total bounds.

    Both DFTs use the same birth indices.  Positive origin frequencies pair
    with negative birth frequencies.  Outside mass is bounded by Parseval
    minus the certified in-band lower mass AND the analytic corridor bound.
    """
    if len(relative)!=g.N or len(origin)!=g.N:raise ValueError("marks differ")
    qb=quantized_intervals(relative);qo=quantized_intervals((x,x) for x in origin)
    rows=[]
    for k in range(1,K+1):
        C=corridor(g,k,R)
        eb,b=mode_bounds(qb,k,C.indices,grid,direction=1)
        eo,o=mode_bounds(qo,k,C.indices,grid,direction=-1)
        Lb=sum((x[-2] for x in b),F(0));Ub=min(F(1),sum((x[-1] for x in b),F(0)))
        Lo=sum((x[-2] for x in o),F(0));Uo=min(F(1),sum((x[-1] for x in o),F(0)))
        assert Lb<=Ub and Lo<=Uo
        leak=min(C.leakage_bound,1-Lb)
        # (sqrt(a)+sqrt(b))^2<=2(a+b), all rational.
        focus=min(F(1),2*(Uo*Ub+leak*(1-Lo)))
        rows.append((C,eb,eo,b,o,Lb,Ub,Lo,Uo,leak,focus))
    return sum((r[-1] for r in rows),F(0)),tuple(rows)


@dataclass(frozen=True)
class Birth:
    n:int
    age:int
    inherited:F
    local_bridge:F
    paid_taps:tuple
    raw_end:F
    birth_tail:object
    endpoint_tail:object
    relative:tuple
    completed:tuple
    primary:tuple
    winding:int
    complement:int
    primary_residue:int
    scaled_end:int


def native_birth(o,n,t,vals=None,order=4):
    """One paid fixed-origin cut plus its local-zero observer.

    Rebase only the observer's local history: inherited raw state and all
    signed taps stay in the certificate. Compare both RC tail routes.
    """
    vals=source_states(o) if vals is None else tuple(vals)
    if len(vals)!=o.N or t<0 or not o.start<=n<=n+t<=o.end:raise ValueError("unpaid birth")
    U=F(vals[n-o.start],o.D);end=F(vals[n+t-o.start],o.D)
    paid=tuple((j,lanes(n+j),16**(t-1-j)) for j in range(t))
    Fbridge=sum((sum(row)*weight for _,row,weight in paid),F(0))
    if end!=16**t*U+Fbridge:raise ValueError("changed Gamma bridge")
    # Explicit check every intermediate literal mark, not just endpoint.
    for i in range(n,n+t):
        if vals[i+1-o.start]-16*vals[i-o.start]!=o.D*o.force(i+1):raise ValueError("changed paid tap")
    for i in (n,n+t):
        if (vals[i-o.start]-o.scaled[i])%o.Q:raise ValueError("changed bank")
    a=newton_tail(n,order);b=newton_tail(n+t,order)
    rel=(max(16**t*a.low,Fbridge+b.low),min(16**t*a.high,Fbridge+b.high))
    assert rel[0]<=rel[1]
    inherited=16**t*U
    full=tuple(inherited+x for x in rel)
    assert end+b.low<=full[0]<=full[1]<=end+b.high
    z=vals[n+t-o.start];J,rem=divmod(z,o.D);C,P=divmod(rem,o.Q)
    primary=tuple((p.p,p.order,vals[n-o.start]%p.p,z%p.p,16**t%p.p) for p in o.ports)
    assert all(y==a*c%p for p,_,a,y,c in primary)
    return Birth(n,t,inherited,Fbridge,paid,end,a,b,rel,full,primary,J,C,P,z)


def native_birth_bank(o,B,N,t,K,vals=None,R=None,order=4,grid=4096):
    vals=source_states(o) if vals is None else tuple(vals)
    if not 1<=N<=B or not o.start<=B<=B+N-1+t<=o.end:
        raise ValueError("outside paid bank")
    # Authenticate recurrence and all bank labels even outside the birth cut.
    if len(vals)!=o.N or any((v-o.scaled[n])%o.Q for n,v in enumerate(vals,o.start)):
        raise ValueError("changed bank")
    if any(vals[i+1]-16*vals[i]!=o.D*o.force(o.start+i+1) for i in range(o.N-1)):
        raise ValueError("changed tape")
    rows=tuple(native_birth(o,n,t,vals,order) for n in range(B,B+N))
    rel=tuple(x.relative for x in rows);inh=tuple(x.inherited for x in rows)
    full=tuple(x.completed for x in rows)
    g=gap(B,N,t,order);r=R if R is not None else max(1,isqrt(B))
    relative_energy=energy_intervals(rel,K,grid);actual_energy=energy_intervals(full,K,grid)
    inherited_energy=energy_intervals(tuple((x,x) for x in inh),K,grid)
    focus=spectral_overlap(g,K,r,rel,inh,grid)
    assert actual_energy[0]<=focus[0]
    # Inherited and completed-end primary both have factor 16^t.
    active,period=clock_period(o,16**t)
    marks=tuple((x.n,phase_split(o,vals[x.n+t-o.start],k)) for x in rows for k in (1,K))
    C=collision_bound(N,period)
    return {"B":B,"N":N,"age":t,"K":K,"C":F(16**t,B*B),"origin":origin_ledger(o,vals),
            "rows":rows,"relative_energy":relative_energy,"inherited_energy":inherited_energy,
            "actual_energy":actual_energy,"focus":focus,"gap":g,"primary_marks":marks,
            "dual_average_bound":K*C,"period":period,"active":tuple(p.p for p in active)}

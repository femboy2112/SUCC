"""Causal chart gluing, Gamma origin current and exact return pressure.

No physical GR identification, no selected pressure upper bound.
All arithmetic carries and return weights are exact rationals.
"""
from collections import Counter,defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd,lcm

from observational_succ.talisman_overlap import Overlap,signed_taps


def gamma_one(xs, rho=16, *, future=False):
    """AO-2's G_1 on a finite marked lane (linear-time specialization)."""
    xs=tuple(map(F,xs));r=F(rho)
    if not xs: raise ValueError("empty lane")
    if future: xs=xs[::-1]
    y=[]
    for x in xs: y.append(x+(r*y[-1] if y else 0))
    return tuple(y[::-1] if future else y)


def gamma_inverse(xs,rho=16,*,future=False):
    """G_-1 = I-rho L, retaining the first/last anchor."""
    xs=tuple(map(F,xs));r=F(rho)
    if not xs: raise ValueError("empty lane")
    if future: xs=xs[::-1]
    y=(xs[0],)+tuple(xs[i]-r*xs[i-1] for i in range(1,len(xs)))
    return y[::-1] if future else y


def talisman_turn(x:F,d:int)->F:
    """TL-02 rational lift port, independent CRT implementation."""
    x=F(x)
    if d<1 or x.denominator%2==0:raise ValueError("odd-denominator lift required")
    two=d&-d; odd=d//two
    if two==1:z=0
    else:
        x2=x.numerator*pow(x.denominator,-1,two)%two
        z=odd*(x2*pow(odd,-1,two)%two)
    return ((x-z)/d)%1


def talisman_origin_turn(x:F,d:int)->F:
    """Port of the uniquely localized full-solenoid lift on all rationals.

    Clear only the dyadic denominator, then pay that same multiplier
    on the character conductor. NOT an odd-denominator lift of x.
    """
    x=F(x)
    if d<1:raise ValueError("invalid port")
    two=x.denominator&-x.denominator
    return talisman_turn(two*x,two*d)


@dataclass(frozen=True)
class Chart:
    cut:int
    anchor:F                     # authentic U_cut
    unit:F=F(1)                  # one local time unit in global clocks
    def __post_init__(self):
        if self.cut<0 or self.unit<=0:raise ValueError("invalid clock chart")
    def point(self,n:int,u:F)->tuple[F,F]:
        return F(n-self.cut)/self.unit,self.anchor+16**self.cut*u
    def transport(self,point:tuple[F,F],target:"Chart")->tuple[F,F]:
        t,x=point
        n=self.cut+self.unit*t
        u=(x-self.anchor)/16**self.cut
        return (n-target.cut)/target.unit,target.anchor+16**target.cut*u
    def jacobian(self,target:"Chart")->tuple[tuple[F,F],tuple[F,F]]:
        return ((F(self.unit)/F(target.unit),F(0)),(F(0),F(16)**(target.cut-self.cut)))


@dataclass(frozen=True)
class Report:
    lo:int
    hi:int
    residue:int
    modulus:int
    def __post_init__(self):
        if self.lo>self.hi or self.modulus<1:raise ValueError("invalid lifted report")


def glue(reports:tuple[Report,...])->tuple[int,int,int]|None:
    """Common lifted integer candidates: (first, period, count) or None.

    Interval endpoints inclusive; CRT compatibility is not enough because
    the resulting residue class must actually meet the shared interval.
    """
    if not reports:raise ValueError("empty report family")
    lo=max(r.lo for r in reports);hi=min(r.hi for r in reports)
    if lo>hi:return None
    a,m=0,1
    for r in reports:
        g=gcd(m,r.modulus); delta=r.residue-a
        if delta%g:return None
        q=r.modulus//g
        step=0 if q==1 else delta//g*pow(m//g,-1,q)%q
        a=(a+m*step)%(m*q);m*=q
    first=lo+(a-lo)%m
    return None if first>hi else (first,m,(hi-first)//m+1)


def source_states(o:Overlap)->tuple[int,...]:
    return tuple(o.scaled[n] for n in range(o.start,o.end+1))


def origin_trace(o:Overlap,states:tuple[int,...])->tuple[F,...]:
    """Exact global-origin offset at every marked occurrence."""
    if len(states)!=o.N:raise ValueError("wrong chronology")
    base=source_states(o)
    prev=states[0]-base[0]
    out=[F(prev,o.D*16**o.start)]
    for i in range(1,o.N):
        delta=states[i]-base[i]
        residual=delta-16*prev
        out.append(out[-1]+F(residual,o.D*16**(o.start+i)) if residual else out[-1])
        prev=delta
    return tuple(out)


@dataclass(frozen=True)
class Edge:
    n:int
    m:int
    scaled_gap:int
    bank_gap:int
    signed_force:tuple[F,...]     # full unwrapped four-lane impulse
    residual:F                    # actual Y_m - literal prediction from Y_n
    primary_overflow:int          # Q mixed-radix carry over the whole stride
    transverse:F                  # exact global origin change


def edge_packet(o:Overlap,states:tuple[int,...],n:int,m:int)->Edge:
    if len(states)!=o.N or not o.start<=n<m<=o.end:raise ValueError("invalid return edge")
    a,b=states[n-o.start],states[m-o.start]
    if a%o.Q!=o.scaled[n]%o.Q or b%o.Q!=o.scaled[m]%o.Q:
        raise ValueError("bank mismatch")
    h=m-n
    lanes=tuple(sum((16**(m-i)*signed_taps(i)[j] for i in range(n+1,m+1)),F(0)) for j in range(4))
    e=F(b-16**h*a,o.D)-sum(lanes)
    z0,b0=divmod(a,o.Q);z1,b1=divmod(b,o.Q)
    overflow,rem=divmod(16**h*b0-b1,o.Q)
    if rem:raise ValueError("unpaid bank transport")
    assert z1==16**h*z0+o.L*sum(lanes)+overflow+o.L*e
    return Edge(n,m,b-a,(b-a)%o.Q,lanes,e,overflow,e/16**m)


def phase_pair(o:Overlap,states:tuple[int,...],n:int,m:int,k:int,
               subset:tuple[int,...])->tuple[F,F]:
    """The two Gram-vector phases (primary, negative complement) modulo 1."""
    if len(states)!=o.N or not o.start<=n<m<=o.end:raise ValueError("invalid gap")
    A0,_=o.frame(n,subset);A1,_=o.frame(m,subset)
    p=k*(A1-A0);total=k*F(states[m-o.start]-states[n-o.start],o.D)
    return p%1,(p-total)%1


def tent_numerator(gap:int,D:int,M:int)->int:
    """G_M(circle gap) as an integer numerator over 2D."""
    if D<1 or M<4:raise ValueError("invalid circle or aperture")
    r=gap%D
    return max(0,2*D-M*min(r,D-r))


@dataclass(frozen=True)
class Tensor:
    tt:F
    tu:F
    uu:F
    def transport(self,J:tuple[tuple[F,F],tuple[F,F]])->"Tensor":
        a,b=J[0];c,d=J[1]
        return Tensor(a*a*self.tt+2*a*b*self.tu+b*b*self.uu,
            a*c*self.tt+(a*d+b*c)*self.tu+b*d*self.uu,
            c*c*self.tt+2*c*d*self.tu+d*d*self.uu)


@dataclass(frozen=True)
class Pressure:
    tensor:Tensor
    by_lag:tuple[F,...]          # each includes original 1/N normalization
    positive_edges:int
    considered_edges:int


def pressure(o:Overlap,M:int,H:int,*,scaled:tuple[int,...]|None=None)->Pressure:
    """Exact positive return pressure + causal tangent second moment.

    The marks use the original global elapsed time h. No independent
    phase/seed sampling. The scalar is the tt component in the unit clock.
    """
    if M<4 or not 1<=H<o.N:raise ValueError("invalid pressure horizon")
    states=source_states(o) if scaled is None else scaled
    if len(states)!=o.N or any((v-o.scaled[n])%o.Q for n,v in zip(range(o.start,o.end+1),states)):
        raise ValueError("changed bank or chronology")
    origin=origin_trace(o,states)
    den=2*o.D*o.N
    by=[];tu=F(0);uu=F(0);pos=0
    for h in range(1,H+1):
        val=0
        for i in range(o.N-h):
            w=tent_numerator(states[i+h]-states[i],o.D,M)
            if not w:continue
            pos+=1;val+=w
            j=origin[i+h]-origin[i]
            if j:
                v=j/h
                tu+=F(w,den)*v;uu+=F(w,den)*v*v
        by.append(F(val,den))
    return Pressure(Tensor(sum(by,F(0)),tu,uu),tuple(by),pos,sum(o.N-h for h in range(1,H+1)))


def return_edges(labels:tuple[object,...])->tuple[tuple[int,int,object],...]:
    """Indices of consecutive actual equal-label occurrences, no fake wrap."""
    prev={};out=[]
    for i,x in enumerate(labels):
        if x in prev:out.append((prev[x],i,x))
        prev[x]=i
    return tuple(out)


def hot_chains(labels:tuple[int,...],hot:set[int],H:int,L:int)->dict:
    if H<1 or L<1:raise ValueError("invalid chain scales")
    groups=defaultdict(list)
    for i,x in enumerate(labels):
        if x in hot:groups[x].append(i)
    mass=sum(map(len,groups.values()));short=0;runs=[]
    for xs in groups.values():
        length=1
        for a,b in zip(xs,xs[1:]):
            if b-a<=H:short+=1;length+=1
            else:runs.append(length);length=1
        runs.append(length)
    return {"mass":mass,"fibers":len(groups),"short_edges":short,"runs":len(runs),
            "long_chain_mass":sum(r for r in runs if r>=L)}


def weighted_force_budget(o:Overlap,labels:tuple[object,...]):
    """Coverage-weighted (p_cell) source forcing, normalized at overlap entry.

    Each genuine return span is used, but spans from different fibers are
    not counted as independent copies of the source. All four signed lanes.
    """
    if len(labels)!=o.N:raise ValueError("invalid marked partition")
    counts=Counter(labels);diff=[0]*(o.N+1)
    for i,j,x in return_edges(labels):
        diff[i+1]+=counts[x];diff[j+1]-=counts[x]
    coverage=[0]*o.N
    for i in range(1,o.N):
        coverage[i]=coverage[i-1]+diff[i]
        assert 0<=coverage[i]<=o.N
    taps=tuple(signed_taps(n) for n in range(o.start+1,o.end+1))
    D=lcm(*(r.denominator for ts in taps for r in ts))
    den=D*o.N*16**(o.N-1)
    w=[0]*4;total=[0]*4
    for i,ts in enumerate(taps,1):
        b=16**(o.N-1-i)
        for j,r in enumerate(ts):
            z=D*r;assert z.denominator==1
            w[j]+=coverage[i]*b*int(z)
            total[j]+=o.N*b*int(z)
    return tuple(F(x,den) for x in w),tuple(F(x,den) for x in total),tuple(coverage)


def reset_currents(entries:tuple[tuple[int,F],...])->tuple[tuple[F,...],F]:
    """Currents of a zero-start, piecewise literal tape with marked resets.

    Each delta is raw deviation from the original state at its entry.
    This deliberately altered tape is not the authentic four-pole source.
    """
    prev=F(0);last=0;curr=[]
    for a,delta in entries:
        if a<=last or abs(delta)>=1:raise ValueError("invalid same-winding reset")
        u=F(delta)/16**a
        curr.append(u-prev);prev=u;last=a
    return tuple(curr),sum(map(abs,curr),F(0))

"""Global chronological compatibility, carry-aware atlas and fixed-source locks.

All offsets are relative to the authentic original-zero BBP tape.
Dual reductions are not forward maps of raw origins.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, floor, lcm

from observational_succ.duck_bbp import tail_interval, forcing
from observational_succ.talisman_overlap import signed_taps
from observational_succ.talisman_transcendence import conductor_tower, gamma_inject
from observational_succ.talisman_composition import revelation_table, signed_lag_path
from observational_succ.talisman_activation import energy_intervals


@dataclass(frozen=True)
class Origin:
    clock: int
    D: int
    offset: F

    def __post_init__(self):
        if self.clock < 0 or self.D < 1 or self.D % 2 == 0:
            raise ValueError("odd historical chart")
        object.__setattr__(self, "offset", F(self.offset))
        if (self.D*self.offset).denominator != 1:
            raise ValueError("offset outside historical conductor")

    @property
    def numerator(self):
        return int(self.D*self.offset)

    @property
    def winding(self):
        return floor(self.offset)

    @property
    def raw_origin(self):
        return self.offset / 16**self.clock

    @property
    def odd_origin(self):
        q = self.offset.denominator
        return F(self.offset.numerator*pow(16,-self.clock,q)%q,q) if q>1 else F(0)

    def advance(self, clock, D):
        if clock < self.clock or D % self.D:
            raise ValueError("non-forward historical chart")
        ans=Origin(clock,D,self.offset*16**(clock-self.clock))
        assert ans.numerator%D==gamma_inject(self.D,D,self.numerator,clock-self.clock)
        return ans

    def defect(self, later):
        if later.clock < self.clock or later.D%self.D:
            raise ValueError("non-forward historical chart")
        return later.offset-self.advance(later.clock,later.D).offset


def projection_square(D,C,E,Fine,m,lag=0):
    """Masks for restriction after late averaging vs early averaging after
    restriction. The same character label transports by 16**lag.
    """
    if min(D,C,E,Fine)<1 or C%D or C%2==0 or D%E or C%Fine or lag<0:
        raise ValueError("nested odd groups and divisor cuts")
    early_label=pow(16,lag,D)*m%D
    return m%(C//Fine)==0, early_label%(D//E)==0, early_label


def coherent_cut(D,C,E):
    if min(D,C,E)<1 or C%2==0 or C%D or D%E:
        raise ValueError("nested odd groups and divisor cut")
    return (C//D)*E


def epoch(m, multiplier=1):
    """Global dyadic partition, declared exponent choices (not fitted)."""
    if m<0 or multiplier<1:
        raise ValueError("epoch scale")
    B=2**m
    L=2**(9*m//20)
    K=multiplier*2**((2*m+4)//5)
    return B,L,K


def crop_atlas(start,end,multiplier=1):
    """Full cells and boundary fragments, no half-open endpoint loss."""
    if not 1<=start<end or multiplier<1:
        raise ValueError("positive half-open crop")
    p=start; rows=[]
    while p<end:
        m=p.bit_length()-1
        B,L,K=epoch(m,multiplier)
        a=B+((p-B)//L)*L;b=a+L;c=min(end,b)
        rows.append((m,a,b,p,c,p==a and c==b,K))
        p=c
    return tuple(rows)


def crop_bound(start,end,K,epoch_energies,multiplier=1):
    """Selected whole-window energy upper bound using full global epochs.
    Returns exact weights and all cropped fragments, not just upper bound.
    """
    if K<1:
        raise ValueError("positive harmonic aperture")
    rows=crop_atlas(start,end,multiplier)
    if any(K>r[-1] for r in rows):
        raise ValueError("unpaid harmonic aperture")
    used={r[0] for r in rows if r[5]}
    bounds=tuple((m,F(2**m,end-start),F(epoch_energies[m])) for m in sorted(used))
    if any(not 0<=v for _,_,v in bounds):
        raise ValueError("negative energy bound")
    edges=tuple(r for r in rows if not r[5])
    error=F(K*sum(r[4]-r[3] for r in edges),end-start)
    return dict(cells=rows,epochs=bounds,edges=edges,error=error,
                upper=sum((w*v for _,w,v in bounds),error))


def verify_tower(tower):
    """Reject changed marks, conductor, force, origin or unwrapped lift."""
    if not tower:
        raise ValueError("empty source")
    first=tower[0]
    if (first.n,first.taps,first.force,first.D,first.scaled,
        first.ratio,first.increment)!=(0,(),0,1,0,1,0):
        raise ValueError("altered zero origin")
    prev=first
    for n,r in enumerate(tower[1:],1):
        taps=signed_taps(n);force=forcing(n);D=lcm(prev.D,force.denominator)
        ratio=D//prev.D;inc=D*force
        if (r.n,r.taps,r.force,r.D,r.ratio,r.increment,r.scaled)!=(
            n,taps,force,D,ratio,inc,16*ratio*prev.scaled+inc):
            raise ValueError("altered signed Gamma step")
        prev=r
    return True


def completed_intervals(tower,B,N,offset=F(0),extra=10):
    """Exact separate source and tail; one absolute clock, transport paid."""
    if not 0<=B<B+N<=len(tower) or extra<1:
        raise ValueError("paid timeline")
    verify_tower(tower)
    row=tower[B]
    origin=Origin(B,row.D,offset)
    lo,hi=tail_interval(B,N+extra)
    raw=F(row.scaled,row.D)+origin.offset
    out=[]
    for j in range(N):
        r=tower[B+j]
        u=F(r.scaled,r.D)+origin.advance(B+j,r.D).offset
        a,b=16**j*(raw+lo),16**j*(raw+hi)
        # Unwrapped completed phase and raw difference must agree.
        assert 0<=a-u<=b-u
        out.append((a,b))
    return tuple(out),(lo,hi)


def atlas_energy(tower,m,multiplier=1,offset=F(0),grid=4096,full_signed=True):
    B,L,K=epoch(m,multiplier)
    D=tower[B].D;E=tuple(r.D for r in tower[:B+1])
    iv,tail=completed_intervals(tower,B,B,offset)
    R=revelation_table(D,E,K,L)
    blocks=[]
    for j in range(0,B,L):
        a,b,marks=energy_intervals(iv[j:j+L],K,grid)
        blocks.append((j,j+L,F(L,B),a,b,marks))
    direct=tuple(sum((r[2]*r[i] for r in blocks),F(0)) for i in (3,4))
    signed=signed_lag_path(E,R,iv,K,L,grid) if full_signed else None
    if signed:
        assert max(direct[0],signed["final"][0])<=min(direct[1],signed["final"][1])
    return dict(B=B,L=L,K=K,origin=Origin(B,D,offset),intervals=iv,tail=tail,
                blocks=tuple(blocks),relations=R,conductors=E,energy=direct,signed=signed)


def distance_lower(iv):
    """Certified lower bound to the closest integer on a real interval."""
    lo,hi=map(F,iv)
    if lo>hi:raise ValueError("reversed interval")
    if floor(lo)!=floor(hi):return F(0)
    return min(lo-floor(lo),floor(lo)+1-hi)


def lock_run_cap(iv,eta=F(1,32)):
    """If all consecutive phases stay within eta of integers, error grows
    by exactly 16. Return max possible number of clocks, or None if interval
    fails to separate the starting phase from the integers.
    """
    eta=F(eta)
    if not 0<eta<F(1,17):raise ValueError("rigid near-lock radius")
    low=distance_lower(iv)
    if not low:return None
    n=0
    while low<=eta:
        n+=1;low*=16
    return n


def merge_variance_coeff(a,b):
    """Pair coefficients for weighted child energy minus parent energy.
    The form is (a*b/(a+b)^2)*|mean(left)-mean(right)|^2.
    Supports every ordered pair and is positive semidefinite, not
    an assertion that its arithmetic projection increments are positive.
    """
    if min(a,b)<1:raise ValueError("nonempty merge")
    n=a+b
    return tuple(tuple((F(1,n*a) if i<a and j<a else
                        F(1,n*b) if i>=a and j>=a else F(0))-F(1,n*n)
                       for j in range(n)) for i in range(n))


def fixed_grid_cap(iv, D, eta=F(1,32)):
    """Uniform finite run cap for every rational offset in (1/D)Z/Z,
    because dist(x+j/D,Z)>=dist(D*x,Z)/D. D is fixed at the origin.
    """
    eta=F(eta)
    if D<1 or D%2==0 or not 0<eta<F(1,17):
        raise ValueError("odd source grid and rigid radius")
    low=distance_lower(tuple(D*F(x) for x in iv))/D
    if not low:return None
    n=0
    while low<=eta:
        n+=1;low*=16
    return n

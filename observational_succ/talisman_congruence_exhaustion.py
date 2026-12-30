"""EC: exact affine readout factorization, grid census, and selected-origin probes.

The candidate average is not a bound at the original-zero section.
All phase reductions are readouts; immutable unwrapped Gamma marks survive.
"""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from math import ceil, floor, lcm, prod, comb

from observational_succ.duck_bbp import forcing, source_tail_budget, tail_interval
from observational_succ.talisman_origin_rigidity import raw_word, word_aperture
from observational_succ.talisman_chronological import epoch
from observational_succ.talisman_composition import late_anchors

@dataclass(frozen=True)
class Readout:
    age: int
    offset: F
    M: int

    def __post_init__(self):
        if self.age < 0 or self.M < 1:
            raise ValueError("readout domain")
        object.__setattr__(self, "offset", F(self.offset))

    def label(self, x):
        return floor(self.M * (16**self.age * F(x) + self.offset)) % self.M

    def breaks(self):
        """All interior discontinuities exactly, not floating phase samples."""
        rate = self.M * 16**self.age
        c = self.M * self.offset
        for j in range(floor(c)+1, ceil(c+rate)):
            yield (j-c)/rate

def graph_rank(vertices, edges):
    roots = {v:v for v in vertices}
    def root(v):
        while roots[v] != v:
            v = roots[v]
        return v
    for u,v in edges:
        roots[root(u)] = root(v)
    return len(roots) - len({root(v) for v in roots})

def separated_probability(readouts, edges):
    """Exact Haar collision graph probability, all labels arbitrary affine."""
    R = tuple(readouts)
    if not R or len({r.age for r in R}) != len(R):
        raise ValueError("distinct clocks required")
    M = R[0].M; h=0; q=M
    while q > 1 and q % 16 == 0:
        q //= 16; h+=1
    if q!=1 or any(r.M!=M for r in R) or any(
        b.age-a.age < max(1,h) for a,b in zip(sorted(R,key=lambda r:r.age),sorted(R,key=lambda r:r.age)[1:])):
        raise ValueError("nonseparated or nonradix aperture")
    return F(1,M**graph_rank(range(len(R)),edges))

def interval_census(readouts, predicate, S, shift=F(0), *, limit=2_000_000):
    """Exact event measure and grid count by half-open common refinement.

    Grid shift is canonical modulo 1/S, i.e. only reindexes candidates.
    Returns every accepted interval with exact count; not a sampling proof.
    """
    R=tuple(readouts)
    if S<1 or not R:
        raise ValueError("nonempty finite grid")
    if sum(r.M*16**r.age for r in R)>limit:
        raise ValueError("symbolic endpoint budget; use proven discrepancy")
    shift=F(shift)%F(1,S)
    cuts=sorted({F(0),F(1),*(x for r in R for x in r.breaks())})
    accepted=[];measure=F(0);count=0
    for a,b in zip(cuts,cuts[1:]):
        labels=tuple(r.label(a) for r in R)
        if predicate(labels):
            n=ceil(S*(b-shift))-ceil(S*(a-shift))
            assert n>=0
            accepted.append((a,b,n,labels));measure+=b-a;count+=n
    assert abs(F(count,S)-measure)<=F(len(cuts)-1,S)
    return measure,count,tuple(accepted),len(cuts)-1

def occupation_threshold(B,L,M):
    """Integer threshold 4 times maximal separated-class mean."""
    if B%L or min(B,L,M)<1:
        raise ValueError("equal complete cells")
    h=0;q=M
    while q>1 and q%16==0:q//=16;h+=1
    if q!=1 or h<1:raise ValueError("radix aperture")
    s=(L+h-1)//h
    t=max(1,(4*s+M-1)//M)
    # A fixed bin with >=t visits contains a t-element matching subset.
    # For each residue class there are at most s clocks; union bound.
    haar=min(F(1), F((B//L)*h*M*comb(s,t),M**t) if t<=s else F(0))
    return h,s,t,haar,F(M*h*(t-1),L)

def exceptional_grid_bound(B,L,M,S):
    h,s,t,haar,charge=occupation_threshold(B,L,M)
    if S<1 or S%2==0:raise ValueError("odd historical fiber")
    # Rebase each cell: 16^i permutes a shifted odd S-grid.  Only L
    # chronological cuts need refinement; then union-bound the cells.
    cells = M*(16**L-1)//15+1
    total=(B//L)*cells
    return dict(h=h,s=s,t=t,haar=haar,grid=min(F(1),haar+F(total,S)),charge=charge,
                atom_bound=total,local_atom_bound=cells)

def long_lag_moments(B,L,M,H,S):
    """Exact Haar mean, uniform finite-grid mean error and second moment.

    H>=h ensures every individual edge is a separated raw readout.
    Global centered variance uses rank-two events and a close-edge census.
    """
    if min(B,L,M,S)<1 or B%L or S%2==0 or not 0<=H<L:
        raise ValueError("atlas/grid domain")
    q=M;h=0
    while q>1 and q%16==0:q//=16;h+=1
    if q!=1 or h<1 or H<h:raise ValueError("paid separation required")
    mean=F((L-H-1)*(L-H),L*L)
    # Long charge is in [0,M], including for every candidate.
    local=1+M*(16**L-1)//15
    global_atoms=1+M*(16**B-1)//15
    return dict(mean=mean,mean_error=min(F(M),F(M*local,S)),
                haar_variance=F(8*M*h,B),
                grid_centered_second=F(8*M*h,B)+F(M*M*global_atoms,S))

def native_fiber(tower,B,K,L,bank=()):
    D=tower[B].D
    P=prod(a.p for a in late_anchors(tower,B,K,L))
    Q=prod(bank);E=lcm(Q,tower[B//8].D,P)
    if D%E:raise ValueError("bank/anchor not in native conductor")
    return D,E,D//E,P,Q

def translated_words(tower,B,M,offset=F(0)):
    """Exact unwrapped same-force branch. offset changes B-entry, not zero."""
    x=F(offset)
    out=[]
    for t in tower[B:2*B]:
        assert t.D%x.denominator==0
        shifted=x.numerator*(t.D//x.denominator)*16**(t.n-B)
        out.append(raw_word(t.n,t.D,t.scaled+shifted,M))
    return tuple(out)

def collision_counts(words,L,H):
    W=tuple(words);B=len(W)
    if not B or B%L or H<0:raise ValueError("complete atlas")
    M=W[0].M;cells=[];pairs=[]
    for i in range(0,B,L):
        counts=Counter(w.residue for w in W[i:i+L])
        loc={}
        for w in W[i:i+L]:loc.setdefault(w.residue,[]).append(w.clock)
        short=long=0
        for w,inds in sorted(loc.items()):
            for j,a in enumerate(inds):
                for b in inds[j+1:]:
                    if b-a<=H:short+=2
                    else:long+=2
                    pairs.append((a,b,w,b-a<=H))
        assert sum(v*v for v in counts.values())==L+short+long
        cells.append((i,tuple(sorted(counts.items())),short,long))
    z=sum(c[3] for c in cells);short=sum(c[2] for c in cells)
    return dict(total=B+short+z,long=z,short=short,charge=F(M*(B+short+z),B*L),
                long_charge=F(M*z,B*L),cells=tuple(cells),pairs=tuple(pairs))

def lock_entry(tower,B,S,M):
    """Construct anchored maximal raw collision branch with rational bounds.

    Exact upper/lower tail bounds retained. Raises if the reserve is too
    small; no presumed asymptotics at finite B.
    """
    U=F(tower[B].scaled,tower[B].D)
    # Uniform lower tail <= all T(n), by monotonicity of source.
    low=forcing(2*B)/16
    upper=source_tail_budget(B)
    epsilon=low/(4*16**(B-1))
    if M*(upper+low/4)>=1 or F(8,S)>epsilon:
        raise ValueError("insufficient certified lock margin")
    # From a descendant raw state, get certified completed entry interval.
    depth=2*B+8
    if depth>=len(tower):raise ValueError("need descendant precision")
    R=tower[depth]
    lo=F(R.scaled,R.D*16**(depth-B))
    hi=lo+source_tail_budget(depth)/16**(depth-B)
    k=floor(lo)+1
    j=floor(S*(k+epsilon/2-lo))
    if j%S==0:j-=1
    shift=F(j,S)
    error=(lo+shift-k,hi+shift-k)
    assert 0<error[0]<=error[1]<=epsilon
    W=translated_words(tower,B,M,shift)
    assert all(w.residue==M-1 for w in W)
    return shift,k,error,(low,upper),W

def native_carry_run(words, lag):
    """A consecutive equality ridge cannot reset its integer winding.

    Return exact signed lag-gap residuals, force gaps, winding and full
    run segments. Run forcing is from the native four-pole rational law.
    """
    W=tuple(words);M=W[0].M
    if not 1<=lag<len(W) or M<32:raise ValueError("lag/run domain")
    out=[];prev=None
    for i,(a,b) in enumerate(zip(W,W[lag:])):
        if b.clock-a.clock!=lag or a.M!=M or b.M!=M:
            raise ValueError("contiguous clock domain")
        if a.residue!=b.residue:
            prev=None;continue
        winding=(b.quotient-a.quotient)//M
        e=F(b.scaled,b.D)-F(a.scaled,a.D)-winding
        assert abs(e)<F(1,M)
        gap=None
        if prev is not None:
            pn,pw,pe,_=prev
            assert pn+1==a.clock
            gap=forcing(b.clock)-forcing(a.clock)
            assert gap<0
            assert e==16*pe+gap+16*pw-winding
            if F(17,M)+abs(gap)<1:
                assert winding==16*pw and e==16*pe+gap
        prev=(a.clock,winding,e,gap)
        out.append(prev)
    return tuple(out)

def fresh_prime_mark(a,b,p,birth):
    """Native segment p-primary residual, for a paid fresh -1/p tap.

    Congruence check does not assert the fine real remainder is zero.
    """
    if not (a.clock<birth<=b.clock and p==8*birth-3
            and p>8*a.clock-2 and p>4*b.clock and a.D%p and b.D%p==0
            and b.D%(p*p) and a.M==b.M):
        raise ValueError("fresh single-prime segment domain")
    from observational_succ.talisman_overlap import prime
    if not prime(p):raise ValueError("prime required")
    scaled=(b.scaled-(b.D//a.D)*a.scaled)
    unit=scaled*pow(b.D//p,-1,p)%p
    expected=(-pow(16,b.clock-birth,p))%p
    assert unit==expected
    # Subtracting any integer winding leaves the p-primary unit unchanged.
    e_num=b.M*scaled-(b.quotient-a.quotient)*b.D
    assert e_num==(b.remainder-a.remainder*(b.D//a.D))
    assert e_num*pow(b.D//p,-1,p)%p==b.M*expected%p
    return p,birth,unit,e_num

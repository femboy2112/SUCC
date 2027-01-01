"""Marked convolutional equilibrium and conditional Green pressure.

Native finite BBP overlap only; no ensemble, physical, or selected-limit claim.
All energies use exact rational arithmetic on a declared 16-child circle.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache

from observational_succ.talisman_history import atom, refine, history, diagonal_packet
from observational_succ.talisman_tensor import (
    source_states, edge_packet, gamma_one, gamma_inverse, origin_trace,
)


def fold(terms):
    out = defaultdict(F)
    for x, w in terms:
        out[F(x)] += F(w)
    return tuple(sorted((x, w) for x, w in out.items() if w))


def convolution(left, right):
    """Folded output AND the full ordered multiplication journal."""
    journal = tuple((F(a), F(b), F(c), F(d)) for a, c in left for b, d in right)
    return fold((a+b, c*d) for a, b, c, d in journal), journal


def zero_current(terms):
    """delta_1-delta_0 is total-charge neutral, NOT the zero measure."""
    return convolution(terms, ((1, 1), (0, -1)))[0]


def difference(left, right):
    return fold(tuple(left)+tuple((x, -w) for x, w in right))


def bernoulli(x):
    x = F(x) % 1
    return x*x-x+F(1, 6)


def green_pair(x, y):
    return sum((a*b*bernoulli(F(i-j, len(x))) for i, a in enumerate(x)
                for j, b in enumerate(y)), F(0))


def current_energy(sigma):
    """Native B2 energy on equally spaced points, zero-sum signed source."""
    sigma = tuple(map(F, sigma))
    if len(sigma) < 2 or sum(sigma):
        raise ValueError("nontrivial grid and neutral signed charge required")
    s = F(0)
    partial = []
    for a in sigma:
        s += a
        partial.append(s)
    mean = sum(partial)/len(sigma)
    return F(2, len(sigma))*sum((a-mean)**2 for a in partial)


def capacity(m=16):
    return F(m*m-1, 6*m*m)


def dipole(m=16):
    return F(2*(m-1), m*m)


@lru_cache(maxsize=4096)
def row_energy(counts):
    m, k = len(counts), sum(counts)
    if m < 2 or k <= 0 or min(counts) < 0:
        raise ValueError("empty or invalid histogram")
    if max(counts) == k:
        return capacity(m)
    return current_energy(tuple(F(c,k)-F(1,m) for c in counts))


def conditional_pressure(parent, child, m=16):
    """Mean Green norm-squared of p(child|parent)-uniform on common marks."""
    parent, child = tuple(parent), tuple(child)
    if not child or len(parent) != len(child):
        raise ValueError("unmatched or empty occurrence tape")
    counts = defaultdict(Counter)
    for p, y in zip(parent, child):
        if not isinstance(y, int) or not 0 <= y < m:
            raise ValueError("outside declared child grid")
        counts[p][y] += 1
    return sum((F(sum(c.values()),len(child))*row_energy(tuple(c[i] for i in range(m)))
                for c in counts.values()), F(0))


@dataclass(frozen=True)
class Ward:
    depth: int
    marked: int
    pressure: F
    accessible: F
    complementary: F
    primary: F
    readout_pressure: F
    seams: int


def level_ward(H, j, accessible=None):
    """Nested actual partitions W -> (W,V) -> (W,V,C) -> (W,V,C,B)."""
    W = H.words[j]
    E = tuple(w1-16*w for w,w1 in zip(W,H.words[j+1]))
    A,S,C,B = H.readouts[j],H.seams[j],H.complements[j],H.primary[j]
    V = (None,)*len(W) if accessible is None else tuple(accessible)
    if (len(V) != len(W) or not all(len(t)==len(W) for t in (E,A,S,C,B))
            or any(s not in (0,1) or e != a+s for e,a,s in zip(E,A,S))):
        raise ValueError("mismatched marked partition or seam")
    p0 = conditional_pressure(W,E)
    p1 = conditional_pressure(zip(W,V),E)
    p2 = conditional_pressure(zip(W,V,C),E)
    p3 = conditional_pressure(zip(W,V,C,B),E)
    pA = conditional_pressure(W,A)
    assert p3 == capacity()
    assert 0 <= p0 <= p1 <= p2 <= p3
    alpha=F(sum(S),len(W))
    assert p3-p2 <= dipole()*alpha
    assert abs(p0-pA) <= F(1,8)*alpha
    return Ward(j,len(W),p0,p1-p0,p2-p1,p3-p2,pA,sum(S))


@dataclass(frozen=True)
class Transport:
    depth: int
    paid: int
    boundary: int
    pressure: F
    boundary_pressure: F
    boundary_release: F


def transported_pressure(o, H, j, *, scaled=None):
    """CH-02 pullback of all interior edges, PLUS untransported boundary."""
    if not 0 <= j < len(H.readouts) or j >= o.N:
        raise ValueError("invalid interior depth")
    states = source_states(o) if scaled is None else tuple(scaled)
    if (len(states) != o.N or H.force_mismatches
            or any((z-o.scaled[n])%o.Q for n,z in zip(range(o.start,o.end+1),states))
            or any(states[i+1]-16*states[i] != o.Q*o.complement_force(n)
                   for i,n in enumerate(range(o.start,o.end)))):
        raise ValueError("literal chronological tape required")
    words, nexts = [], []
    for i in range(o.N-j):
        if j:
            p=diagonal_packet(o,o.start+i,j,scaled=states)
            # Reconstruct from time endpoint and subtract the carried full
            # impulse; compare both the unwrapped numerator and split.
            restored=states[i+j]-o.Q*p.complement_impulse
            assert restored==p.depth_atom.integer(o.L,o.Q)
        else:
            restored=states[i]
        a=atom(restored,o.L,o.Q)
        assert a.integer(o.L,o.Q)==16**j*states[i]
        assert (a.complement,a.primary)==(H.complements[j][i],H.primary[j][i])
        words.append(a.winding % 16**j)
        nexts.append(refine(a,o.L,o.Q).digit)
    E=tuple(b-16*a for a,b in zip(H.words[j],H.words[j+1]))
    assert tuple(words)==H.words[j][:o.N-j] and tuple(nexts)==E[:o.N-j]
    Pin=conditional_pressure(words,nexts)
    Pall=conditional_pressure(H.words[j],E)
    if not j:
        return Transport(j,o.N,0,Pin,F(0),F(0))
    Ptail=conditional_pressure(H.words[j][-j:],E[-j:])
    epsilon=F(j,o.N)
    release=(1-epsilon)*Pin+epsilon*Ptail-Pall
    # Mixture variance bounded by maximum dipole energy (1/2).
    assert 0<=release<=epsilon/2
    assert abs(Pall-Pin)<=epsilon*(capacity()+F(1,2))
    return Transport(j,o.N-j,j,Pin,Ptail,release)


@dataclass(frozen=True)
class Arrow:
    n: int
    m: int
    start: F
    end: F
    predicted: F
    signed_lanes: tuple
    translation_tape: tuple
    primary_start: F
    primary_end: F
    complement_start: F
    complement_end: F
    residual: F
    overflow: int
    raw_current: tuple
    winding_before: int
    winding_after: int
    start_atom: object
    end_atom: object
    predicted_atom: object


def arrow(o,n,m,*,scaled=None,subset=None):
    """Same-source affine convolution; chronological degree and winding kept."""
    states=source_states(o) if scaled is None else tuple(scaled)
    p=edge_packet(o,states,n,m)
    sub=tuple(t.p for t in o.ports) if subset is None else tuple(subset)
    a,b=F(states[n-o.start],o.D),F(states[m-o.start],o.D)
    A,_=o.frame(n,sub); B,_=o.frame(m,sub)
    h=m-n
    assert B==16**h*A
    pred=16**h*a+sum(p.signed_force)
    folded=((16**h*a,F(1)),)
    translation_tape=[]
    for lane in p.signed_force:
        folded,journal=convolution(folded,((lane,1),))
        translation_tape.extend(journal)
    assert folded==((pred,F(1)),) and len(translation_tape)==4
    assert b-pred==p.residual
    assert (b-B)-16**h*(a-A)-sum(p.signed_force)==p.residual
    left,right=((pred,1),),((b,1),)
    cur=zero_current(difference(left,right))
    assert (not cur)==(b==pred)
    z=pred*o.D
    assert z.denominator==1
    aa,bb,pp=atom(states[n-o.start],o.L,o.Q),atom(states[m-o.start],o.L,o.Q),atom(int(z),o.L,o.Q)
    return Arrow(n,m,a,b,pred,p.signed_force,tuple(translation_tape),A,B,a-A,b-B,p.residual,
                 p.primary_overflow,cur,aa.winding,bb.winding,aa,bb,pp)


def origin_ledger(o, candidate):
    """Native G_1/G_-1 with entry retained; no force-only authentication."""
    candidate=tuple(candidate)
    base=source_states(o)
    if len(candidate)!=o.N:
        raise ValueError("wrong chronology")
    error=tuple(F(a-b,o.D) for a,b in zip(candidate,base))
    impulse=gamma_inverse(error)
    assert gamma_one(impulse)==error
    normalized=origin_trace(o,candidate)
    assert normalized==tuple(e/16**n for n,e in zip(range(o.start,o.end+1),error))
    return error,impulse,normalized

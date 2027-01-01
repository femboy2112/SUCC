"""CS: fixed-origin, word-independent circular compression observable.

All numerical bounds use rational arithmetic. Phase bins used for numerical
enclosures are NOT the aperture words whose collisions are being bounded.
"""
from fractions import Fraction as F


def parameters(L, M):
    if not 1 <= M or not 1 <= L:
        raise ValueError("positive cell and aperture")
    q = (L+M-1)//M
    return q, F(q, M*L)


def gaps(phases, q):
    x = sorted(F(v)%1 for v in phases)
    L = len(x)
    if not 1 <= q <= L:
        raise ValueError("rank outside cell")
    y = x + [v+1 for v in x]
    return tuple(y[i+q]-y[i] for i in range(L))


def compression(phases, M):
    L = len(phases)
    q, eta = parameters(L, M)
    return F(q,L*L)*sum((1/(s+eta) for s in gaps(phases,q)), F(0))


def defect(phases, M):
    L = len(phases)
    q, eta = parameters(L,M)
    mean = F(q,L)+eta
    return sum(((s+eta-mean)**2/(mean*(s+eta))
                for s in gaps(phases,q)),F(0))/L


def charge_bound(score, L, M):
    """Bounds all off-diagonal pairs, so also every long-lag census."""
    q, _ = parameters(L,M)
    score = F(score)
    if score < F(M,M+1):
        raise ValueError("score below Jensen floor")
    # For q=1, N(N-1)<=2(N-1)^2 on every non-singleton bin.
    # For q>1, split N<2q vs N>=2q.
    return min(F(M*(L-1),L), 4*score if q == 1
               else F(M*(2*q-2),L)+8*score)


def interval_score(floors, M, bits=48, reciprocal_bits=32):
    """Outward bound for the compression of the actual (not rounded) phases.

    floors: exact floors of 2**bits * phase, in original chronology.
    The sorted order statistics lie in sorted floor intervals even if tied.
    The returned marks retain chronological indices and every gap enclosure.
    """
    L = len(floors)
    q, eta = parameters(L,M)
    P, V = 1<<bits, 1<<reciprocal_bits
    if any(not 0<=v<P for v in floors):
        raise ValueError("out of phase chart")
    order = sorted(enumerate(floors),key=lambda p:(p[1],p[0]))
    x = [p[1] for p in order]
    ext = x + [v+P for v in x]
    lo_sum=hi_sum=0
    marks=[]
    for i in range(L):
        d=ext[i+q]-x[i]
        a,b=max(0,d-1),min(P,d+1)
        low,high=F(a,P)+eta,F(b,P)+eta
        u=(V*high.denominator)//high.numerator
        v=-((-V*low.denominator)//low.numerator)
        lo_sum+=u;hi_sum+=v
        marks.append((order[i][0],order[(i+q)%L][0],a,b,u,v))
    return (max(F(M,M+1),F(q*lo_sum,L*L*V)),
            min(F(M),F(q*hi_sum,L*L*V)),tuple(marks))


def offdiag(phases,M,shift=F(0),H=0):
    """Direct witness census; not an input of compression()."""
    L=len(phases)
    words=[int(((F(x)-shift)%1)*M) for x in phases]
    return F(2*M,L*L)*sum(words[i]==words[j] for i in range(L)
                            for j in range(i+H+1,L))


def tail_factor(L,M,delta):
    """Transfer factor for matched circle motions of size <=delta.
    
    Existence of a common seam outside all moves follows from L*delta<1.
    The slightly stronger 2L*delta<1 also allows symmetric arc bounds.
    """
    delta=F(delta)
    if delta<0 or 2*L*delta>=1:
        raise ValueError("common seam not certified")
    _, eta=parameters(L,M)
    return 1+2*delta/eta


def four_pole_tail_drift(B,L):
    """Uniform T(n)-T(n+1) integrated on the literal four-pole numerator.

    P(x)=(1-x)(4+4x+4x²+2x³+x⁴)<=15(1-x).
    1-x**8<=8(1-x); geometric weight sum=1/15.
    The resulting width is valid after removing a common cell translation.
    """
    if B<1 or L<1:
        raise ValueError("positive native atlas")
    return F(16*(L-1),(8*B+1)*(8*B+2)*(8*B+3))

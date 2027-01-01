"""Exact arithmetic bridge between inverse branches and the marked Ascensio carrier."""
from fractions import Fraction as Q
from functools import lru_cache
from observational_succ.cucc import actual_step
from observational_succ.marked_affine import Affine23, MarkedPath, diagonal
from observational_succ.ascensio_observers import gamma, first_birth, masked_family

ANCHORS = (21, 3, 27, 9, 33, 15, 39)

def rail(x, j):
    if j < 0:
        raise ValueError("nonnegative rail displacement")
    return (4**j * (3*x+1)-1)//3

def phase(x, r):
    """Unique j mod 3**r with 4**j = 1+3*x mod 3**(r+1)."""
    if r < 0:
        raise ValueError("negative depth")
    j, h, mod = 0, 1, 3
    for _ in range(r):
        mod *= 3
        j = next(j+t*h for t in range(3)
                 if pow(4, j+t*h, mod) == (1+3*x)%mod)
        h *= 3
    return j

def phase_label(x):
    # Apply R^(-phase) modulo 21 to reach unique 3-divisible representative.
    return rail(x % 21, (-phase(x, 1)) % 3) % 21

def anchor_for(x):
    return next(m for m in ANCHORS if m % 21 == phase_label(x))

def phase_witness(x, r, lower=0):
    """Rooted lift congruent to x mod 7*3**r and strictly above lower."""
    if r < 1:
        raise ValueError("depth >= 1")
    m = anchor_for(x)
    j = (phase(x,r)-phase(m,r)) % (3**r)
    y = rail(m,j)
    while y <= lower:
        y = rail(y,3**r)
    return y

def inverse(y,a):
    if y < 1 or y % 2 != 1 or a < 1:
        raise ValueError("positive odd endpoint and positive label")
    num = (1 << a)*y-1
    if num % 3:
        raise ValueError("illegal inverse")
    return num//3

def trace(x, limit=10000):
    """Bounded root-cut witness, never a termination assertion."""
    if type(x) is not int or x < 1 or x % 2 == 0:
        raise ValueError("positive odd seed required")
    w=[]
    for _ in range(limit):
        if x == 1:
            return tuple(w)
        a,x = actual_step(x)
        w.append(a)
    if x==1:
        return tuple(w)
    raise ValueError("no root witness within bound")

def compile_rail(w,b=0,r=0,lower=0):
    """Realize arbitrary valuation prefix on root rail; prescribe source mod 3**r."""
    w=tuple(w)
    if any(a<1 for a in w) or r<0 or lower<0:
        raise ValueError("positive word, nonnegative depth and lower bound")
    A=Affine23.word(w)
    P,H,C=2**A.V,3**A.n,int(A.C)
    mod=3**(A.n+r+1)
    target=(C+H*b)*pow(P,-1,mod)
    k=phase(target,A.n+r) or 3**(A.n+r)
    while True:
        y=(4**k-1)//3
        x=(P*y-C)//H
        if x>lower:
            break
        k+=3**(A.n+r)
    assert P*y==H*x+C
    return x, w+(2*k,)

def compile_joint(w,b,r,lower=0):
    """Realize a word and joint 7/3 cylinder using rooted terminal contacts."""
    w=tuple(w)
    if any(a<1 for a in w) or r<1 or lower<0:
        raise ValueError("positive word, depth >= 1, nonnegative lower")
    A=Affine23.word(w)
    P,H,C=2**A.V,3**A.n,int(A.C)
    mod=7*3**(A.n+r)
    y=phase_witness((C+H*b)*pow(P,-1,mod),A.n+r,(C+H*lower)//P)
    x=(P*y-C)//H
    assert P*y==H*x+C
    # y=R^j(m) has same successor as its anchor m.
    m=anchor_for(y)
    aw=trace(m)
    a0,z=actual_step(m)
    a,z2=actual_step(y)
    assert z==z2
    return x,w+(a,)+aw[1:]

def triad(x):
    """Return (three siblings, slot, unique multiple-of-three sibling)."""
    a,y=actual_step(x)
    a0=1 if a%2 else 2
    t,s=divmod((a-a0)//2,3)
    siblings=tuple(inverse(y,a0+6*t+2*j) for j in range(3))
    m=next(z for z in siblings if z%3==0)
    return siblings,s,m

def split(x):
    _,s,m=triad(x)
    return m,s

def join(m,s):
    if m%3 or s not in (0,1,2):
        raise ValueError("boundary contact and valid slot required")
    return triad(m)[0][s]

def compress(x):
    return split(x)[0]//3

def path_weight(w):
    """Probability of the prescribed inverse word, before root-loop resummation."""
    w=tuple(w)
    return Q(3**len(w),2**(sum(w)+sum(a%2 for a in w)))

def discharge_mass(m,limit=10000):
    if m%3:
        raise ValueError("boundary contact required")
    return 4*path_weight(trace(m,limit))

@lru_cache(None)
def survival(n):
    """Exact S_n table on mod 3**(n+1), integer common denominator."""
    if n<0:
        raise ValueError("nonnegative depth")
    if n==0:
        return (0,1,1),1
    prev,den=survival(n-1)
    L=3**n
    M=3*L
    weights=tuple(3*4**(L-1-j) for j in range(L))
    table=[]
    for y in range(M):
        if y%3==0:
            table.append(0)
            continue
        a0=1 if y%3==2 else 2
        z=pow(2,a0,M)*y%M
        total=0
        for wt in weights:
            total+=wt*prev[((z-1)//3)%L]
            z=4*z%M
        table.append(total)
    return tuple(table),den*(4**L-1)

def survival_bound(n):
    nums,den=survival(n)
    return Q(max(nums),den)

def expected_bound(n):
    if n<1:
        raise ValueError("positive depth")
    return sum((survival_bound(j) for j in range(n)),Q())/(1-survival_bound(n))

def native_route(x,w,epoch=0):
    """Keep ordered native affine carry, states and reversible Gamma lanes."""
    w=tuple(w)
    states=tuple(int(c.arch) for c in MarkedPath(diagonal(x,"valence",epoch),w).replay())
    prefixes=tuple(Affine23.word(w[:i]) for i in range(len(w)+1))
    lanes={
        "state":states,
        "V":tuple(a.V for a in prefixes),
        "C":tuple(int(a.C) for a in prefixes),
        "charge":tuple(a.V-2*a.n for a in prefixes),
        "debt":tuple(13*a.n-8*a.V for a in prefixes),
        "fibonacci":tuple(34*a.V-55*a.n for a in prefixes),
    }
    transformed={k:gamma(v,Q(3,2),16) for k,v in lanes.items()}
    assert all(gamma(v,Q(-3,2),16)==lanes[k] for k,v in transformed.items())
    return states,prefixes,lanes,transformed

def phase_masks(r,lanes):
    bank=((3,r),(7,1))
    epoch=max(first_birth(p,k) for p,k in bank)
    return epoch,masked_family(epoch,bank,lanes)

def decode_positive_word(n,V,C):
    """Partial inverse of complete native positive-word affine coordinates."""
    if any(type(z) is not int for z in (n,V,C)) or n<0 or V<0 or C<0:
        raise ValueError("nonnegative integral coordinates required")
    if n==0:
        if V or C:
            raise ValueError("empty word must be the identity")
        return ()
    out=[]
    for length in range(n,1,-1):
        delta=C-3**(length-1)
        if delta<=0:
            raise ValueError("nonpositive tail carry")
        a=(delta&-delta).bit_length()-1
        if a<1:
            raise ValueError("nonpositive valuation")
        out.append(a)
        C=delta>>a
    last=V-sum(out)
    if C!=1 or last<1:
        raise ValueError("invalid terminal carry or valuation")
    return tuple(out+[last])

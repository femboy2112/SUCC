"""Positive shell ensembles and exact no-omission cylinder/child compilers."""
from pathlib import Path
from fractions import Fraction as Q
from math import gcd
import sys
EC=Path(__file__).resolve().parents[1]/"principia_exhaustionis_causalis"
sys.path.insert(0,str(EC))
from exhaustion import Signal, actual_history, depth, horizon, first_extract, rail_primitive, rail_lift
sys.path.remove(str(EC))
from observational_succ.ascensio_observers import gamma, first_birth, masked_family
from observational_succ.cucc import actual_step

def shell(k):
    if type(k) is not int or k<0:raise ValueError("nonnegative centered source")
    return (k+1).bit_length()-1

def endpoints(l):
    if type(l) is not int or l<0:raise ValueError("nonnegative shell")
    return 2**l-1,2**(l+1)-2

def atom_weight(k):
    return Q(3,4*8**shell(k))

def shell_weight(l):
    return Q(3,4**(l+1))

def tail(l):
    return Q(1,4**(l+1))

def rail_mass(x):
    """Exact mass on primitive's complete co-terminal rail."""
    z,j=rail_primitive(x)
    if j:raise ValueError("primitive required")
    k=(z-1)//2
    special=(k+1)&k==0
    return atom_weight(k)*Q(71 if special else 64,63)

def rail_tail(x,J):
    """j>=J>=1 geometric remainder, no omitted children."""
    if J<1:raise ValueError("positive rail cutoff")
    return atom_weight((rail_lift(x,J)-1)//2)*Q(64,63)

def canonical(s):
    U=(-s.B*pow(s.H,-1,s.P))%s.P
    W=(s.H*U+s.B)//s.P
    assert 0<=W<s.H
    return U,W

def deck(s,l):
    lo,hi=endpoints(l);U,W=canonical(s)
    L=max(0,-((U-lo)//s.P));R=(hi-U)//s.P
    return U,W,L,R

def deck_count(s,l):
    _,_,L,R=deck(s,l)
    return max(0,R-L+1)

def phase_depth(s):
    q=s.H//gcd(s.H,s.B);d=0
    while q>1:
        assert q%3==0;q//=3;d+=1
    return d

def children(s,l):
    """Finite complete valuation subdivision, with actual source deck interval."""
    _,hi=endpoints(l);bound=2*(s.n+1)+(2*hi+1).bit_length()-1
    for a in range(1,bound-s.V+1):
        t=s.append(a)
        if deck_count(t,l):yield t

def shell_paths(l,n):
    if n<0:raise ValueError("nonnegative horizon")
    layer=[Signal()]
    for _ in range(n):
        nxt=[]
        for s in layer:
            ch=list(children(s,l))
            assert sum(deck_count(t,l) for t in ch)==deck_count(s,l)
            nxt.extend(ch)
        layer=nxt
    assert sum(deck_count(s,l) for s in layer)==2**l
    return tuple(layer)

def shell_row(l,n):
    """Mass and exact positive root count, via whole affine cylinders."""
    rooted=0;soft=Q(0);low=[]
    for s in shell_paths(l,n):
        U,W,L,R=deck(s,l);count=R-L+1;d=phase_depth(s)
        root=int(W==0 and L==0)
        rooted+=root;soft+=Q(count,3**d)
        low.append((s.w,U,W,L,R,d,root))
    return rooted,soft,tuple(low)

def extraction_shell(l,h):
    """Disjoint first-extraction cylinders, exact exhaustive root complement."""
    lo,hi=endpoints(l);N=horizon(2*hi+1,h)
    nodes=[Signal()];hit=0;rest=0;leaves=[]
    for s in nodes: # append only below N; chronology retained
        U,W,L,R=deck(s,l);count=R-L+1;d=phase_depth(s)
        if d>=h:
            hit+=count;leaves.append((s.w,U,W,L,R,d,True))
        elif s.n==N:
            assert count==1 and W==0 and L==0
            rest+=count;leaves.append((s.w,U,W,L,R,d,False))
        else:
            ch=list(children(s,l))
            assert sum(deck_count(t,l) for t in ch)==count
            nodes.extend(ch)
    assert hit+rest==2**l
    return hit,tuple(leaves)

def inverse_cap(y,X):
    """All positive odd accelerated preimages <=X; no child omitted."""
    if y%3==0:return ()
    a=1 if y%3==2 else 2
    x=(2**a*y-1)//3
    out=[]
    while x<=X:
        assert actual_step(x)==(a,y)
        out.append((x,a));x=4*x+1;a+=2
    return tuple(out)

def inverse_roots(X,n):
    """All sources <=X rooted by n, preserving individual valuation words.
    Intermediate bounds grow from source cap, NOT capped by X.
    """
    if X<1 or n<0:raise ValueError("nonnegative budget")
    layer={1:()}
    for i in range(n-1,-1,-1):
        bound=((X+1)*3**i)//2**i-1
        nxt={}
        for y,tailword in layer.items():
            for x,a in inverse_cap(y,bound):
                assert x not in nxt
                nxt[x]=(a,)+tailword
        layer=nxt
    return layer

def literal(x,n):
    states=[x];w=[]
    for _ in range(n):
        y=3*x+1;a=0
        while y%2==0:y//=2;a+=1
        x=y;w.append(a);states.append(x)
    return tuple(w),tuple(states)

def weight_receipt(L,n,alpha=Q(3,2)):
    """Keep per-source actual marks; only then sum the finite rational lanes."""
    sources=range(1,2*(2**(L+1)-2)+2,2)
    weighted=[Q(0)]*(n+1);ground=[Q(0)]*(n+1)
    # All primitive marks and histories retained in the receipt.
    marks=[];transformed=[Q(0)]*(n+1)
    for x in sources:
        states,sigs=actual_history(x,n)
        lane=tuple(Q(1,3**depth(y,i)) for i,y in enumerate(states))
        g=tuple(Q(y==1) for y in states);mu=atom_weight((x-1)//2)
        filtered=gamma(lane,alpha,1)
        for i in range(n+1):
            weighted[i]+=mu*lane[i];ground[i]+=mu*g[i];transformed[i]+=mu*filtered[i]
        marks.append((x,ssword(sigs),states))
    assert tuple(transformed)==gamma(tuple(weighted),alpha,1)
    assert gamma(tuple(transformed),-alpha,1)==tuple(weighted)
    assert all(0<=g<=f<=1-tail(L) for g,f in zip(ground,weighted))
    for i,(f,g) in enumerate(zip(weighted,ground)):assert f-g<=Q(7,4*2**i)
    return tuple(weighted),tuple(ground),tuple(marks)

def ssword(sigs):return sigs[-1].w

def paid_counts(counts,l):
    m=1
    while 3**m<=2**l:m+=1
    # Exact nonnegative count bound; zero turn iff no unresolved child.
    if any(type(c) is not int or not 0<=c<=2**l for c in counts):raise ValueError("count bound")
    epoch=first_birth(3,m)
    family=masked_family(epoch,((3,m),),dict(enumerate(counts)))
    result=[]
    for (i,c),(t,) in family.rows:
        assert t==Q(c,3**m) and (t==0)==(c==0)
        result.append((i,c,str(t)))
    return epoch,m,result

def alias_bound(n,h):
    """Upper mass of nonroot prefixes with d_n<=h, for every source ensemble."""
    return min(Q(1),Q(4*3**(2*h),4**n))

def moving_depth(n,L):
    """Exact aperture on shells <=L, when depth <=n is possible."""
    m=0
    while 3**m*2**n<3**n*2**(L+1):m+=1
    return m

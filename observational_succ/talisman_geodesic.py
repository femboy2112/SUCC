"""Exact causal target alignment, cyclic symmetry bands and energy geodesics.

The field is a finite counting-measure Hilbert object. No physical metric,
arbitrary chart flatness, or selected OT-08 upper bound is assumed.
"""
from collections import Counter,defaultdict
from dataclasses import dataclass
from fractions import Fraction as F

from observational_succ.talisman_innovation import (
    BASE,quadratic,ladder,check_chronological_words,counts,
)
from observational_succ.talisman_memory import lag_deletion, digits

K=16
BANDS=(2,4,8,16)
CAP=tuple(F(m,32) for m in BANDS)
U=(F(1,16),)*16


def project_sym(v,m):
    """Orthogonal averaging over cosets mod m, m|16."""
    if len(v)!=K or m not in (1,*BANDS):raise ValueError("invalid symmetry")
    s=[sum(v[e] for e in range(r,K,m)) for r in range(m)]
    return tuple(F(m,K)*s[e%m] for e in range(K))


def band(v,m):
    if m not in BANDS:raise ValueError("invalid band")
    return tuple(a-b for a,b in zip(project_sym(v,m),project_sym(v,m//2)))


def norm2(v):return sum((x*x for x in v),F(0))
def sub(v,w):return tuple(a-b for a,b in zip(v,w))
def dot(v,w):return sum((a*b for a,b in zip(v,w)),F(0))


def conditional(labels,ys):
    C=counts(labels,ys)
    p={w:tuple(F(c[e],sum(c.values())) for e in range(K)) for w,c in C.items()}
    return tuple(p[w] for w in labels)


def _band_gram(c,m):
    """Unnormalized squared band norm for one integer digit census."""
    high=[0]*m;low=[0]*(m//2)
    for e,v in c.items():
        high[e%m]+=v;low[e%(m//2)]+=v
    return F(m*sum(x*x for x in high)-(m//2)*sum(x*x for x in low),K)


def band_bias(labels,ys):
    C=counts(labels,ys);N=len(ys)
    b=tuple(sum((_band_gram(c,m)/sum(c.values()) for c in C.values()),F(0))/N for m in BANDS)
    assert all(0<=x<=c for x,c in zip(b,CAP))
    assert sum(b)==quadratic(labels,ys)
    return b


@dataclass(frozen=True)
class Aligned:
    d:int
    N:int
    targets:tuple[int,...]  # relative reveal clocks
    labels:tuple[tuple[int,...],...]
    ys:tuple[int,...]
    original:tuple[tuple[F,...],...]
    aligned:tuple[tuple[F,...],...]
    boundary:int


def align(words,d):
    """All original start rows plus exact common-target interior chart.

    Intersection is [d-1,N-1] in relative target clocks. No original
    objective is replaced by the intersection without its boundary bound.
    """
    N=len(words)
    if not 1<=d<=N or not check_chronological_words(words,d):
        raise ValueError("invalid completed chronology or empty intersection")
    rows=tuple(ladder(words,d));targets=tuple(range(d-1,N))
    ys=tuple(words[t-d+1]%K for t in targets)
    past=tuple(words[t-d+1]//K for t in targets)
    labels=tuple(tuple(w%K**j for w in past) for j in range(d))
    ori=[];ali=[]
    for j,(w,e) in enumerate(rows):
        assert labels[j]==tuple(w[t-j] for t in targets)
        assert ys==tuple(e[t-j] for t in targets)
        a=band_bias(w,e);b=band_bias(labels[j],ys)
        assert abs(sum(a)-sum(b))<=F(2*(d-1),N)
        # Loss on a band of norm sqrt(cap) has maximum 4*cap.
        assert all(abs(x-y)<=4*c*F(d-1,N) for x,y,c in zip(a,b,CAP))
        ori.append(a);ali.append(b)
    return Aligned(d,N,targets,labels,ys,tuple(ori),tuple(ali),d-1)


@dataclass(frozen=True)
class Lifetime:
    # rows at j/d (j=0,...,d): initial discovery, new innovations,
    # final unrevealed residual. Each column has its prescribed capacity.
    atoms:tuple[tuple[F,...],...]
    cumulative:tuple[tuple[F,...],...]
    moment:tuple[F,...]
    geodesic_energy:F


def lifetime(A:Aligned,*,check_vectors=False):
    d=A.d;b=A.aligned
    atoms=[b[0]]+[sub(b[j],b[j-1]) for j in range(1,d)]+[sub(CAP,b[-1])]
    assert all(x>=0 for a in atoms for x in a)
    assert tuple(sum(row[k] for row in atoms) for k in range(4))==CAP
    moment=tuple(sum(F(d-j,d)*atoms[j][k] for j in range(d+1)) for k in range(4))
    assert moment==tuple(sum(row[k] for row in b)/d for k in range(4))
    if check_vectors:
        # Independent vector calculation, including all cross-band and
        # cross-depth dot products. Small probes only.
        P=tuple(conditional(w,A.ys) for w in A.labels)
        Y=tuple(tuple(F(int(e==x)) for x in range(K)) for e in A.ys)
        fields=[tuple(U for _ in A.ys),*P,Y]
        vectors=[]
        for j in range(d+1):
            for k,m in enumerate(BANDS):
                v=tuple(band(sub(z,y),m) for y,z in zip(fields[j],fields[j+1]))
                energy=sum(norm2(x) for x in v)/len(A.ys)
                assert energy==atoms[j][k]
                for prev in vectors:
                    assert sum(dot(x,y) for x,y in zip(prev,v))==0
                vectors.append(v)
        # All retained atoms sum to the original one-hot residual.
        for i,y in enumerate(Y):
            assert tuple(sum(v[i][k] for v in vectors) for k in range(K))==sub(y,U)
    return Lifetime(tuple(atoms),b,moment,sum(sum(x) for x in atoms))


def signed_lifetime(rows):
    """Same atom ledger in an unaligned or raw chart; may be signed."""
    if not rows or any(len(r)!=4 for r in rows):raise ValueError("invalid rows")
    return (rows[0],*(sub(rows[j],rows[j-1]) for j in range(1,len(rows))),sub(CAP,rows[-1]))


def lifetime_discrepancy(a,b):
    """Integrated absolute differences of cumulative band energies.

    Controls every unit-Lipschitz lifetime test via summation by parts.
    Both atom ledgers include the terminal mass; no endpoint dropped.
    """
    if not len(a)==len(b) or not a:raise ValueError("unequal scales")
    return sum(abs(x-y) for r,s in zip(a,b) for x,y in zip(r,s))/len(a)


@dataclass(frozen=True)
class Frame:
    before:tuple[tuple[F,...],...]
    after:tuple[tuple[F,...],...]
    marked:tuple[tuple[F,...],...]
    before_gain:F
    after_gain:F
    discrepancy:F


def frame(before,after,transcript,d):
    """Band-wise seam compatibility; transcript pays the exact translations."""
    if not len(before)==len(after)==len(transcript) or not before:
        raise ValueError("changed chronology")
    shifts={}
    for a,b,t in zip(before,after,transcript):
        s=tuple((y-x)%16 for x,y in zip(digits(a,d),digits(b,d)))
        if t in shifts and shifts[t]!=s:raise ValueError("unpaid frame")
        shifts[t]=s
    A=[];B=[];M=[];ga=F(0);gb=F(0)
    for (wa,ea),(wb,eb) in zip(ladder(before,d),ladder(after,d)):
        x=band_bias(wa,ea);y=band_bias(wb,eb)
        p=band_bias(tuple(zip(wa,transcript)),ea);q=band_bias(tuple(zip(wb,transcript)),eb)
        assert p==q and all(a<=c and b<=c for a,b,c in zip(x,y,p))
        A.append(x);B.append(y);M.append(p)
        ga+=sum(sub(p,x));gb+=sum(sub(p,y))
    delta=lifetime_discrepancy(A,B)
    assert d*delta<=ga+gb
    return Frame(tuple(A),tuple(B),tuple(M),ga,gb,delta)


@dataclass(frozen=True)
class BankBands:
    positive:tuple[F,...]
    signed:tuple[F,...]
    subtracted:tuple[F,...]
    self_restored:tuple[F,...]
    epsilon:F


def bank_bands(o,labels,ys,weights,*,direct=False):
    """Per-band IO-03 signed prime Ward form, self restoration preserved."""
    if len(labels)!=o.N:raise ValueError("wrong chronology")
    C=counts(labels,ys);N=o.N;W=sum(weights);missing=lag_deletion(o,weights)
    sizes={p:sum(c.values()) for p,c in C.items()}
    q=band_bias(labels,ys);diag=tuple(c*len(C)/N for c in CAP)
    primary=[F(0)]*4
    for port,w in zip(o.ports,weights):
        D=counts(tuple((p,n%port.order) for p,n in zip(labels,range(o.start,o.end+1))),ys)
        for k,m in enumerate(BANDS):
            primary[k]+=F(w,W*N)*sum((_band_gram(c,m)/sizes[p] for (p,_),c in D.items()),F(0))
    eps=F(max(missing[1:],default=0),W)
    signed=tuple(x-y+z for x,y,z in zip(q,primary,diag))
    assert all(0<=x<=z+c*eps for x,z,c in zip(primary,diag,CAP))
    assert all(-c*eps<=x-y<=z for x,y,z,c in zip(signed,q,diag,CAP))
    if direct:
        groups=defaultdict(list)
        for i,(p,e) in enumerate(zip(labels,ys)):groups[p].append((i,e))
        brute=[F(0)]*4
        for p,visits in groups.items():
            numer=[len(visits)*W*(m//2) for m in BANDS]
            for j,(a,e) in enumerate(visits):
                for b,f in visits[j+1:]:
                    w=2*(W-missing[b-a])
                    for k,m in enumerate(BANDS):
                        numer[k]+=w*(m*int(e%m==f%m)-(m//2)*int(e%(m//2)==f%(m//2)))
            for k,v in enumerate(numer):brute[k]+=F(v,K*N*W*len(visits))
        assert tuple(brute)==signed
    return BankBands(q,signed,tuple(primary),diag,eps)


@dataclass(frozen=True)
class OverlapWard:
    left:tuple[F,...]
    right:tuple[F,...]
    intersection:tuple[F,...]
    union:tuple[F,...]
    merge_left:tuple[F,...]   # unnormalized energy
    merge_right:tuple[F,...]
    merge_union:tuple[F,...]
    inclusion_exclusion:tuple[F,...]
    shared_drift:tuple[F,...]
    drift_bound:tuple[F,...]


def overlap_ward(labels,ys,A,B):
    """Two windows of the same marked target field; retain intersection once.

    A and B are sets of indices into the same exact context/outcome tape.
    The three disjoint regions are the actual provenance for the Ward law.
    """
    counts(labels,ys)
    A=set(A);B=set(B);S=A&B;V=A|B
    if not S or not V<=set(range(len(ys))):raise ValueError("no paid common marks")
    regions=(A-B,S,B-A)
    def subcounts(I):
        C=defaultdict(Counter)
        for i in sorted(I):C[labels[i]][ys[i]]+=1
        return C
    D=tuple(subcounts(I) for I in regions)
    def total(I):
        return band_bias(tuple(labels[i] for i in sorted(I)),tuple(ys[i] for i in sorted(I)))
    qa,qb,qs,qv=map(total,(A,B,S,V))
    # Exact between-region pair variance, not a fitted residual difference.
    def merge(which):
        result=[F(0)]*4
        for w in set().union(*(D[r].keys() for r in which)):
            cs=[D[r][w] for r in which if w in D[r]]
            ns=[sum(c.values()) for c in cs];n=sum(ns)
            ps=[tuple(F(c[e],m) for e in range(K)) for c,m in zip(cs,ns)]
            for i,p in enumerate(ps):
                for j in range(i+1,len(ps)):
                    for k,m in enumerate(BANDS):
                        result[k]+=F(ns[i]*ns[j],n)*norm2(band(sub(p,ps[j]),m))
        return tuple(result)
    ma,mb,mv=merge((0,1)),merge((1,2)),merge((0,1,2))
    ie=tuple(len(A)*a+len(B)*b-len(S)*s-len(V)*v for a,b,s,v in zip(qa,qb,qs,qv))
    assert ie==tuple(v-a-b for v,a,b in zip(mv,ma,mb))
    pa=subcounts(A);pb=subcounts(B)
    drift=[]
    for m in BANDS:
        value=F(0)
        for w,c in D[1].items():
            a,b=pa[w],pb[w]
            p,q=tuple(F(a[e],sum(a.values())) for e in range(K)),tuple(F(b[e],sum(b.values())) for e in range(K))
            value+=sum(c.values())*norm2(band(sub(p,q),m))
        drift.append(value/len(S))
    bound=tuple(8*c*F(len(A^B),len(S)) for c in CAP)
    assert all(x<=y for x,y in zip(drift,bound))
    return OverlapWard(qa,qb,qs,qv,ma,mb,mv,ie,tuple(drift),bound)

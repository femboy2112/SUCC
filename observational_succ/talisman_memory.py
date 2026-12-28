"""Exact prime-fiber accounting and completed-word controls for TALISMAN.

The entropy outputs are descriptive; all counted fibers, rational charges,
completion enclosures and counterfeit entries use exact integer arithmetic.
"""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from math import lcm, log, prod

from observational_succ.duck_bbp import forcing, tail_interval
from observational_succ.talisman_extension import floor, historical_conductor
from observational_succ.talisman_overlap import Overlap, Port


def lag_deletion(o: Overlap, weights: tuple[int, ...]) -> tuple[int, ...]:
    """Exact total *omitted* bank weight by lag 0,...,N-1."""
    if len(weights) != len(o.ports) or any(type(w) is not int or w <= 0 for w in weights):
        raise ValueError("positive integer test weights per port")
    missing = [0]*o.N
    for p,w in zip(o.ports,weights):
        for h in range(0,o.N,p.order):
            missing[h] += w
    return tuple(missing)


def chronology_key(o: Overlap) -> tuple[Port, ...]:
    """Greedy exact order-lcm locator on this common overlap."""
    period=1
    out=[]
    while period < o.N:
        p=max(o.ports,key=lambda p:(lcm(period,p.order),-p.p))
        new=lcm(period,p.order)
        if new==period:
            raise ValueError("bank does not separate all starts")
        out.append(p)
        period=new
    return tuple(out)


def chronology_labels(ports: tuple[Port, ...], n: int) -> tuple[int, ...]:
    return tuple(p.label(n) for p in ports)


def mixed_difference(o: Overlap,n: int,lags: tuple[int,...]) -> tuple[int,int]:
    """Exact full scaled alternating sum and primary residue prediction.

    Exponential in number of lags: intended as a small calibrated witness.
    """
    if not lags or any(h<1 for h in lags) or not o.start<=n<=o.end-sum(lags):
        raise ValueError("difference cube outside paid overlap")
    states=[(n,1)]
    for h in lags:
        states=[(t+h,s) for t,s in states]+[(t,-s) for t,s in states]
    direct=sum(s*o.scaled[t] for t,s in states)
    predicted=(o.scaled[n]*prod(pow(16,h,o.Q)-1 for h in lags))%o.Q
    return direct,predicted


def digits(value:int,d:int) -> tuple[int,...]:
    if d<0 or not 0<=value<16**d:
        raise ValueError("invalid word")
    return tuple((value >> (4*(d-1-i)))&15 for i in range(d))


@dataclass(frozen=True)
class Completed:
    d:int
    end:int
    integer:int                   # full floor of completed endpoint
    tail_depth:int
    completed:tuple[int,...]      # projected d-digit words, all original starts
    raw:tuple[int,...]
    carry:tuple[int,...]          # UNWRAPPED completion correction at resolution d


def completed_words(o:Overlap,d:int,*,scaled:tuple[int,...]|None=None,
                    max_depth:int=64) -> Completed:
    """Certify all words via ONE completed integer endpoint.

    All digits transported by the exact completed radix recurrence. No float
    digit selection. Comparison scaled tape must preserve full bank and
    the literal future recurrence on the overlap.
    """
    if d<1 or max_depth<0:
        raise ValueError("invalid depth")
    states=tuple(o.scaled[n] for n in range(o.start,o.end+1)) if scaled is None else scaled
    if len(states)!=o.N or any((v-o.scaled[n])%o.Q for n,v in zip(range(o.start,o.end+1),states)):
        raise ValueError("changed bank or chronology")
    for i in range(1,len(states)):
        f=o.D*o.force(o.start+i)
        if f.denominator!=1 or states[i]!=16*states[i-1]+int(f):
            raise ValueError("changed literal tape")
    end=o.end+d
    U=F(states[-1],o.D)
    for n in range(o.end+1,end+1):
        U=16*U+forcing(n)
    depth=0
    while True:
        lo,hi=tail_interval(end,depth)
        J=floor(U+lo)
        if U+hi<=J+1:
            break
        if depth==max_depth:
            raise ArithmeticError("completion interval still ambiguous")
        depth=min(max_depth,max(1,2*depth))
    M=16**d
    true=[];raw=[];carry=[]
    for i,v in enumerate(states):
        n=o.start+i
        full=J >> (4*(end-n-d))
        raw_full=M*v//o.D
        true.append(full%M);raw.append(raw_full%M);carry.append(full-raw_full)
        assert carry[-1]>=0
    return Completed(d,end,J,depth,tuple(true),tuple(raw),tuple(carry))


def seam_threshold(raw:int,completed:int,d:int,carry:int) -> int:
    """First changed digit, zero if none; only for whole-word carry 0/1."""
    if d<1 or not 0<=raw<16**d or not 0<=completed<16**d or carry not in (0,1):
        raise ValueError("not a one-bit completion seam")
    if completed!=(raw+carry)%16**d:
        raise ValueError("corrupted completion")
    if not carry:
        return 0
    a,b=digits(raw,d),digits(completed,d)
    r=next(i+1 for i,(x,y) in enumerate(zip(a,b)) if x!=y)
    if any(y!=(x+int(i>=r))%16 for i,(x,y) in enumerate(zip(a,b),1)):
        raise AssertionError("unpaid suffix carry")
    return r


@dataclass(frozen=True)
class Fiber:
    """Exact cardinality and self-restored prime charge per marked start."""
    count:tuple[int,...]
    charge:tuple[F,...]


def fiber(o:Overlap,labels:tuple[object,...],weights:tuple[int,...]) -> Fiber:
    if len(labels)!=o.N or len(weights)!=len(o.ports) or any(type(w) is not int or w<=0 for w in weights):
        raise ValueError("invalid same-start partition or weights")
    totals=Counter(labels)
    W=sum(weights); omitted=[0]*o.N
    for p,w in zip(o.ports,weights):
        sub=Counter((lab,n%p.order) for n,lab in zip(range(o.start,o.end+1),labels))
        for i,(n,lab) in enumerate(zip(range(o.start,o.end+1),labels)):
            omitted[i]+=w*(sub[lab,n%p.order]-1) # exclude known self
    counts=tuple(totals[lab] for lab in labels)
    q=tuple(F(W*c-m,W) for c,m in zip(counts,omitted))
    return Fiber(counts,q)


def entropy(labels:tuple[object,...]) -> float:
    N=len(labels)
    if not N: raise ValueError("empty sample")
    return log(N)-sum(c*log(c) for c in Counter(labels).values())/N


def memory_profile(o:Overlap,words:tuple[int,...],d:int,k:int,weights:tuple[int,...],
                   *,charged:bool=True) -> dict:
    """Conditional innovation + remote memory with exact counted partitions.

    All terms use the same original start set, not independent samples.
    Floating logarithms only summarize exact multiplicities.
    """
    if len(words)!=o.N or not 0<=k<d:
        raise ValueError("invalid word sample or lookback")
    ds=tuple(digits(w,d) for w in words)
    prev=tuple(row[:k] for row in ds)
    Hk=entropy(prev)
    h=[];local=[];memory=[];charged_memory=[]
    for j in range(k,d):
        P=tuple(row[:j] for row in ds)
        PE=tuple(row[:j+1] for row in ds)
        R=tuple(row[j-k:j] for row in ds)
        RE=tuple(row[j-k:j+1] for row in ds)
        h.append(entropy(PE)-entropy(P))
        local.append(entropy(RE)-entropy(R))
        memory.append(local[-1]-h[-1])
        if charged:
            fp,fpe,fr,fre=(fiber(o,z,weights) for z in (P,PE,R,RE))
            # log cross ratio; arithmetic quotient exact before descriptive log
            rat=tuple(a*b/(c*e) for a,b,c,e in zip(fpe.charge,fr.charge,fp.charge,fre.charge))
            charged_memory.append(sum(log(float(v)) for v in rat)/o.N)
    return {"Hk":Hk,"Hd":entropy(words),"innovation":h,"local":local,
            "memory":memory,"charged_memory":charged_memory}


def debruijn16(order:int) -> tuple[int,...]:
    """Deterministic cyclic de Bruijn word, alphabet 0,...,15."""
    if not 1<=order<=5:
        raise ValueError("finite probe order is capped")
    a=[0]*(16*order+1);seq=[]
    def db(t,p):
        if t>order:
            if order%p==0: seq.extend(a[1:p+1])
        else:
            a[t]=a[t-p];db(t+1,p)
            for j in range(a[t-p]+1,16):
                a[t]=j;db(t+1,t)
    db(1,1)
    # rotate to interior starting digit (avoid entry winding seam)
    i=seq.index(5)
    return tuple(seq[i:]+seq[:i])


@dataclass(frozen=True)
class PeriodicEntry:
    D_entry:int
    L_entry:int
    delta:F
    starts:int
    order:int
    period:tuple[int,...]
    scaled:tuple[int,...]


def periodic_entry(o:Overlap,starts:int,d:int,order:int) -> PeriodicEntry:
    """Embed a periodic completed word in the admitted entry grid.

    No edited forcing or invented denominator. Different entry at each
    scale: a hostile comparison, NOT the fixed zero-seeded source.
    """
    if not 1<=starts<=o.N or d<1:
        raise ValueError("invalid comparison span")
    a=o.start
    Da=historical_conductor(o,a); assert Da%o.Q==0 and o.D%Da==0
    La=Da//o.Q
    seq=debruijn16(order); length=starts+d-1
    code=0
    for j in range(length): code=16*code+seq[j%len(seq)]
    M=16**length
    U=F(o.scaled[a],o.D)
    lo,hi=tail_interval(a,length)
    mid=F(floor(U))+F(2*code+1,2*M)-(lo+hi)/2
    shift=F(floor(La*(mid-U)),La)
    if not shift: shift-=F(1,La)
    v=U+shift
    target=F(floor(U))+F(code,M)
    if not (floor(v)==floor(U) and target<=v+lo and v+hi<=target+F(1,M)):
        raise ValueError("entry grid cannot certify requested word")
    z=o.D*v
    assert z.denominator==1
    out=[int(z)]
    for n in range(a+1,o.end+1):
        f=o.D*o.force(n);assert f.denominator==1
        out.append(16*out[-1]+int(f))
    return PeriodicEntry(Da,La,shift,starts,order,seq,tuple(out))

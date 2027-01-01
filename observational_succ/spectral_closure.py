"""CL: source-marked BBP clock separation, not an equidistribution theorem.

One source, original absolute force clocks. Clock insertion and coefficient
superposition are different operations. No artificial term is native.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from math import prod, gcd
from collections import Counter

from observational_succ.duck_bbp import forcing, tail_interval
from observational_succ.talisman_overlap import signed_taps
from observational_succ.talisman_tensor import gamma_one, gamma_inverse
from observational_succ.talisman_existential import fold, convolution
from observational_succ.talisman_transcendence import conductor_tower
from observational_succ.talisman_chronological import verify_tower, completed_intervals
from observational_succ.talisman_origin_rigidity import raw_word, quotient_step, floor_bracket
from observational_succ.talisman_riemann_zappa import horizon_atlas

R=(-7,-4,-3,-2)
C=(4,-2,-1,-1)


def natural(x, minimum=0):
    if type(x) is not int or x<minimum: raise ValueError("integer clock domain")
    return x


@lru_cache(maxsize=200000)
def factors(n):
    natural(n,1);original=n;out=[];p=2
    while p*p<=n:
        e=0
        while n%p==0:n//=p;e+=1
        if e:out.append((p,e))
        p=3 if p==2 else p+2
    if n>1:out.append((n,1))
    assert prod(p**e for p,e in out)==original
    return tuple(out)


@dataclass(frozen=True)
class Pole:
    clock:int
    lane:int
    numerator:int
    denominator:int
    tap:F
    factors:tuple
    witness:tuple|None  # p, exponent of p, residues 16^1,..,16^H mod p


@dataclass(frozen=True)
class Window:
    start:int
    length:int
    cap:int
    threshold:int
    poles:tuple
    forces:tuple
    gamma:tuple

    @property
    def complete(self):return all(z.witness is not None for z in self.poles)

    @property
    def missing(self):return tuple((z.clock,z.lane) for z in self.poles if z.witness is None)


@lru_cache(maxsize=4096)
def window(start,length,cap,threshold=0):
    """H=cap bounds exponents and the entire original source span."""
    natural(start,1);natural(length,1);natural(cap,length-1);natural(threshold)
    threshold=max(threshold,8*cap+5)
    poles=[];forces=[]
    for n in range(start,start+length):
        taps=signed_taps(n);r=forcing(n)
        assert sum(taps,F(0))==r
        forces.append(r)
        for lane,(j,c,tap) in enumerate(zip(R,C,taps)):
            d=8*n+j;fac=factors(d);w=None
            for p,e in reversed(fac):
                if p<=threshold:continue
                rr=tuple(pow(16,k,p) for k in range(1,cap+1))
                if 1 not in rr:
                    w=(p,e,rr);break
            assert tap==F(c,d)
            poles.append(Pole(n,lane,c,d,tap,fac,w))
    for z in poles:
        if z.witness is not None:
            p,e,_=z.witness
            assert gcd(z.numerator,p)==1
            assert all(y.denominator%p!=0 for y in poles if y!=z)
    G=gamma_one(forces);assert gamma_inverse(G)==tuple(forces)
    return Window(start,length,cap,threshold,tuple(poles),tuple(forces),G)


def _valid(W):
    if not isinstance(W,Window) or W!=window(W.start,W.length,W.cap,W.threshold):
        raise ValueError("altered original pole or witness")


def native_exponents(W):
    _valid(W)
    return tuple(W.start+W.length-1-z.clock for z in W.poles)


def evaluated_rail(W, exponents):
    """Marked J*0 rail, with complete convolution journal; None means deletion."""
    _valid(W);exponents=tuple(exponents)
    if len(exponents)!=len(W.poles):raise ValueError("all original marks required")
    terms=[];journal=[];total=F(0)
    for mark,a in zip(W.poles,exponents):
        if a is None:
            journal.append((mark.clock,mark.lane,None,(),()))
            continue
        natural(a)
        if a>W.cap:raise ValueError("exponent outside certified aperture")
        rail,raw=convolution(((a,1),),((0,mark.tap),))
        terms.extend(rail);journal.append((mark.clock,mark.lane,a,rail,raw))
        total+=16**a*mark.tap
    folded=fold(terms)
    assert total==sum((16**int(a)*v for a,v in folded),F(0))
    return dict(exponents=exponents,folded=folded,journal=tuple(journal),value=total)


def compare_rails(W,a,b):
    """Distinct clock weights => unique prime-power in the rational defect.

    No implication about real separation except the trivial rational spacing.
    Partial witnesses are retained and never upgraded to complete.
    """
    A=evaluated_rail(W,a);B=evaluated_rail(W,b);delta=B["value"]-A["value"]
    moved=[];unwitnessed=[];P=1
    for z,l,r in zip(W.poles,A["exponents"],B["exponents"]):
        if l==r:continue
        d=(0 if r is None else 16**r)-(0 if l is None else 16**l)
        assert d!=0
        if z.witness is None:
            unwitnessed.append((z.clock,z.lane,l,r));continue
        p,e,res=z.witness;power=p**e
        assert d%p!=0
        assert delta.denominator%power==0 and delta.denominator%(power*p)!=0
        P*=power
        moved.append(dict(clock=z.clock,lane=z.lane,left=l,right=r,prime=p,
                          power=power,weight_difference=d,residue=d%p))
    assert delta.denominator%P==0
    assert P>= (W.threshold+1)**len(moved)
    if moved:assert delta%1!=0
    return dict(left=A,right=B,delta=delta,winding=delta//1,phase=delta%1,
                moved=tuple(moved),unwitnessed=tuple(unwitnessed),
                required_conductor=P,complete=not unwitnessed)


def repair(W,a,b,payment,*,mode=1):
    """A compensator is externally specified, NEVER generated as native input."""
    natural(mode,1)
    Q=compare_rails(W,a,b);payment=F(payment);residual=Q["delta"]+payment
    mode_required=prod(z["power"] for z in Q["moved"] if mode%z["power"]!=0)
    if (mode*residual)%1==0:assert payment.denominator%mode_required==0
    if residual%1==0:assert payment.denominator%Q["required_conductor"]==0
    return dict(comparison=Q,payment=payment,remaining=residual,
                remaining_winding=residual//1,remaining_phase=residual%1,
                closes_phase=residual%1==0,mode=mode,
                mode_required=mode_required,mode_phase=(mode*residual)%1,
                closes_mode=(mode*residual)%1==0)


def insert(W,events):
    """events=(gap,payload), gap 0 before, L after; sorted insertion order.

    Each inserted event is an extra full radix tick. Original labels and
    rational taps are frozen. Integer payloads differ from arbitrary
    spectrally coupled rationals. Keep the added Gamma word and inverse.
    """
    _valid(W);events=tuple((natural(g),F(v)) for g,v in events)
    if any(g>W.length for g,v in events) or tuple(sorted(g for g,v in events))!=tuple(g for g,v in events):
        raise ValueError("ordered before/inside/after positions")
    q=len(events)
    if W.length+q-1>W.cap:raise ValueError("unpaid extended clock aperture")
    word=[];marks=[];payments=[];nex=[]
    for gap in range(W.length+1):
        for i,(g,v) in enumerate(events):
            if g==gap:
                payments.append((i,len(word),v));word.append(v)
        if gap<W.length:
            marks.append((gap,len(word)));word.append(W.forces[gap])
    exps={i:len(word)-1-j for i,j in marks}
    nex=tuple(exps[z.clock-W.start] for z in W.poles)
    old=native_exponents(W)
    external=sum((16**(len(word)-1-j)*v for i,j,v in payments),F(0))
    G=gamma_one(word);assert gamma_inverse(G)==tuple(word)
    assert G[-1]==evaluated_rail(W,nex)["value"]+external
    refs=[]
    for k in range(q+1):
        a=tuple(x+k for x in old)
        Q=repair(W,a,nex,external)
        assert Q["remaining"]==G[-1]-16**k*W.gamma[-1]
        moved=sum(x!=y for x,y in zip(a,nex))
        if not Q["comparison"]["unwitnessed"]:assert len(Q["comparison"]["moved"])==moved
        refs.append(dict(shift=k,moved_poles=moved,result=Q))
    interior=any(0<g<W.length for g,v in events)
    constant=len({b-a for a,b in zip(old,nex)})==1
    assert constant==(not interior)
    if W.complete and all(v.denominator==1 for g,v in events):
        assert any(x["result"]["closes_phase"] for x in refs)==constant
    return dict(events=events,word=tuple(word),marks=tuple(marks),payments=tuple(payments),
                exponents=nex,external=external,gamma=G,references=tuple(refs),
                positions=tuple("before" if g==0 else "after" if g==W.length else "inside" for g,v in events),
                interior=interior,uniform_retime=constant)


def weighted_hist(labels):
    """Exact probability ledger representing sum n delta_n in a finite chart."""
    labels=tuple(labels);N=len(labels)
    if N<1:raise ValueError("nonempty carrier")
    W=N*(N+1)//2;out=Counter()
    for i,x in enumerate(labels,1):out[x]+=i
    return dict(mass=F(W),counts=tuple(sorted(out.items())),measure={x:F(v,W) for x,v in out.items()})


def insertion_mass(labels,extra):
    """Reindex fixed observed labels ONLY, not a changed origin orbit."""
    labels=tuple(labels);extra=tuple(extra)
    if any(type(g) is not int or not 0<=g<=len(labels) for g,v in extra):raise ValueError("gap")
    if tuple(sorted(g for g,v in extra))!=tuple(g for g,v in extra):raise ValueError("order")
    new=[]
    for i in range(len(labels)+1):
        new.extend(v for g,v in extra if g==i)
        if i<len(labels):new.append(labels[i])
    a=weighted_hist(labels);b=weighted_hist(new)
    av,bv=a["measure"],b["measure"]
    l1=sum((abs(av.get(k,F(0))-bv.get(k,F(0))) for k in av.keys()|bv.keys()),F(0))
    bound=2*(1-a["mass"]/b["mass"])
    assert l1<=bound
    return dict(original=a,edited=b,extra=extra,l1=l1,upper=bound)


def force_identity(n):
    """First force exceptional integer part preserved; all force phases distinct."""
    natural(n,1)
    r=forcing(n)
    assert r>forcing(n+1)>0
    assert r//1==(3 if n==1 else 0)
    if n>1:assert r<F(2,15)
    return dict(clock=n,force=r,winding=r//1,phase=r%1)


def native_slice(start,length,M=16):
    """Original-zero Talisman tower, not a reset experimental source.

    Local force clocks start+1,...,start+length. Completed phase is separate
    and carries its certified interval; RZ uses only valid finite words.
    """
    natural(start,0);natural(length,1);natural(M,16)
    T=conductor_tower(start+length);verify_tower(T)
    W=tuple(raw_word(t.n,t.D,t.scaled,M) for t in T[start:])
    carries=tuple(quotient_step(a,b,t.force) for a,b,t in zip(W,W[1:],T[start+1:]))
    P=window(start+1,length,length-1)
    assert F(T[-1].scaled,T[-1].D)-16**length*F(T[start].scaled,T[start].D)==P.gamma[-1]
    iv,tail=completed_intervals(T,start,length+1)
    cert=tuple(floor_bracket(x,M) for x in iv)
    raw=horizon_atlas(tuple(w.residue for w in W),length+1,M,0,start=start)
    real=None
    if all(x is not None for x in cert):
        real=horizon_atlas(tuple(x%M for x in cert),length+1,M,0,start=start)
    return dict(tower=T,words=W,carries=carries,window=P,completed_intervals=iv,
                completed=cert,tail=tail,raw_zappa=raw,completed_zappa=real)

def tail_compensation(W,depth):
    """Authentic real completion cancels the raw force, not a paid rational edit."""
    _valid(W);natural(depth)
    lo,hi=tail_interval(W.start-1,W.length+depth)
    a,b=tail_interval(W.start+W.length-1,depth)
    scale=16**W.length;G=W.gamma[-1]
    assert (scale*lo-G,scale*hi-G)==(a,b)
    return dict(left=(lo,hi),right=(a,b),scale=scale,gamma=G,
                scaled_minus_gamma=(scale*lo-G,scale*hi-G))


def gap_shell(B,count,cap,threshold=0):
    """Finite actual-source census. The universal density statement is analytic."""
    natural(B,1);natural(count,1);natural(cap,2)
    rows=[]
    for n in range(B,B+count):
        W=window(n,2,cap,threshold)
        rows.append((n,W.complete,W.missing,
                     tuple((p.clock,p.lane,p.denominator,p.factors,p.witness) for p in W.poles)))
    return dict(start=B,count=count,cap=cap,threshold=max(threshold,8*cap+5),rows=tuple(rows),
                complete=sum(row[1] for row in rows),
                exceptional=sum(not row[1] for row in rows))

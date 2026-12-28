"""Fixed-source chronological ternary flux and paid shell decoding.

Arithmetic identities on literal marked paths. Injective-orbit tail theorems
are conditional on RC-07 equal-time separation, never inferred from a prefix.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import lcm
from .virtual_diagrams import Worldline, WordDiagram, Frame, frame_charges, valuation
from .ternary_charges import RailVertex, OMEGA, character7, initial_exponent, integer, odd
from .ascensio_observers import gamma
from .klein_collatz import gamma_port
from .quartic_coercivity import Bank, paid_read
from .cucc import Context


def scalar(x):
    if not isinstance(x,(int,Q)) or isinstance(x,bool):
        raise ValueError("exact rational required")
    return Q(x)


def fuel(x):
    odd(x)
    return valuation(x+1,2)-1


def sum_pair(xs):
    a=b=0
    for x,y in xs:
        a+=x
        b+=y
    return a,b


@dataclass(frozen=True)
class FluxRow:
    cut:int
    x:int
    y:int
    a:int
    phase:int
    odd_sector:int
    even_sector:int
    k:int
    q:int
    s:int
    reserve_delta:int
    reserve:int
    carry:int
    ticks:int
    height:Q
    receiver_height:Q
    ordinary:Q
    expansion:Q
    # Disjoint nonnegative components of cleared expansion forcing.
    parity_debt:int
    slot_debt:int
    shell_debt:int
    mixed_debt:int
    fuel_in:int
    fuel_out:int
    renewal:int
    common_weight:Q
    relative_seven_phase:int

    @property
    def arrival(self):
        return OMEGA[self.phase]

    @property
    def departure(self):
        return OMEGA[self.x%3]

    @property
    def weighted_odd(self):
        return self.ordinary*self.odd_sector

    @property
    def weighted_shell(self):
        return self.ordinary*self.shell_debt

    @property
    def weighted_renewal(self):
        return self.common_weight*self.renewal


def chronological_flux(world):
    """Literal receiver character projection and RC reserve on each native cut."""
    if not isinstance(world,Worldline):
        raise ValueError("validated marked worldline required")
    h=world.altitudes
    charges,ordinary,_=frame_charges(world,Frame.constant(len(world.diagram.word),-1))
    rows=[]
    reserve=0
    for i,(x,y,a) in enumerate(zip(world.states,world.states[1:],world.diagram.word)):
        phase=y%3
        e=int(phase==1)
        o=int(phase==2)
        k=(a-initial_exponent(y))//2
        rail=RailVertex(y,k)
        if rail.state!=x or e+o!=1 or a!=1+e+2*k:
            raise AssertionError("receiver chart does not bind native vertex")
        q,s=divmod(k,3)
        # 2*(2^e *4^s *64^q-1) retains all mixed products.
        P,S,D=2*e,2*(4**s-1),2*(64**q-1)
        mixed=2**a-2-P-S-D
        delta=o-2*s-6*q
        reserve+=delta
        B=world.diagram.prefixes[i+1][1]
        ticks=B.bit_length()-1
        fi,fo=fuel(x),fuel(y)
        renewal=0 if a==1 else fo-(a-2)
        w=1/max(h[i],h[i+1])
        if (mixed<0 or delta!=2-a or reserve!=2*(i+1)-ticks or
            delta+fo-fi!=renewal or
            abs(w*renewal)>Q(fo)/h[i+1]+Q(3,2)*charges[i] or
            charges[i]!=ordinary[i]*(P+S+D+mixed)):
            raise AssertionError("chronological reserve or expansion Ward mismatch")
        rows.append(FluxRow(i,x,y,a,phase,o,e,k,q,s,delta,reserve,
                            world.carries[i+1],ticks,h[i],h[i+1],ordinary[i],charges[i],
                            P,S,D,mixed,fi,fo,renewal,w,rail.relative_phase))
    return tuple(rows)


def summary(world):
    rows=chronological_flux(world)
    N=len(rows)
    V=sum(r.a for r in rows)
    E=sum(r.even_sector for r in rows)
    O=sum(r.odd_sector for r in rows)
    K=sum(r.k for r in rows)
    S=sum(r.s for r in rows)
    H=sum(r.q for r in rows)
    Z=sum_pair(r.arrival for r in rows)
    dep=sum_pair(r.departure for r in rows)
    # The CT current divided by its positive receiver amplitude is omega^x.
    if tuple(a-b for a,b in zip(Z,dep))!=tuple(a-b for a,b in
                  zip(OMEGA[world.states[-1]%3],OMEGA[world.source%3])):
        raise AssertionError("arrival/departure phase boundary")
    R=2*N-V
    renew=sum(r.renewal for r in rows)
    if (Z!=(-O,E-O) or R!=O-2*K or K!=S+3*H or
        renew!=R+fuel(world.states[-1])-fuel(world.source)):
        raise AssertionError("chronological phase reserve")
    # Lift both normalized seven phases and the signed difference, not only mod3.
    seven=tuple(character7(x) for x in world.states)
    seven_lift=tuple(2*r.a+seven[i+1]-seven[i] for i,r in enumerate(rows))
    for i,r in enumerate(rows):
        if (seven_lift[i]-(character7(3*r.x+1)-character7(r.x)))%3:
            raise AssertionError("seven phase path lift")
    if sum(seven_lift)!=2*V+seven[-1]-seven[0]:
        raise AssertionError("seven carry holonomy")
    return {"n":N,"ticks":V,"odd":O,"even":E,"k":K,"slots":S,"shells":H,
            "reserve":R,"arrival":Z,"departure":dep,"renewal":renew,
            "seven_lift":seven_lift,"seven_total":sum(seven_lift),
            "ordinary":sum((r.ordinary for r in rows),Q(0)),
            "expansion":sum((r.expansion for r in rows),Q(0)),
            "odd_weight":sum((r.weighted_odd for r in rows),Q(0)),
            "shell_weight":sum((r.weighted_shell for r in rows),Q(0)),
            "renewal_variation":sum((abs(r.weighted_renewal) for r in rows),Q(0))}


def no_descent_budget(world,R):
    """Finite source-relative coercivity under the explicitly checked ceiling."""
    R=scalar(R)
    x=world.source
    if x<3 or min(world.states)<x or R<=1:
        raise ValueError("requires original-source floor >=3")
    rows=chronological_flux(world)
    A=Q(world.states[-1],world.altitudes[-1])
    if A>=R:
        raise ValueError("unpaid tilt ceiling")
    D=sum((r.expansion for r in rows),Q(0))
    cap=(R-1)*(1+Q(1,x))
    if D!=A-1-Q(1,x)+1/world.altitudes[-1] or D>=cap:
        raise AssertionError("source-relative expansion budget")
    for r in rows:
        n=r.cut+1
        if Q(2)**r.reserve<Q(4*x,3*x+1)**n or 4*r.reserve<=n:
            raise AssertionError("RC-01 first-passage envelope")
    return {"tilt":A,"expansion":D,"strict_cap":cap,"reserve":2*len(rows)-sum(r.a for r in rows),
            "odd":sum(r.odd_sector for r in rows),"source":x}


def window_debt(world,H,Qmin=1):
    """Actual weighted shell expenditure at bounded incoming altitude."""
    H=scalar(H)
    integer(Qmin,1)
    if H<=0:
        raise ValueError("positive altitude required")
    rows=chronological_flux(world)
    D=sum((r.expansion for r in rows),Q(0))
    local=tuple(r for r in rows if r.height<=H)
    counts=sum(r.q>=Qmin for r in local)
    debt=sum(2*r.even_sector+6*r.s+126*r.q for r in local)
    threshold=2*(64**Qmin-1)
    if debt>3*H*D or counts*threshold>3*H*D:
        raise AssertionError("bounded altitude shell coercivity")
    return {"count":counts,"debt":debt,"charge_budget":3*H*D,
            "count_cap":int(3*H*D/threshold),"debt_cap":int(3*H*D)}


def tail_certificate(l,R):
    """Conditional bounds on injective paths with tilt <=R, high altitude 2^l.

    RC-07 occupancy for equal-time-separated sets is a theorem input,
    not inferred merely by calling this function. See manuscript.
    """
    integer(l)
    R=scalar(R)
    if R<1:
        raise ValueError("tilt >=1 required")
    assert Q(64,63)**40<2
    H=16384*Q(63,64)**l
    return {"ordinary":R*H/3,"expansion":R*H,
            "shell_weight":R*H,"renewal_variation":R*H*(l+64+Q(3,2)),
            "hypotheses":"injective full orbit, uniform tilt <= R; both endpoint heights >=2^l for renewal"}


def measured_tail(world,l):
    """Finite observed tail, no inference of injective-orbit hypotheses."""
    integer(l)
    rows=chronological_flux(world)
    H=2**l
    return {"ordinary":sum((r.ordinary for r in rows if r.height>=H),Q(0)),
            "expansion":sum((r.expansion for r in rows if r.receiver_height>=H),Q(0)),
            "shell_weight":sum((r.weighted_shell for r in rows if r.receiver_height>=H),Q(0)),
            "renewal_variation":sum((abs(r.weighted_renewal) for r in rows
                     if min(r.height,r.receiver_height)>=H),Q(0))}


def decode_shell_tape(source,N,V,modulus,phase,slot,quotient,*,first_reserve=None):
    """Recover the literal word and all carry from three paid residue lanes.

    Public original source, N and total V only; no supplied word, endpoint,
    prefix clock or carry. Phase is the receiver character exponent.
    """
    odd(source)
    integer(N)
    integer(V)
    integer(modulus,3)
    if V<N or (N==0 and V!=0):
        raise ValueError("impossible chronological ranks")
    bound=(V-N)//6
    if first_reserve is not None:
        integer(first_reserve,1)
        if source<3 or 2*N-V!=first_reserve or N==0:
            raise ValueError("invalid public first-passage rank")
        bound=min(bound,(first_reserve-1)//6)
    if modulus<=bound:
        raise ValueError("unpaid whole-shell range")
    if any(type(t) is not tuple or len(t)!=N for t in (phase,slot,quotient)):
        raise ValueError("missing or misaligned chronological phase lanes")
    word=[]
    for p,s,q in zip(phase,slot,quotient):
        if (type(p) is not int or p not in (1,2) or type(s) is not int or not 0<=s<3 or
            type(q) is not int or not 0<=q<modulus or q>bound):
            raise ValueError("noncanonical phase or shell report")
        word.append(1+int(p==1)+2*s+6*q)
    if sum(word)!=V:
        raise ValueError("rank mismatch")
    w=WordDiagram(tuple(word)).bind(source)
    if tuple(y%3 for y in w.states[1:])!=phase:
        raise ValueError("wrong arrival phase")
    if first_reserve is not None:
        if (min(w.states)<source or any(2*i-(B.bit_length()-1)>=first_reserve
              for i,(A,B,C) in enumerate(w.diagram.prefixes[:-1]))):
            raise ValueError("not a first passage before descent")
    return w


def paid_flux(world,context,bank,epoch,order,*,first_reserve=None):
    """Native Gamma/Talisman ports on the supplied chronological flux."""
    if not isinstance(context,Context) or not isinstance(bank,Bank) or type(order) is not int:
        raise ValueError("native context, bank and integral Gamma order required")
    if epoch<bank.epoch:
        raise ValueError("unpaid epoch")
    rows=chronological_flux(world)
    N=len(rows)
    V=sum(r.a for r in rows)
    raw={"states":world.states,"carries":world.carries,
         "ticks":tuple(B.bit_length()-1 for A,B,C in world.diagram.prefixes)}
    if rows:
        for name in ("phase","s","q","odd_sector","even_sector","k","reserve_delta","reserve",
                     "parity_debt","slot_debt","shell_debt","mixed_debt","fuel_in","fuel_out","renewal",
                     "relative_seven_phase"):
            raw[name]=tuple(getattr(r,name) for r in rows)
        # Exact rational weights serialized without discarding numerator/denominator.
        for name in ("height","receiver_height","ordinary","expansion","common_weight","weighted_renewal"):
            raw[name+"_num"]=tuple(getattr(r,name).numerator for r in rows)
            raw[name+"_den"]=tuple(getattr(r,name).denominator for r in rows)
    M=bank.modulus
    dressed={key:tuple(map(int,gamma(t,order,16))) for key,t in raw.items()}
    reports={key:paid_read(bank,epoch,t) for key,t in dressed.items()}
    readback={key:gamma_port(tuple(bank.sew(r) for r in data),-order,M)
              for key,data in reports.items()}
    if readback!={key:tuple(x%M for x in t) for key,t in raw.items()}:
        raise AssertionError("native flux replay")
    for i,r in enumerate(rows):
        if ((readback["reserve_delta"][i]-readback["odd_sector"][i]+2*readback["s"][i]+6*readback["q"][i])%M or
            (readback["renewal"][i]-readback["reserve_delta"][i]-readback["fuel_out"][i]+readback["fuel_in"][i])%M or
            (2**r.a-2-sum(readback[key][i] for key in ("parity_debt","slot_debt","shell_debt","mixed_debt")))%M):
            raise AssertionError("paid chronological residue law")
    decoded=None
    bound=(V-N)//6
    if first_reserve is not None:
        integer(first_reserve,1)
        if (world.source<3 or not rows or min(world.states)<world.source or
            rows[-1].reserve!=first_reserve or any(r.reserve>=first_reserve for r in rows[:-1])):
            raise ValueError("not an actual first reserve passage")
        bound=min(bound,(first_reserve-1)//6)
    if M>bound:
        decoded=decode_shell_tape(world.source,N,V,M,readback.get("phase",()),
                                 readback.get("s",()),readback.get("q",()),first_reserve=first_reserve)
        if decoded!=world:
            raise AssertionError("three-lane readback")
    return {"context":context,"source":world.source,"n":N,"ticks":V,
            "epoch":epoch,"order":order,"modulus":M,"raw":raw,"dressed":dressed,
            "reports":reports,"recovered":readback,"decoded":decoded}


def floor_envelope(world,m):
    """Exact lower envelope for raw selected odd flux, no first-descent assumption."""
    integer(m,3)
    if min(world.states)<m:
        raise ValueError("floor not maintained")
    d=summary(world)
    b=Q(4*m,3*m+1)
    lower=Q(world.states[-1],world.source)*b**d["n"]
    if Q(2)**d["reserve"]<lower or Q(2)**d["odd"]<lower:
        raise AssertionError("chronological floor flux envelope")
    return lower


def positive_phase_certificate(world):
    """Finite first-hit membership, not a verdict for a nonterminating prefix."""
    d=summary(world)
    first=next((i for i,x in enumerate(world.states) if x==1),None)
    if first is not None and any(r.odd_sector for r in chronological_flux(world)[first:]):
        raise AssertionError("root has only even receiver edges")
    return {"first_hit":first,"odd_flux":d["odd"],"weighted_odd":d["odd_weight"],
            "future_verdict":"root witnessed" if first is not None else "unresolved"}

def flux_alias(bank):
    """Same-root, same-rank, same three-lane residues across distinct origins.

    Symbolic general witness is in FT-06; this function materializes it.
    Caller controls the bank size.
    """
    L=lcm(6*bank.modulus,*(p**(d-1)*(p-1) for p,d in bank.powers))
    marked=(((1+L,4),3+2**(1+L)),((1,4+L),5))
    if any((2**(L+5)-C)%9 for w,C in marked):
        raise AssertionError("nonintegral alias source")
    worlds=tuple(WordDiagram(w).bind((2**(L+5)-C)//9) for w,C in marked)
    packets=[]
    for w in worlds:
        if w.states[-1]!=1 or 1 in w.states[:-1]:
            raise AssertionError("not a genuine first-hit alias")
        rows=chronological_flux(w)
        packets.append(tuple(tuple(getattr(r,key)%bank.modulus for r in rows)
                             for key in ("phase","s","q")))
    if packets[0]!=packets[1] or worlds[0].source==worlds[1].source:
        raise AssertionError("flux alias failed")
    return worlds,packets[0]

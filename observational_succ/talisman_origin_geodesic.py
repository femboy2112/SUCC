"""Fixed positive-origin aperture, stopping budget and Borwein box selectors.

No assertion of global stopping. Integral certificates use exact rational
support / finite convolution, not numerical oscillatory quadrature.
"""
from fractions import Fraction as F
from math import factorial,prod
from itertools import product
from observational_succ.talisman_causal_machine import gamma_word,cylinder,check_word
from observational_succ.talisman_intertextile_pressure import pressure_tape,chord,pressure_zappa
from observational_succ.talisman_primitive_compensation import odd_arrow
from observational_succ.talisman_entanglement import nat_address

def aperture(word):
    G=gamma_word(word);P,H,C=G["P"],G["H"],G["C"];r=cylinder(G)["residue"]
    s,rem=divmod(H*r+C,P)
    assert rem==0 and 1<=s<2*H and s%2==1
    return dict(gamma=G,r=r,s=s,rho=(r-1)//2,modulus=2*P)

def next_digit(s,H,a):
    """Digit purchasing the next exact valuation from rank q."""
    if a<1 or H%2!=1 or s<1 or s%2!=1:raise ValueError("odd canonical domain")
    b=2**a
    d=((b-3*s-1)//2)*pow(3*H,-1,b)%b
    return d

def _budget(T):
    seed=T["native"]["seed"];word=tuple(r["a"] for r in T["rows"])
    states=[];rows=[];first_exhaustion=None;first_stop=None
    for i,z in enumerate(T["states"]):
        ap=aperture(word[:i]);G=ap["gamma"];P,H=G["P"],G["H"]
        r,s=ap["r"],ap["s"];q,e=divmod(seed-r,2*P)
        assert not e and q>=0 and z["x"]==s+2*H*q
        assert q==(seed//(2*P))==(z["x"]//(2*H))
        B=z["W"]-z["Q"];b=z["Q"]*(s-1);U=seed-r
        assert B==U+b>=0
        units=(z["x"]-1)//2
        assert B==2*z["Q"]*units and units==(s-1)//2+H*q
        E=B*z["Y"];R=E/z["Q"]
        if z["x"]==1:
            assert q==0 and s==1 and R==0
            if first_stop is None:first_stop=i
        else:
            assert F(2,3)<=R<=8
            if i:assert z["x"]>=5 and R>=F(8,9)
        assert (R==0)==(q==0 and s==1)==(B==0)==(z["x"]==1)
        if i:assert (5*z["Q"]>z["W"])==(B==0)
        if q==0 and first_exhaustion is None:first_exhaustion=i
        states.append(dict(mark=nat_address((51,seed,i)),i=i,aperture=ap,q=q,
                           x=z["x"],Q=z["Q"],W=z["W"],Y=z["Y"],B=B,units=units,
                           canonical_budget=b,unspent=U,E=E,R=R))
    for i,(u,v) in enumerate(zip(states,states[1:])):
        a=word[i];P,H=u["aperture"]["gamma"]["P"],u["aperture"]["gamma"]["H"]
        d=u["q"]%2**a;buy=2*P*d
        assert d==next_digit(u["aperture"]["s"],H,a)
        assert v["q"]==u["q"]//2**a
        assert v["aperture"]["r"]-u["aperture"]["r"]==buy
        assert 2**a*v["aperture"]["s"]==3*u["aperture"]["s"]+1+6*H*d
        delta=T["rows"][i]["minus"]
        assert v["B"]-u["B"]==delta==u["Q"]*F(4-2**a,3)
        assert v["canonical_budget"]-u["canonical_budget"]==buy+delta
        if not u["q"]:assert d==0 and (a,v["aperture"]["s"])==odd_arrow(u["aperture"]["s"])
        rows.append(dict(mark=T["rows"][i]["mark"],a=a,d=d,buy=buy,
                         delta=delta,canonical_delta=buy+delta,
                         form=T["rows"][i]["form"]))
    buys=sum(r["buy"] for r in rows);A=sum(r["delta"] for r in rows if r["a"]==1)
    D=-sum(r["delta"] for r in rows if r["a"]>=3)
    assert buys+states[-1]["unspent"]==seed-1
    assert states[-1]["B"]==seed-1+A-D
    assert states[-1]["canonical_budget"]==buys+A-D
    return dict(pressure=T,states=tuple(states),rows=tuple(rows),buys=buys,
                recharge=A,discharge=D,first_exhaustion=first_exhaustion,first_stop=first_stop)

def budget_tape(seed,n):
    return _budget(pressure_tape(seed,n))

def budget_chord(T,i,j):
    c=chord(T["pressure"],i,j);u,v=T["states"][i],T["states"][j]
    G=c["gamma"];D=c["real"];slope=1-F(G["P"]-G["H"],G["C"])
    actual=v["B"]-u["B"]
    assert actual==D*slope==D-(v["Q"]-u["Q"])
    assert v["canonical_budget"]-u["canonical_budget"]==actual+v["aperture"]["r"]-u["aperture"]["r"]
    return dict(chord=c,budget_delta=actual,slope=slope,
                source_purchase=v["aperture"]["r"]-u["aperture"]["r"])

def radical(z,bits=None):
    """Little-endian digits embedded as a terminating dyadic fraction."""
    if type(z) is not int or z<0:raise ValueError("natural rank")
    k=z.bit_length() if bits is None else bits
    if type(k) is not int or k<0:raise ValueError("nonnegative depth")
    return sum((F((z>>j)&1,2**(j+1)) for j in range(k)),F(0))

def cdf_uniform_sum(t,widths):
    """Independent exact convolution via truncated-power inclusion-exclusion.

    Exponential cost; use only small calibration apertures.
    """
    t=F(t);w=tuple(map(F,widths));n=len(w)
    if not 1<=n<=12 or min(w)<=0:raise ValueError("1..12 positive widths")
    u=F(0)
    for mask in product((0,1),repeat=n):
        v=max(F(0),t-sum(b*d for b,d in zip(mask,w)))
        u+=(-1)**sum(mask)*v**n
    ans=u/(factorial(n)*prod(w))
    assert 0<=ans<=1
    return ans

def borwein_selector(seed,word,calibrate=False):
    """Box-phase sinc product: exact support certificate, no quadrature.

    Width lambda of indicator, one-sided smoothing widths telescope to
    the paid common dyadic grid e. The atom aperture uses width e
    instead of lambda and selects the zero rank at this known seed depth.
    """
    if type(seed) is not int or seed<1 or seed%2!=1:raise ValueError("positive odd origin")
    ap=aperture(word);G=ap["gamma"];z=(seed-1)//2;A=G["A"]
    eta=radical(z);ell=radical(ap["rho"],A);lam=F(1,G["P"])
    eps=F(1,2**max(A,z.bit_length()))
    scale=F(1);widths=[]
    for a in G["word"]:
        new=scale/2**a;widths.append(eps*(scale-new));scale=new
    widths.append(eps*scale)
    assert sum(widths)==eps and scale==lam
    assert (ell/eps).denominator==1 and (eta/eps).denominator==1
    def cert(width):
        inside=ell<=eta<ell+width
        support=(eta,eta+eps)
        if inside:assert ell<=support[0] and support[1]<=ell+width
        else:assert support[1]<=ell or support[0]>=ell+width
        value=int(inside)
        if calibrate:
            actual=cdf_uniform_sum(ell+width-eta,widths)-cdf_uniform_sum(ell-eta,widths)
            assert actual==value
        return dict(window=(ell,ell+width),support=support,window_width=width,
                    phase=eta+eps/2-(ell+width/2),value=value)
    C=cert(lam);atom=cert(eps)
    assert C["value"]==int(z%G["P"]==ap["rho"])
    assert atom["value"]==int(seed==ap["r"])
    # Only the canonical representative can end at 1 for this word.
    first=(ap["s"]==1 and (not G["n"] or 1 not in check_word(ap["r"],G["word"])[:-1]))
    stop=int(first)*atom["value"]
    return dict(seed=seed,mark=nat_address((52,seed,G["A"],G["n"],G["C"])),
                aperture=ap,radical=eta,lower=ell,lambda_=lam,grid=eps,
                widths=tuple(widths),cylinder=C,atom=atom,first_hit_word=first,
                first_hit_selector=stop,calibrated=calibrate)

def budget_zappa(seed,n,M):
    """Carry existing raw pressure RZ plus an E=B*Y weighted channel."""
    Z=pressure_zappa(seed,n,M);T=_budget(Z["pressure"]);S=T["states"];events=[]
    for row in Z["events"]:
        i,j=row["clocks"];R=row["native"]["pair"]
        u=S[i]["E"]*S[j]["E"];v=S[i+1]["E"]*S[j+1]["E"]
        current=tuple(u*k for k in R["current"])
        transport=tuple((v-u)*k for k in R["new"])
        total=tuple(v*b-u*a for a,b in zip(R["old"],R["new"]))
        assert total==tuple(a+b for a,b in zip(current,transport))
        events.append(dict(native=row,u=u,v=v,current=current,transport=transport,total=total))
    return dict(budget=T,parent=Z,events=tuple(events),
                diagonal=tuple(dict(mark=s["mark"],native=Z["diagonal"][i],
                                    before=s["E"]**2,after=t["E"]**2,
                                    current=F(0),transport=t["E"]**2-s["E"]**2)
                               for i,(s,t) in enumerate(zip(S,S[1:]))))


def split_carry(u,v):
    u,v=tuple(u),tuple(v)
    A,B,C=aperture(u),aperture(v),aperture(u+v)
    H=A["gamma"]["H"];P=B["gamma"]["P"]
    t=check_word(C["r"],u)[-1]
    e,rem=divmod(t-B["r"],2*P)
    assert rem==0 and 0<=e<H
    assert C["s"]==B["s"]+2*B["gamma"]["H"]*e
    return dict(prefix=A,suffix=B,composite=C,mid=t,carry=e)

def split_intertwiner(seed,u,v):
    u,v=tuple(u),tuple(v);S=split_carry(u,v)
    e=S["carry"];whole=borwein_selector(seed,u+v);head=borwein_selector(seed,u)
    tail=None;rank=None
    if head["cylinder"]["value"]:
        y=check_word(seed,u)[-1];tail=borwein_selector(y,v)
        if tail["cylinder"]["value"]:
            rank=(y-S["suffix"]["r"])//S["suffix"]["modulus"]
            q=(seed-S["composite"]["r"])//S["composite"]["modulus"]
            assert rank==e+S["prefix"]["gamma"]["H"]*q
    assert whole["cylinder"]["value"]==int(rank is not None)
    assert whole["atom"]["value"]==int(rank==e)
    return dict(split=S,whole=whole,head=head,tail=tail,tail_rank=rank)

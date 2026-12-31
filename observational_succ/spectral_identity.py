"""IS: relative Hurwitz vacuum, neutral boundary and paid source certificates.

Unweighted and coefficient-weighted tails are formal locally finite rails.
All analytic values used here are rational; no infinite code is materialized.
A true source is never read from a mark or from a finite residue alias.
"""
from fractions import Fraction as Q
from math import isqrt, factorial
from observational_succ.talisman_existential import convolution
from observational_succ.talisman_aperture_decoder import rail_cell, decode_rail
from observational_succ.spectral_completion import gamma_synthesize, synthesize
from observational_succ.causal_identification import offset_rail
from observational_succ.cucc import actual_word, actual_step

NEUTRAL = ((1, 1), (0, -1))


def natural(n):
    if type(n) is not int or n < 0:
        raise ValueError("nonnegative exact integer required")
    return n


def potential(n):
    return natural(n)*(n+1)//2


def hurwitz_minus_one(n):
    """zeta(-1,n+1), derived from the relative finite prefix."""
    return -Q(1, 12)-potential(n)


def heat_jet(n):
    """Independent formal Taylor division of t*exp(-(n+1)t)/(1-exp(-t)).
    Coefficient j=2 is the t^1 coefficient of the original heat rail.
    """
    natural(n)
    den = tuple(Q((-1)**j, factorial(j+1)) for j in range(3))
    num = tuple(Q((-(n+1))**j, factorial(j)) for j in range(3))
    q = []
    for j in range(3):
        q.append((num[j]-sum(den[i]*q[j-i] for i in range(1,j+1)))/den[0])
    return tuple(q)


def from_potential(p):
    p = natural(p)
    d = 8*p+1
    r = isqrt(d)
    if r*r != d or (r-1)%2:
        raise ValueError("not an integral triangular deficit")
    return (r-1)//2


def moment(rail, degree):
    natural(degree)
    rail = tuple(rail)
    if any(type(i) is not int or i < 0 or type(w) not in (int,Q) for i,w in rail):
        raise ValueError("exact nonnegative support and rational weights")
    return sum((Q(w)*i**degree for i,w in rail), Q(0))


def boundary(n, weighted=False):
    """Symbolic exact identity: D J_n=-delta_(n+1), D^2 W_n=+delta_(n+1).
    J_n has unit weights; W_n has relative weights 1,2,... .
    """
    natural(n)
    return ((n+1, 1 if weighted else -1),)


def from_boundary(rail, weighted=False):
    rail = tuple(rail)
    if len(rail)!=1 or rail[0][1] != (1 if weighted else -1):
        raise ValueError("not a certified oriented singleton boundary")
    return natural(natural(rail[0][0])-1)


def window(n, length, weighted=False):
    """Finite independent J*0 convolution check, preserving right-edge debt
    and ordered multiplication journals; not the infinite telescoping claim.
    """
    natural(n)
    if natural(length)<1:
        raise ValueError("positive finite aperture")
    raw=tuple((n+j,j if weighted else 1) for j in range(1,length+1))
    folded,j1=convolution(raw,NEUTRAL)
    journals=(j1,)
    if weighted:
        folded,j2=convolution(folded,NEUTRAL)
        journals+=(j2,)
        ref=((n+1,1),(n+length+1,-length-1),(n+length+2,length))
    else:
        ref=((n+1,-1),(n+length+1,1))
    assert folded==ref
    return dict(raw=raw,folded=folded,reference=ref,journals=journals,
                lower=boundary(n,weighted),upper=ref[1:])


def certificate(n):
    """Construct (not infer) a certificate from an already identified source."""
    natural(n)
    P=potential(n);H=hurwitz_minus_one(n);jet=heat_jet(n)
    b=boundary(n)
    assert -jet[2]==H and from_potential(P)==from_boundary(b)==n
    return dict(source=n,tail_start=n+1,deficit=P,hurwitz=H,
                vacuum_normalized=-2*H,heat_jet=jet,boundary=b,
                weighted_boundary=boundary(n,True))


def pair_moments(x,y):
    """Finite relative tail J_y-J_x has signed mass D and moment E."""
    natural(x);natural(y)
    return x-y,potential(x)-potential(y)


def recover_pair(d,e):
    """Inverse on the declared two-unit-tail class. Equal pairs stay unknown.
    A signed scalar difference alone is NOT this pair of paid moments.
    """
    if type(d) is not int or type(e) is not int:
        raise ValueError("exact integral relative moments")
    if d==0:
        if e:
            raise ValueError("inconsistent diagonal moments")
        return dict(status="unresolved diagonal",witnesses=((0,0),(1,1)))
    if (2*e)%d:
        raise ValueError("nonintegral common centre")
    s=2*e//d-1
    if (s+d)%2 or min(s+d,s-d)<0:
        raise ValueError("nonnegative integral pair required")
    x,y=(s+d)//2,(s-d)//2
    assert pair_moments(x,y)==(d,e)
    return dict(status="identified",left=x,right=y,sum=s,difference=d)


def paid_pair_certificate(pair,reports):
    """Blind adapter: only declared exact Gamma edge reports, not true h.
    Full report bank + inverse + dependency journal survive. Finite reports
    and silent diagonal exact reports return ambiguity witnesses instead.
    """
    G=gamma_synthesize(pair,reports)
    B=G["edge_bank"]
    target=synthesize(B,pair["terminal_base"],pair["terminal_stride"])
    if target["value"] is None:
        return dict(status="unresolved",gamma=G,target=target)
    h=B["exact"]
    xs=tuple(pair[k+"_base"][0]+pair[k+"_stride"][0]*h for k in ("left","right"))
    y=target["value"]
    payload=(*xs,y)
    cell=rail_cell(payload)
    assert decode_rail(cell["center"])==payload
    proofs=tuple(transport(certificate(x),pair[k]["word"]) for x,k in zip(xs,("left","right")))
    assert all(p["terminal"]["source"]==y for p in proofs)
    return dict(status="identified",gamma=G,target=target,cell=cell,payload=payload,
                left=certificate(xs[0]),right=certificate(xs[1]),terminal=certificate(y),
                transports=proofs,relative=pair_moments(*xs))


def transport(origin, word):
    """Rebase an exact neutral source boundary along a lawful marked word.
    All clock, affine, PP and boundary coordinates retained.
    """
    n=from_boundary(origin["boundary"])
    if origin!=certificate(n):
        raise ValueError("inconsistent source certificate")
    if n<1 or n%2!=1:
        raise ValueError("positive odd Collatz source")
    w=tuple(word)
    if not w:
        raise ValueError("nonempty word")
    O=offset_rail(w)
    state=n;rows=[]
    for i,a in enumerate(w):
        b,y=actual_step(state)
        if a!=b:
            raise ValueError("uncertified branch")
        u,v=state+1,y+1
        assert 2**a*v==3*u+2**a-2
        D=potential(y)-potential(state)
        A=O["K"][i+1];C=int(O["offsets"][i]);H=3**(i+1)
        defect=2**A*v-C+H-2**A
        assert defect==H*(n+1)
        rows.append(dict(clock=i+1,a=a,before=certificate(state),after=certificate(y),
                         relative_potential=D,clock_sum=A,offset=C,scale=H,
                         transported_origin_boundary=defect//H))
        state=y
    assert actual_word(n,len(w))==(w,state)
    return dict(origin=origin,word=w,offset_rail=O,rows=tuple(rows),terminal=certificate(state))


def pullback(terminal, word):
    """Exact inverse via native Gamma offset; terminal must genuinely be paid."""
    y=from_boundary(terminal["boundary"])
    if terminal!=certificate(y):
        raise ValueError("inconsistent terminal certificate")
    O=offset_rail(tuple(word));A=O["K"][-1];H=3**len(O["word"])
    x,r=divmod(2**A*y-O["C"],H)
    if r or x<1 or x%2!=1:
        raise ValueError("not a lawful positive odd pullback")
    proof=transport(certificate(x),O["word"])
    if proof["terminal"]!=terminal:
        raise ValueError("wrong terminal")
    return proof


def joint_modular(n, M):
    natural(n)
    if natural(M)<1:
        raise ValueError("positive conductor")
    return ((n+1)%M,potential(n)%M)


def joint_period(M):
    if natural(M)<1:raise ValueError("positive conductor")
    return M if M%2 else 2*M


def paid_history_certificate(C,B,deltas,anchor=None):
    """DO exact native Gamma/Ping-Pong decoder to IS; no seed in signature.
    Unresolved constant-word lanes remain unresolved.
    """
    from observational_succ.talisman_aperture_decoder import decode_full_paid
    D=decode_full_paid(C,B,deltas,anchor)
    if D["status"]!="decoded":
        return dict(status="unresolved",native=D)
    O=transport(certificate(D["origin"]),D["gamma"]["letters"])
    assert O["terminal"]["source"]==D["terminal"]
    payload=(D["origin"],*D["gamma"]["letters"],D["terminal"])
    cell=rail_cell(payload)
    assert decode_rail(cell["center"])==payload
    return dict(status="identified",native=D,transport=O,payload=payload,cell=cell)

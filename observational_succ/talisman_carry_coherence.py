"""Exact long-range temporal entanglement of the declared arithmetic tensor.

The native Gamma conductor supplies complete character fibers and their
phases. Coherent preparation, digit section and exterior phase are typed
operations, not physical claims about the original fixed integer source.
"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd,prod
from observational_succ.talisman_entanglement import nat_address,decode_address,lag_one
from observational_succ.talisman_perfect_bridge import eisenstein_deck,affine_ports,phase_exponent,chiral_lift
from observational_succ.talisman_horizon_reconstruction import (
    first_raw_birth,birth,birth_pad,entropy_transport)
from observational_succ.talisman_transcendence import conductor_tower
from observational_succ.talisman_chronological import verify_tower
from observational_succ.talisman_riemann_zappa import native_atlas

STATES=((0,0),(0,1),(1,1),(1,2))

def bits(c):
    if c not in STATES:raise ValueError("canonical carry")
    return c[0],c[1]-c[0]

def digit(c,s,t,b=3):
    """Exact local carry transducer, with full unwrapped sums."""
    if c not in STATES or type(b) is not int or b<2 or any(type(x) is not int or not 0<=x<b for x in (s,t)):
        raise ValueError("paid digit and incoming carry")
    z=t+s+c[0];w=t+2*s+c[1]
    out=(z//b,w//b)
    assert out in STATES
    return (s,t,z%b,w%b),out,(z,w)

def scalar_path(s,t,L,b=3):
    if type(L) is not int or L<0 or type(b) is not int or b<2 or any(type(x) is not int or not 0<=x<b**L for x in (s,t)):
        raise ValueError("paid scalar pair")
    states=[STATES[0]];rows=[];s0,t0=s,t
    for i in range(L):
        s,x=divmod(s,b);t,y=divmod(t,b)
        p,c,w=digit(states[-1],x,y,b)
        rows.append(dict(index=i,ports=p,incoming=states[-1],outgoing=c,sums=w))
        states.append(c)
    for i in range(4):
        ans=sum(r["ports"][i]*b**j for j,r in enumerate(rows))
        assert ans==(s0,t0,(s0+t0)%b**L,(2*s0+t0)%b**L)[i]
    return tuple(rows),tuple(states)

def transition(b=3):
    """Odd-radix transition census and closed product of bit kernels.
    Even b is deliberately rejected for this product formula.
    """
    if type(b) is not int or b<3 or b%2!=1:raise ValueError("odd radix >=3")
    K=lambda a,z:F(b+1 if a==z else b-1,2*b)
    M=[]
    for c in STATES:
        counts=Counter(digit(c,s,t,b)[1] for s,t in product(range(b),repeat=2))
        row=tuple(F(counts[d],b*b) for d in STATES)
        assert row==tuple(prod(K(a,z) for a,z in zip(bits(c),bits(d))) for d in STATES)
        M.append(row)
    return tuple(M)

def gaps(L,region):
    if type(L) is not int or L<0:raise ValueError("natural length")
    R=frozenset(region)
    if not R<=set(range(L)):raise ValueError("unpaid digit")
    cut=tuple(i for i in range(1,L) if ((i-1 in R)!=(i in R)))
    prev=0;g=[]
    for i in cut:g.append(i-prev);prev=i
    return cut,tuple(g)

def scalar_spectrum(L,region,b=3,*,enumerate_weights=True):
    """All-Renyi spectrum from the crossed carry variables, no fitted law."""
    if type(b) is not int or b<3 or b%2!=1:raise ValueError("odd radix >=3")
    cut,delta=gaps(L,region)
    factors=tuple((F(b**g+1,2*b**g),F(b**g-1,2*b**g)) for g in delta for _ in range(2))
    purity=prod((p*p+r*r for p,r in factors),start=F(1))
    # Weights factor by innovations: optionally list the spectrum, not required
    # for large chronological domains. Exact degeneracies and collision charge.
    weights=None
    if enumerate_weights:
        weights=(F(1),)
        for pair in factors:weights=tuple(x*y for x in weights for y in pair)
        assert sum(weights)==1 and sum(x*x for x in weights)==purity
    return dict(cuts=cut,gaps=delta,bit_factors=factors,rank=4**len(cut),
                purity=purity,charge=4**len(cut)*purity,weights=weights)

def markov_joint(L,cut,b=3):
    """Independent four-state matrix propagation for specified carry times."""
    T=transition(b);j=0;D={():F(1)};prev=0
    for i in cut:
        if type(i) is not int or not prev<i<=L:raise ValueError("ordered carry times")
        for j in range(prev,i):
            N=defaultdict(F)
            for path,p in D.items():
                state=path[-1] if path else STATES[0]
                # expand last state only temporarily within this gap
                for z,w in zip(STATES,T[STATES.index(state)]):N[path+(z,) if j==prev else path[:-1]+(z,)]+=p*w
            D=N
        prev=i
    return D

def smith_schedule(ell):
    """Ramified digits from low to high, interleaving y0,x0,y1,x1,..."""
    if type(ell) is not int or ell<0:raise ValueError("natural level")
    return tuple((1-i%2,i//2) for i in range(ell))

def split_smith_path(ell,s,t):
    d=eisenstein_deck(ell);s=d.canonical(s);t=d.canonical(t)
    paths=tuple(scalar_path(s[k],t[k],(ell+(k==1))//2) for k in range(2))
    return tuple(dict(layer=i,coordinate=k,**paths[k][0][j]) for i,(k,j) in enumerate(smith_schedule(ell)))

def temporal_spectrum(ell,region,*,enumerate_weights=True):
    schedule=smith_schedule(ell);R=frozenset(region)
    if not R<=set(range(ell)):raise ValueError("unpaid region")
    two=tuple(scalar_spectrum(sum(k==c for k,j in schedule),
             {j for i,(k,j) in enumerate(schedule) if k==c and i in R},
             enumerate_weights=enumerate_weights) for c in range(2))
    weights=tuple(p*q for p in two[0]["weights"] for q in two[1]["weights"]) if enumerate_weights else None
    return dict(level=ell,region=tuple(sorted(R)),coordinates=two,rank=prod(z["rank"] for z in two),
                purity=prod(z["purity"] for z in two),charge=prod(z["charge"] for z in two),weights=weights)

def phase_prefix(ell,depth,coefficient=0):
    """Exact Schmidt weights across old/new ramified layers with ESX wedge.
    Group coarse rows by carry coset and cross-character labels. Local
    low-low/high-high phases do not change the spectrum.
    """
    if type(depth) is not int or not 0<=depth<=ell or type(coefficient) is not int:
        raise ValueError("paid prefix and signed phase")
    big=eisenstein_deck(ell);small=eisenstein_deck(depth)
    qx,qy=small.moduli;Qx,Qy=big.moduli;rx,ry=Qx//qx,Qy//qy
    ax=Qx//gcd(Qx,coefficient*qy);ay=Qx//gcd(Qx,coefficient*qx)
    assert ry%ax==0 and rx%ay==0
    rows=[];count=Counter()
    for s,t in product(small.elements(),repeat=2):
        c=tuple(((t[k]+s[k])//q,(t[k]+2*s[k])//q) if r>1 else ()
                  for k,(q,r) in enumerate(((qx,rx),(qy,ry))))
        key=(c,(s[0]%ax,t[0]%ax,s[1]%ay,t[1]%ay))
        count[key]+=1
        rows.append(dict(mark=nat_address((8,ell,depth,*s,*t)),secret=s,pad=t,
                         low_ports=affine_ports(small,s,t),carry=c,characters=key[1]))
    n=small.size**2;weights=tuple(F(v,n) for _,v in sorted(count.items()))
    return dict(level=ell,depth=depth,coefficient=coefficient,cross_moduli=(ax,ay),coarse=small.moduli,
                fine=big.moduli,rank=len(weights),weights=weights,purity=sum(x*x for x in weights),
                sectors=tuple(sorted(count.items())),rows=tuple(rows))

def chronological_pad(ell):
    """Refactor the same native Gamma character fiber by ALL actual births.
    This is a reversible change of section relative to HR two-stage pad.
    """
    schedule=smith_schedule(ell);tower=conductor_tower(first_raw_birth(ell));verify_tower(tower)
    births=tuple(birth(tower,first_raw_birth(i),first_raw_birth(i+1),_verified=True) for i in range(ell))
    total=birth(tower,0,first_raw_birth(ell),_verified=True)
    old=birth_pad(ell,tower);bychar={r["character"]:r for r in old["rows"]}
    rows=[]
    for j in range(3**ell):
        k=j;phase=F(0);digits=[];rail=[]
        for B in reversed(births):
            phase+=B.phase(k);parent,l=B.split(k)
            assert B.join(parent,l)==k
            rail.append(dict(parent=parent,child=k,digit=l,phase=B.phase(k),source_mark=B.source_mark))
            digits.append(l);k=parent
        assert k==0 and phase%1==total.phase(j)==bychar[j]["phase"]
        digits=digits[::-1];rail=rail[::-1]
        t=tuple(sum(a*3**i for a,(c,i) in zip(digits,schedule) if c==k) for k in range(2))
        rows.append(dict(mark=nat_address((9,0,ell,j)),character=j,history=tuple(rail),
                         digits=tuple(digits),pad=t,old_pad=bychar[j]["pad"],phase=phase%1,probability=F(1,3**ell)))
    assert {r["pad"] for r in rows}==set(eisenstein_deck(ell).elements())
    return dict(level=ell,tower=tower,births=births,total=total,rows=tuple(rows))

def digit_tensor_rows(ell,coefficient=0):
    """Uniform-support digit-level representation of the actual parent tensor."""
    d=eisenstein_deck(ell);out={}
    for s,t in product(d.elements(),repeat=2):
        rail=split_smith_path(ell,s,t);row=tuple(r["ports"] for r in rail)
        assert row not in out
        out[row]=phase_exponent(d,s,t,coefficient)
    return out

def native_carry_pairs(m,ell):
    """Actual selected RZ pair operands; empirical NOT uniform birth reference."""
    n=native_atlas(m);d=eisenstein_deck(ell);h=n.raw;rows=[]
    for a,b,cut in h.pairs:
        w,z=n.words[a-h.start],n.words[b-h.start]
        s=d.reduce(chiral_lift(w.D,w.remainder));t=d.reduce(chiral_lift(z.D,z.remainder))
        rail=split_smith_path(ell,s,t)
        raw=z.D*w.remainder-w.D*z.remainder
        rows.append(dict(mark=nat_address((10,0,a,b)),left=w,right=z,source_cut=cut,determinant=raw,
                         source=(a,b),secret=s,pad=t,rail=rail))
    return dict(source=n,rows=tuple(rows))

def pp_carry_current(x,turns,depth):
    """Actual live lag-one PP marked inputs, not the synthetic uniform pad.
    Compare scalar ternary carry after depth digits on both raw operands.
    """
    if type(depth) is not int or depth<1:raise ValueError("positive finite depth")
    T=lag_one(x,turns);q=3**depth;A={};B={};rows=[]
    for e in T["edges"]:
        if not e[9]:continue
        i,a,b,X,Y=e[:5];mark=nat_address((11,x,i))
        before=scalar_path(a%q,b%q,depth)[1][-1];after=scalar_path(X%q,Y%q,depth)[1][-1]
        A[mark]=STATES.index(before);B[mark]=STATES.index(after)
        rows.append(dict(mark=mark,edge=e,before=before,after=after,source=(x,i)))
    return dict(tape=T,rows=tuple(rows),transport=entropy_transport(A,B,4) if rows else None)


def separator_information(L,a,g,b=3):
    """Exact entropy parameters for pure A|B|C on one digit chain.
    I(A:C|B)=2[h(p_endpoint)-h(p_gap)], h in chosen log base.
    Its natural-log upper bound is 2 log(1+b^(-2g)).
    """
    if any(type(z) is not int for z in (L,a,g,b)) or not 0<a<a+g<L or b<3 or b%2!=1:
        raise ValueError("three nonempty contiguous regions, odd radix")
    return dict(left=a,gap=g,right=L-a-g,
                marginal_bias=F(b**(a+g)-1,2*b**(a+g)),
                innovation_bias=F(b**g-1,2*b**g),
                upper_log_argument=(1+F(1,b**(2*g)))**2)

"""Native Collatz adaptive Chebyshev charts, all turns exact rational.

A moving dyadic frame gives degree 3. The dyadic branch domain, raw
Gamma carry and primitive/PP edge remain separate; no fixed-circle
conjugacy or global Collatz conclusion is asserted.
"""
from fractions import Fraction as F
from math import gcd
from observational_succ.talisman_causal_machine import (
    gamma_word, cylinder, check_word, decode_gamma, sector, chiral_sector,
)
from observational_succ.talisman_entanglement import odd_arrow, nat_address, neutral_pair, zigzag
from observational_succ.talisman_primitive_compensation import edge
from observational_succ.talisman_chebyshev_discrimination import (
    sheet_step, half_distance, cosine_equal,
)


def _chart(m,p=1):
    if type(m) is not int or m<1 or m%2==0 or type(p) is not int or gcd(p,m)!=1:
        raise ValueError("odd positive modulus and unit numerator")


def _turn(t):
    t=F(t)
    return dict(raw=t,phase=t%1,winding=t//1)


def root_tower(x,m,depth):
    """Finite levels of the native dyadic solenoid at frequency 1/m."""
    _chart(m)
    if type(x) is not int or type(depth) is not int or depth<0:
        raise ValueError("integer coordinate and nonnegative depth")
    rows=tuple(dict(level=k,modulus=m*2**k,residue=x%(m*2**k),
                    **_turn(F(x,m*2**k))) for k in range(depth+1))
    assert all((2*b["phase"]-a["phase"]).denominator==1
               for a,b in zip(rows,rows[1:]))
    return rows


def selector(residue,depth):
    """Return exact a if visible, else None (never silently zero)."""
    if type(depth) is not int or depth<1 or type(residue) is not int or residue%2!=1:
        raise ValueError("odd dyadic input, positive paid depth")
    t=(3*residue+1)%2**depth
    return None if t==0 else (t&-t).bit_length()-1


def tower_word(seed,word,m,k):
    """Exact solenoid root lookahead: target level k uses source k+A."""
    _chart(m)
    if type(k) is not int or k<1: raise ValueError("positive target depth")
    G=gamma_word(word);x=seed;y=check_word(x,G["word"])[-1]
    A,H,C=G["A"],G["H"],G["C"]
    source=root_tower(x,m,k+A);target=root_tower(y,m,k)
    rows=[]
    for j,z in enumerate(target):
        s=source[j+A]
        predicted=H*s["raw"]+F(C,s["modulus"])
        assert predicted==z["raw"]
        p=H*s["residue"]+C
        assert p%G["P"]==0 and (p//G["P"])%z["modulus"]==z["residue"]
        rows.append(dict(source=s,target=z,affine_numerator=p,reduced=predicted%1,
                         twist=F(C,s["modulus"]),degree=H))
    return dict(seed=x,target=y,gamma=G,word=G["word"],source=source,
                result=target,rows=tuple(rows))


def precision_alias(word,m,k):
    """Paid word known; one digit less than A+k cannot determine target k>=2."""
    _chart(m)
    if type(k) is not int or k<2: raise ValueError("nontrivial target dyadic depth")
    G=gamma_word(word);d=G["A"]+k-1
    x=cylinder(G)["residue"];z=x+m*2**d
    wl=check_word(x,G["word"]);wr=check_word(z,G["word"])
    y,v=wl[-1],wr[-1]
    assert (v-y)==G["H"]*m*2**(k-1)
    assert (z-x)%(m*2**d)==0 and (v-y)%(m*2**k)!=0
    return dict(word=G["word"],gamma=G,paid=d,target_depth=k,
                left=wl,right=wr,input_modulus=m*2**d,target_modulus=m*2**k,
                signed_target_delta=v-y)


def native_tape(seed,n,m,p=1):
    """Marked moving chart and both centered rails; exact parent primitive edge."""
    _chart(m,p)
    if type(n) is not int or n<1: raise ValueError("positive raw length")
    eta=F(p,m); x=seed;P=H=1;C=0;word=[];rows=[]
    for i in range(n):
        a,y=odd_arrow(x);raw=edge(x,i);Q=P*2**a
        T=eta*P*x;U=eta*Q*y;twist=eta*P
        assert U==3*T+twist
        centered={}
        for s in (-1,1):
            initial=eta*P*(x+s);end=eta*Q*(y+s)
            drive=eta*P*(1+s*(2**a-3))
            assert end==3*initial+drive
            centered[str(s)]=dict(initial=_turn(initial),target=_turn(end),twist=drive)
        assert centered["1"]["target"]["raw"]-centered["-1"]["target"]["raw"]==2*eta*Q
        assert (centered["1"]["twist"]==0)==(a==1)
        assert (centered["-1"]["twist"]==0)==(a==2)
        ch=(-1)**a;s=sector(x);rug=ch if s=="D" else 0
        assert y%3==ch%3 and (Q*y-P)%3==0
        if s!="S": assert ch==-int(s=="A")+int(s=="V")+rug
        # Sine sign of unscaled ternary phase is ch; both cosines are -1/2.
        chirality=dict(sector=s,form=chiral_sector(x),orientation=ch,
                       residue=y%3,ternary_turn=F(y%3,3),rug=rug,
                       moving_ternary=F((Q*y)%3,3),scale_before=P%3,scale_after=Q%3,
                       zero_marker=(y==1))
        C=3*C+P;H*=3;P=Q;word.append(a)
        assert P*y==H*seed+C
        rows.append(dict(mark=nat_address((48,seed,i)),clock=i,origin=seed,x=x,y=y,a=a,
                         source=_turn(T),target=_turn(U),twist=twist,centered=centered,
                         chirality=chirality,gamma=(P,H,C),raw=raw))
        x=y
    G=gamma_word(word)
    assert (P,H,C)==(G["P"],G["H"],G["C"]) and decode_gamma(n,G["A"],C)==tuple(word)
    centered_gamma={}
    for s in (-1,1):
        c=C+s*(P-H)
        assert P*(x+s)==H*(seed+s)+c
        center=eta*c
        assert eta*P*(x+s)==H*eta*(seed+s)+center
        centered_gamma[str(s)]=dict(integer_carry=c,turns=center)
    return dict(seed=seed,target=x,m=m,p=p,rows=tuple(rows),gamma=G,
                centered_gamma=centered_gamma,real_slope=F(H,P),moving_degree=H)


def _seed_for(word,m,residue):
    G=gamma_word(word);D=cylinder(G);q=D["modulus"];r=D["residue"]
    return r+q*((residue-r)*pow(q,-1,m)%m) if m>1 else r


def native_mirror(word,m,p=1,h=1):
    """Same legal word, mirror residues on odd grid; signed native J*0 contrast."""
    _chart(m,p)
    word=tuple(word)
    if m<5 or gcd(m,6)!=1 or not word or type(h) is not int or not 1<=h<m:
        raise ValueError("nonempty word, prime-to-six grid and nonzero residue")
    v=h*pow(p,-1,m)%m
    x,z=_seed_for(word,m,v),_seed_for(word,m,-v)
    wl,wr=check_word(x,word),check_word(z,word)
    G=gamma_word(word);phi=F(p*G["C"],m)
    test=sheet_step(F(h,m),phi,G["H"])
    L=F(p*G["P"]*wl[-1],m);R=F(p*G["P"]*wr[-1],m)
    assert (L-test["left"]).denominator==1 and (R-test["right"]).denominator==1
    assert test["split"]==not_equal_cos(L,R)
    mark1,mark2=nat_address((49,x,len(word))),nat_address((49,z,len(word)))
    J=neutral_pair(mark1,mark2,G["P"]*wl[-1],G["P"]*wr[-1],m)
    return dict(word=word,gamma=G,left=wl,right=wr,p=p,m=m,
                left_target=_turn(L),right_target=_turn(R),sheet=test,pair=J)


def not_equal_cos(x,y):
    return not cosine_equal(x,y)


def grid_rank(word,m,p=1):
    """Exact virtual rank on realized prime-to-six grid, not Haar on selected orbit."""
    _chart(m,p)
    if m<5 or gcd(m,6)!=1: raise ValueError("odd prime-to-six grid")
    G=gamma_word(word);g=gcd(m,p*G["C"])
    H=(m-1)//2;inactive=tuple(h for h in range(1,H+1) if half_distance(F(h*p*G["C"],m))==0)
    assert len(inactive)==(g-1)//2
    assert len({min((G["H"]*h)%m,(-G["H"]*h)%m) for h in range(1,H+1)})==H
    return dict(gamma=G,m=m,p=p,aperture=H,rank=H-len(inactive),
                inactive=inactive,gcd=g)


def sampled_limit(word,parameter,m):
    """For m=5^k approximate a real frequency parameter by a unit p/m.
    Realized full rational grid at one fixed finite word (varying origins).
    """
    if type(m) is not int or m<5: raise ValueError("power of five")
    q=m
    while q%5==0:q//=5
    if q!=1: raise ValueError("power of five")
    target=F(parameter);v=target*m;p0=v//1
    p=min((p for p in (p0,p0+1) if gcd(p,m)==1),key=lambda z:abs(F(z,m)-target))
    eta=F(p,m);assert abs(eta-target)<=F(1,m)
    G=gamma_word(word);rows=[]
    for j in range(m):
        x=_seed_for(G["word"],m,j*pow(p,-1,m)%m)
        path=check_word(x,G["word"]);T=eta*x;U=eta*G["P"]*path[-1]
        assert T%1==F(j,m) and U==G["H"]*T+eta*G["C"]
        rows.append(dict(mark=nat_address((50,m,zigzag(p),nat_address(G["word"]),x,j)),origin=x,states=path,source=_turn(T),target=_turn(U)))
    return dict(m=m,p=p,eta=eta,parameter=target,gamma=G,rows=tuple(rows))


def singular_pair(k,m=1):
    """No continuous dyadic extension at -1/3: two actual integer sequences."""
    _chart(m)
    if type(k) is not int or k<2 or k%2: raise ValueError("positive even k")
    y=1+6*m
    x,z=((2**k*t-1)//3 for t in (1,y))
    assert odd_arrow(x)==(k,1) and odd_arrow(z)==(k,y)
    assert x%m==z%m
    assert x%2**k==z%2**k==(-pow(3,-1,2**k))%2**k
    assert 1%4!=y%4
    return dict(k=k,m=m,left=(x,1),right=(z,y),odd_residue=x%m,dyadic_residue=x%2**k,
                paid_selector=selector(x,k),recovered_selector=selector(x,k+1))

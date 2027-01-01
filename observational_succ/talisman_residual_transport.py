"""Exact live residual block cocycle, conditional CRT overlap, old-clock price.

The finite Fourier/Poisson comparison is an explicit embedding of
residue fibres, not conjugacy of the nonlinear Collatz dynamics.
"""
from fractions import Fraction as F
from observational_succ.talisman_retrograde_resonance import (
    resonance_cylinder, six_refinement, resonance_trace, resonance_history, resonance_zappa,
)
from observational_succ.talisman_retrograde_compensation import retrograde_tail,SIGNS
from observational_succ.talisman_adelic_convergence import vp
from observational_succ.talisman_causal_machine import gamma_word,cylinder,nat_address


def transport_gate(old,word,new):
    """Exact conditional joint cylinder relative to one actual Gamma word fibre.

    old/new are positive-depth RR-02 threshold cylinders, not stochastic
    draws. Clock caps and zero terminal exclusions remain pointwise masks.
    """
    G=gamma_word(word);l=G["n"];P,H,C=G["P"],G["H"],G["C"]
    if l<1 or G["word"][0]!=old["offset"]["letter"]:raise ValueError("old letter must begin block")
    e=old["c"]+old["s"];f=new["c"]+new["s"]
    t=old["offset"]["rebased_anchor"];u=new["offset"]["rebased_anchor"]
    K=C+P*u-H*t
    common=min(f,l+e);compatible=K%3**common==0
    extra=max(0,f-l-e);a=new["offset"]["letter"]
    r=cylinder(G)["residue"];M=2*P;z=(H*r+C)//P
    assert P*z==H*r+C and z%2 and r%2
    ko=(-(r+t)*pow(M,-1,3**e))%3**e
    kb=((new["binary_residue"]-z)//2*pow(H,-1,2**a))%(2**a)
    after=max(0,f-l);kt=None
    if (z+u)%3**min(f,l)==0:
        kt=0 if not after else (-(z+u)//H*pow(2,-1,3**after))%3**after
    if kt is None:agree=False
    else:agree=(ko-kt)%3**min(e,after)==0
    assert agree==compatible
    result=dict(gamma=G,old=old,new=new,source_residue=r,source_period=M,target_residue=z,
           signed_carry=K,required_carry_depth=common,extra_ternary=extra,compatible=compatible,
           old_rank_residue=ko,new_binary_rank=kb,new_ternary_rank=kt,new_ternary_depth=after,
           rank_residue=None,rank_modulus=None,source_joint_residue=None,source_joint_modulus=None,
           joint_word_density=F(0),conditional_old_density=F(0))
    if compatible:
        h=3**max(e,after);b=2**a;v=ko if e>=after else kt
        k=(kb+b*((v-kb)*pow(b,-1,h)%h))%(b*h)
        x=r+M*k;y=z+2*H*k
        assert x%old["modulus"]==old["residue"] and y%new["modulus"]==new["residue"]
        assert (H*x+C)==P*y
        assert b*h==2**a*3**(e+extra)
        result.update(rank_residue=k,rank_modulus=b*h,source_joint_residue=x,
                   source_joint_modulus=M*b*h,joint_word_density=F(1,b*h),
                   conditional_old_density=F(1,2**a*3**extra))
    return result


def residual_block(A,B,word,clocks):
    """Exact signed residual and carry between two live marked revelations."""
    if not(A["live_revelation"] and B["live_revelation"]):raise ValueError("live revelations")
    i,j=A["parent"]["clock"],B["parent"]["clock"]
    if j<=i or len(word)!=j-i:raise ValueError("chronological block")
    U,V=A["parent"]["parent_source"],B["parent"]["parent_source"]
    Au,Bu=A["residual"],B["residual"];c,d=Au["ternary_depth"],Bu["ternary_depth"]
    R,S=Au["signed_residual"],Bu["signed_residual"]
    assert R>0 and S>0
    t=A["parent"]["offset"]["rebased_anchor"];u=B["parent"]["offset"]["rebased_anchor"]
    G=gamma_word(word);P,H,C=G["P"],G["H"],G["C"];l=j-i
    K=C+P*u-H*t
    assert P*3**d*S==H*3**c*R+K
    m=min(d,l+c);assert K%3**m==0
    left=P*3**(d-m)*S;right=3**(l+c-m)*R;carry=K//3**m
    assert left==right+carry
    h0=c+vp(R,3);h1=d+vp(S,3);depth=None if K==0 else vp(K,3)
    if depth is None:assert h1==l+h0;mode="homogeneous"
    elif depth<l+h0:assert h1==depth;mode="carry_limited"
    elif depth>l+h0:assert h1==l+h0;mode="source_limited"
    else:assert h1>=depth;mode="second_resonance"
    f0=U["Q"]*3**c*R;f1=V["Q"]*3**d*S;transport=f1-f0
    E=A["parent"]["parent_target"];D=B["parent"]["parent_target"]
    sig0=A["parent"]["new_sign"];sig1=B["parent"]["new_sign"]
    assert f0==E["W"]+sig0*E["Q"] and f1==D["W"]+sig1*D["Q"]
    assert transport==U["Q"]*F(K,H)==D["W"]-E["W"]+sig1*D["Q"]-sig0*E["Q"]
    gate=transport_gate(A["cylinder"],word,B["cylinder"])
    assert gate["compatible"] and K==gate["signed_carry"]
    assert U["state"]%gate["source_joint_modulus"]==gate["source_joint_residue"]
    front0=i-gate["old"]["c"]-gate["old"]["s"];front1=j-gate["new"]["c"]-gate["new"]["s"]
    new_clocks=tuple(range(front1,front0)) if front1<front0 else ()
    assert len(new_clocks)==gate["extra_ternary"]
    lifetime={h["clock"]:h for h in B["lifetime"]}
    price=[];prim=F(0);gam=F(0)
    for k in new_clocks:
        V0=clocks[k];assert k in lifetime and j+1<=lifetime[k]["deadline"]
        prim+=V0["admittance"];gam+=V0["Q"]
        price.append(dict(mark=nat_address((60,i,j,k)),clock=k,state=V0["state"],
            primitive_price=V0["admittance"],gamma_price=V0["Q"],deadline=lifetime[k]["deadline"]))
    return dict(mark=nat_address((61,i,j)),first=A["mark"],second=B["mark"],
                i=i,j=j,old_sign=sig0,new_sign=sig1,gamma=G,gate=gate,
                old_residual=R,new_residual=S,old_c=c,new_c=d,signed_carry=K,
                common_depth=m,divided_left=left,divided_source=right,divided_carry=carry,
                carry_depth=depth,old_total_depth=h0,new_total_depth=h1,mode=mode,
                normalized_before=f0,normalized_after=f1,normalized_transport=transport,
                gamma_motion=D["W"]-E["W"],signed_endpoint_motion=sig1*D["Q"]-sig0*E["Q"],
                old_frontier=front0,new_frontier=front1,additional_clocks=new_clocks,
                original_clock_prices=tuple(price),primitive_price=prim,gamma_price=gam)


def transport_trace(x,n):
    T=resonance_trace(x,n);rows=T["rows"];clocks=T["native"]["native"]["rows"]
    w=T["native"]["native"]["word"];blocks=[];prior=None;occ={};seen_distinct=[]
    signed=[(F(0),F(0)) for _ in rows];priced=list(signed)
    for r in rows:
        if not r["live_revelation"]:continue
        if prior is not None:
            i,j=prior["parent"]["clock"],r["parent"]["clock"]
            B=residual_block(prior,r,w[i:j],clocks);blocks.append(B)
            sig=B["new_sign"]
            signed[j]=tuple(B["normalized_transport"] if p==sig else F(0) for p in SIGNS)
            priced[j]=tuple(B["primitive_price"] if p==sig else F(0) for p in SIGNS)
            for k in B["additional_clocks"]:
                occ[k]=occ.get(k,0)+1
                assert occ[k]<=(clocks[k]["state"]+1).bit_length()-2
            if r["parent"]["distinct_source_prefix"]:seen_distinct.append(B)
        prior=r
    p=sum((b["primitive_price"] for b in seen_distinct),F(0));q=sum((b["gamma_price"] for b in seen_distinct),F(0))
    tv=sum((abs(b["normalized_transport"]) for b in seen_distinct),F(0))
    assert p<=12*retrograde_tail() and q<=2**40*x*retrograde_tail()
    assert tv<=(9*2**40-7)*x
    # Check cocycle across triples without replacing any intervening carry.
    for B,D in zip(blocks,blocks[1:]):
        G=gamma_word(w[B["i"]:D["j"]]);P,H,C=G["P"],G["H"],G["C"]
        K=C+P*rows[D["j"]]["parent"]["offset"]["rebased_anchor"]-H*rows[B["i"]]["parent"]["offset"]["rebased_anchor"]
        assert K==D["gamma"]["H"]*B["signed_carry"]+B["gamma"]["P"]*D["signed_carry"]
        assert D["normalized_after"]-B["normalized_before"]==B["normalized_transport"]+D["normalized_transport"]
    return dict(native=T,origin=x,blocks=tuple(blocks),occurrences=occ,
        signed_weights=tuple(signed),price_weights=tuple(priced),
        distinct_signed_variation=tv,distinct_primitive_price=p,distinct_gamma_price=q)


def transport_history(x,n):
    if type(n) is not int or n<1:raise ValueError("positive length")
    T=transport_trace(x,n+1);A=resonance_history(x,n)
    assert T["native"]==A["trace"]
    return dict(native=A,trace=T,origin=x,n=n,lookahead=T["native"]["rows"][-1])


def _marked_native(Z):
    while "reports" not in Z or "marks" not in Z:Z=Z["native"]
    return Z


def transport_zappa(T,M):
    """Two separate signed/price spectra on the full marked native pair tree."""
    Z=resonance_zappa(T["native"],M);R=T["trace"]
    W={"signed":R["signed_weights"],"old_clock_price":R["price_weights"]}
    index={m:i for i,m in enumerate(_marked_native(Z)["marks"])}
    labels=((-1,-1),(-1,1),(1,-1),(1,1))
    keys=("before","after","frozen","transport","motion","absolute","absolute_motion",
          "excluded","within","cross","coarse","roof_debt")
    L={q:{s:{k:[[F(0)]*3 for _ in labels] for k in keys} for s in (0,1,2)} for q in W};ev=[]
    for z in Z["events"]:
        p=z
        while "pair" not in p or "raw_lag" not in p:p=p["parent"]
        pair=p["pair"];i,j=(index[m] for m in pair["marks"]);h=p["raw_lag"];g=p["block_lag"]
        entry={}
        for q,w in W.items():
            old=tuple(w[i][SIGNS.index(a)]*w[j][SIGNS.index(b)] for a,b in labels)
            new=tuple(w[i+1][SIGNS.index(a)]*w[j+1][SIGNS.index(b)] for a,b in labels)
            entry[q]=dict(before_weight=old,after_weight=new)
            for l,(u,v) in enumerate(zip(old,new)):
                for s,B in L[q].items():
                    d=abs(h)**s
                    for k,J in enumerate(pair["current"]):
                        bef=u*pair["old"][k]/d;aft=v*pair["new"][k]/d;fr=u*J/d;tr=(v-u)*pair["new"][k]/d;mo=fr+tr
                        assert aft-bef==mo
                        for key,val in zip(keys[:7],(bef,aft,fr,tr,mo,abs(fr),abs(mo))):B[key][l][k]+=val
                        B[p["kind"]][l][k]+=fr
                        if pair["excluded"]:B["excluded"][l][k]+=fr
                        if g:
                            co=u*J/abs(g)**s;B["coarse"][l][k]+=co;B["roof_debt"][l][k]+=fr-co
        ev.append(dict(parent=z,weights=entry,source=residue_mark(R,i),target=residue_mark(R,j)))
    caps={}
    for q,w in W.items():
        os=tuple(sum(abs(t[a]) for t in w[:-1]) for a in (0,1));ns=tuple(sum(abs(t[a]) for t in w[1:]) for a in (0,1))
        caps[q]=(os,ns)
        for s,B in L[q].items():
            for l,(a,b) in enumerate(labels):
                i,j=SIGNS.index(a),SIGNS.index(b)
                for k in range(3):
                    assert B["motion"][l][k]==B["after"][l][k]-B["before"][l][k]==B["frozen"][l][k]+B["transport"][l][k]
                    assert B["frozen"][l][k]==B["within"][l][k]+B["cross"][l][k]==B["within"][l][k]+B["coarse"][l][k]+B["roof_debt"][l][k]
                    assert B["absolute"][l][k]<=os[i]*os[j] and B["absolute_motion"][l][k]<=os[i]*os[j]+ns[i]*ns[j]
    return dict(native=Z,source=T,weights=W,spectra=L,events=tuple(ev),caps=caps)


def residue_mark(R,i):
    return next((b["mark"] for b in R["blocks"] if b["j"]==i),None)


def fibre_characters(C):
    """Exact CRT character exponents (mod six), including torsor offset."""
    children=six_refinement(C)["children"];B=C["binary_modulus"]
    b0,t0=children[0]["binary_digit"],children[0]["ternary_digit"]
    rows=[]
    for k,z in enumerate(children):
        beta=(z["binary_digit"]-b0)%2
        tau=((z["ternary_digit"]-t0)*pow(B,-1,3))%3
        assert k==(3*beta+4*tau)%6
        exponents=tuple((3*(j*beta%2)+2*(2*j*tau%3))%6 for j in range(6))
        assert exponents==tuple(j*k%6 for j in range(6))
        rows.append(dict(child=z,k=k,beta=beta,tau=tau,exponents=exponents))
    return dict(parent=C,rows=tuple(rows),binary_origin=b0,ternary_origin=t0)


def lift_character(m,j):
    """Integer root-of-unity sum certificate for normalized periodic lift."""
    if m<1 or not 0<=j<6*m:raise ValueError("frequency domain")
    return dict(exponents=tuple(j*k%6 for k in range(6)),
                sum=6 if j%6==0 else 0,base_frequency=j//6 if j%6==0 else None)


def dft(f):
    """Positive unitary DFT; numerical evaluation, not exact proof oracle."""
    from cmath import exp,pi
    from math import sqrt
    m=len(f)
    if not m:raise ValueError("nonempty function")
    terms=tuple((r,u) for r,u in enumerate(f) if u)
    return tuple(sum(u*exp(2j*pi*((r*j)%m)/m) for r,u in terms)/sqrt(m) for j in range(m))


def fibre_injection(C,f):
    if len(f)!=6:raise ValueError("six cells")
    M=C["modulus"];r=C["residue"];v=[0]*(6*M)
    for k,u in enumerate(f):v[r+k*M]=u
    return tuple(v)


def fibre_transform(C,f):
    from cmath import exp,pi
    from math import sqrt
    M=C["modulus"];r=C["residue"];g=dft(f)
    return tuple(exp(2j*pi*((r*j)%(6*M))/(6*M))*g[j%6]/sqrt(M) for j in range(6*M))


def parity(f,epsilon):
    if epsilon not in (0,1) or not f:raise ValueError("parity domain")
    return tuple((u+(-1)**epsilon*f[-r])/2 for r,u in enumerate(f))


def theta(f,t,epsilon,N=None):
    """Symmetric Gaussian sum and analytic absolute omitted-tail bound.
    
    The reported bound covers truncation, not floating point roundoff.
    """
    from math import sqrt,exp,pi,ceil
    if t<=0:raise ValueError("positive t")
    g=parity(f,epsilon);m=len(g)
    if N is None:N=ceil(10*sqrt(m/t))+1
    if type(N) is not int or N<1:raise ValueError("positive truncation")
    q=(N+2)**epsilon/(N+1)**epsilon*exp(-pi*t*(2*N+3)/m)
    if q>=1:raise ValueError("tail is not decreasing geometrically")
    v=sum((n/sqrt(m))**epsilon*g[n%m]*exp(-pi*t*n*n/m) for n in range(-N,N+1))
    bound=2*max(map(abs,g))*((N+1)/sqrt(m))**epsilon*exp(-pi*t*(N+1)**2/m)/(1-q)
    return v,bound


def theta_reflection(f,t,epsilon):
    g=dft(f);a,da=theta(f,t,epsilon);b,db=theta(g,1/t,epsilon)
    multiplier=(-1j)**epsilon*t**(-0.5-epsilon)
    return dict(left=a,right=multiplier*b,truncation_bound=da+abs(multiplier)*db,
                discrepancy=abs(a-multiplier*b))

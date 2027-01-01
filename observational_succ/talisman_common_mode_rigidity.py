"""Positive dual shadows, fixed-origin denominator rigidity, common-mode debt.

Finite rational shadows satisfy the same valuation tape under 3z-1 but
are not claimed to be positive integers or true diagonal infinite limits.
"""
from fractions import Fraction as F
from math import gcd
from observational_succ.talisman_adelic_convergence import (
    adelic_history, signed_rail_zappa, bipolar_word, vp, local_product,
)
from observational_succ.talisman_causal_machine import gamma_word, check_word, odd_arrow, nat_address


def shadow_screen(x,word,z):
    """Exact finite 2-adic and real compatibility, tested separately."""
    w=tuple(word);xs=check_word(x,w);G=gamma_word(w)
    z=F(z);p,q=z.numerator,z.denominator
    S=F(G["C"],G["H"]);Q=F(G["P"],G["H"])
    odd=q%2==1 and p%2!=0
    congruent=odd and (p+q*x)%(2*G["P"])==0
    positive=z>S
    return dict(origin=x,word=w,source=z,denominator=q,odd_2adic=odd,
                valuation_compatible=congruent,positive_through_end=positive,
                positive_compatible=congruent and positive,gamma=G,
                endpoint=(z-S)/Q,threshold=S,common=z+x,
                v2_common=None if z+x==0 else vp(z+x,2),
                required_depth=G["A"]+1,actual_target=xs[-1])


def shadow_trace(x,word,z,positive=False):
    """Actual rational minus-map replay under the prescribed native tape."""
    S=shadow_screen(x,word,z)
    if not S["valuation_compatible"]:raise ValueError("dual valuation cylinder mismatch")
    if positive and not S["positive_through_end"]:raise ValueError("dual positivity threshold")
    z=F(z);zs=[z];xs=check_word(x,word);Q=F(1);carry=F(0);rows=[]
    common=z+x;u=z
    for i,a in enumerate(S["word"]):
        raw=3*u-1
        assert raw and vp(raw,2)==a
        v=raw/(2**a);carry+=Q/3;Q*=F(2**a,3)
        assert Q*(v+xs[i+1])==common and Q*v==z-carry
        assert v.numerator%2!=0 and v.denominator%2==1
        if positive:assert u>0 and v>0
        rows.append(dict(mark=nat_address((52,i)),clock=i,letter=a,
                         plus_source=xs[i],plus_target=xs[i+1],minus_source=u,minus_target=v,
                         signed_raw=raw,scale=Q,partial_real_carry=carry,
                         common=common,minus_local=local_product(v),
                         sum_local=local_product(v+xs[i+1])))
        zs.append(v);u=v
    assert u==S["endpoint"]
    return dict(screen=S,plus_states=xs,shadow_states=tuple(zs),rows=tuple(rows))


def lattice_shadow(x,word,k,q):
    """All positive reduced rational dual shadows have this lattice form."""
    if any(type(v) is not int for v in (k,q)) or k<1 or q<1 or q%2==0 or gcd(k,q)!=1:
        raise ValueError("positive k, odd q, coprime lattice")
    G=gamma_word(word);y=check_word(x,word)[-1];P,H=G["P"],G["H"]
    if 2*H*k<=q*y:raise ValueError("terminal not positive")
    z=F(2*P*k-q*x,q);assert z.denominator==q and z>0
    T=shadow_trace(x,word,z,True)
    assert T["shadow_states"][-1]==F(2*H*k-q*y,q)
    assert q*(x+z)==2*P*k
    local=local_product(z+x);price=q*(z+x)*local["norm2"]
    assert price==F(k,2**vp(k,2)) and price>=1
    return dict(k=k,q=q,source=z,target=T["shadow_states"][-1],trace=T,
                common_local=local,diagonal_product_price=price)


def terminal_anchor(x,word,t=1):
    """Reverse rational shadow anchored at a nonzero odd integer terminal t."""
    if type(t) is not int or t%2==0:raise ValueError("odd integer terminal")
    G=gamma_word(word);P,H,C=G["P"],G["H"],G["C"];y=check_word(x,word)[-1]
    z=F(C+P*t,H);T=shadow_trace(x,word,z,t>0);q=z.denominator
    assert T["shadow_states"][-1]==t and q==H//gcd(H,y+t)
    K=F((z+x)*q,2*P);assert K.denominator==1
    if t>0:assert K>0 and gcd(int(K),q)==1 and q*(z+x)>=2*P
    if t==3 and G["n"]>0:assert q==H
    return dict(anchor=t,source=z,denominator=q,k=int(K),source_plus=z+x,
                source_local=local_product(z),common_local=local_product(z+x),
                trace=T)


def bounded_shadow(x,word,B,unit=True):
    """Closest positive k=1 shadow to finite real threshold, q odd or coprime6.
    A returned 'no_k1' says no such denominator in this slice, not no shadow.
    """
    B=F(B);G=gamma_word(word);P,H,C=G["P"],G["H"],G["C"];y=check_word(x,word)[-1]
    S=F(C,H);W=x+S;U=F(2*H,y)
    q=(U.numerator+U.denominator-1)//U.denominator-1
    while q>0 and (q%2==0 or unit and gcd(q,3)!=1):q-=1
    lower=F(2*P,x+B) if x+B>0 else None
    if q<1 or B<=S or lower is None or q<lower:
        return dict(status="no_k1",origin=x,word=tuple(word),cap=B,upper_q=U,lower_q=lower)
    L=lattice_shadow(x,word,1,q);error=L["source"]-S
    assert 0<error<=B-S and 0<U-q<=(4 if unit else 2)
    assert error==W*(U-q)/q
    if U>=8:assert error<=4*W*W/P
    return dict(status="compatible",origin=x,word=tuple(word),cap=B,upper_q=U,lower_q=lower,
                unit_denominator=unit,source=L["source"],denominator=q,error=error,
                terminal=L["target"],lattice=L,real_next_positive=L["target"]>F(1,3))


def rational_lock(x,word,z):
    """First actual valuation mismatch and prefix budget for positive z."""
    z=F(z);S=shadow_screen(x,word,z);depth=S["v2_common"]
    A=0;horizon=0
    if S["odd_2adic"]:
        for a in S["word"]:
            A+=a
            if depth is not None and depth<A+1:break
            horizon+=1
    q=z.denominator
    if z>0 and horizon:
        g=gamma_word(S["word"][:horizon]);assert q*(x+z)>=2*g["P"]
    return dict(screen=S,matched=horizon,first_mismatch=None if horizon==len(S["word"]) else horizon,
                denominator=q,depth=depth)


def common_mode_history(x,n):
    """Finite exact primitive shadow denominator prices and anchor traces."""
    A=adelic_history(x,n);rows=[];previous=(F(-1),F(1));prior_Q=F(1);prior_S=F(0)
    for i,r in enumerate(A["rows"]):
        f=r["source_fiber"];P,H,C=f["P"],f["H"],f["C"];Q=F(P,H);y=r["parent"]["parent"]["target"]
        S=F(C,H);W=x+S;assert S-prior_S==prior_Q/3
        data=[]
        for sig,j in ((-1,0),(1,1)):
            z=S+sig*Q;rail=z+x
            q=z.denominator;d=H//gcd(H,y+sig)
            assert q==d and rail==r["new_rails"][j]["value"]
            if y+sig:
                L=local_product(rail);u=L["primitive"];b=L["v2"]
                assert q>=F(2**(i+1),x+1)
                assert q*rail==2**b*3**max(L["v3"],0)*u
                weight=F(1,q)
            else:
                assert rail==0 and z==-x and q==1
                L=local_product(rail);weight=F(0)
            delta=z-previous[j]
            assert delta==r["signed_increments"][j]["value"]
            data.append(dict(sign=sig,shadow_source=z,common=rail,denominator=q,
                             denominator_depth=vp(q,3),primitive=L["primitive"],zero=rail==0,
                             inverse_denominator=weight,increment=delta))
        assert max(z["denominator"] for z in data)==H
        assert data[1]["shadow_source"]>=previous[1]
        assert data[1]["shadow_source"]-data[0]["shadow_source"]==2*Q
        t3=S+3*Q;assert t3.denominator==H
        comp=(2*P-f["source_residue"],2*H-f["target_residue"])
        assert comp[0]+x==2*P*(f["rank"]+1) and comp[1]+y==2*H*(f["rank"]+1)
        assert comp[0]>0 and comp[1]>0
        rows.append(dict(mark=nat_address((53,i)),parent=r,clock=i+1,actual_target=y,Q=Q,S=S,W=W,
                         shadows=tuple(data),terminal3_shadow=t3,integer_companion=comp,
                         canonical_source_exhausted=f["rank"]==0))
        previous=tuple(z["shadow_source"] for z in data);prior_Q=Q;prior_S=S
    w=A["fibers"]["tower"]["gamma"]["word"]
    anchors=tuple(terminal_anchor(x,w,t) for t in (-1,1,3))
    B=bounded_shadow(x,w,rows[-1]["S"]+1)
    comp=lattice_shadow(x,w,A["fibers"]["rows"][-1]["rank"]+1,1)
    assert (comp["source"],comp["target"])==rows[-1]["integer_companion"]
    return dict(native=A,origin=x,rows=tuple(rows),anchors=anchors,integer_companion=comp,
                bounded=B,distinct_length=A["distinct_length"])


def denominator_zappa(A,M):
    """Marked reciprocal shadow-denominator spectrum, raw source/target.
    Zero rail = zero weight. All prior PP/RZ and original pairs retained.
    """
    Z=signed_rail_zappa(A["native"],M);rows=A["rows"];out=[]
    origin=A["origin"]
    weights=((F(0) if origin==1 else F(1),F(1)),)+tuple(
        tuple(z["inverse_denominator"] for z in r["shadows"]) for r in rows)
    index={m:i for i,m in enumerate(Z["native"]["native"]["native"]["native"]["marks"])}
    labels=((0,0),(0,1),(1,0),(1,1))
    L={s:{k:[[F(0)]*3 for _ in labels] for k in ("before","after","frozen","transport","motion",
        "absolute","absolute_motion","excluded","within","cross","coarse","roof_debt")} for s in (0,1,2)}
    for z in Z["events"]:
        p=z["parent"]["parent"]["parent"];pair=p["pair"];i,j=(index[m] for m in pair["marks"])
        h=p["raw_lag"];g=p["block_lag"]
        old=tuple(weights[i][a]*weights[j][b] for a,b in labels)
        new=tuple(weights[i+1][a]*weights[j+1][b] for a,b in labels)
        out.append(dict(parent=z,before_weight=old,after_weight=new))
        for l,(u,v) in enumerate(zip(old,new)):
            for s,B in L.items():
                d=abs(h)**s
                for k,J in enumerate(pair["current"]):
                    bef=u*pair["old"][k]/d;aft=v*pair["new"][k]/d
                    f=u*J/d;t=(v-u)*pair["new"][k]/d
                    assert aft-bef==f+t
                    B["before"][l][k]+=bef;B["after"][l][k]+=aft;B["frozen"][l][k]+=f
                    B["transport"][l][k]+=t;B["motion"][l][k]+=f+t
                    B["absolute"][l][k]+=abs(f);B["absolute_motion"][l][k]+=abs(f+t)
                    B[p["kind"]][l][k]+=f
                    if pair["excluded"]:B["excluded"][l][k]+=f
                    if g:
                        c=u*J/abs(g)**s;B["coarse"][l][k]+=c;B["roof_debt"][l][k]+=f-c
    old_cap=tuple(sum(w[a] for w in weights[:-1]) for a in (0,1))
    new_cap=tuple(sum(w[a] for w in weights[1:]) for a in (0,1))
    assert all(v<=2*(origin+1) for v in old_cap+new_cap)
    for s,B in L.items():
        for l,(a,b) in enumerate(labels):
            for k in range(3):
                assert B["motion"][l][k]==B["after"][l][k]-B["before"][l][k]==B["frozen"][l][k]+B["transport"][l][k]
                assert B["frozen"][l][k]==B["within"][l][k]+B["cross"][l][k]==B["within"][l][k]+B["coarse"][l][k]+B["roof_debt"][l][k]
                assert B["absolute"][l][k]<=old_cap[a]*old_cap[b]
                assert B["absolute_motion"][l][k]<=old_cap[a]*old_cap[b]+new_cap[a]*new_cap[b]
    return dict(native=Z,weights=weights,events=tuple(out),spectra=L,old_cap=old_cap,new_cap=new_cap)

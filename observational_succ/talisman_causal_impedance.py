"""Fixed-origin source-cylinder exhaustion and native response impedance.

All quantities exact, all inherited path/pair marks retained. Finite language
completeness is not positive-integer infinite path surjectivity or universality.
"""
from fractions import Fraction as F
from math import prod
from collections import defaultdict
from observational_succ.talisman_causal_machine import (
    gamma_word, cylinder, check_word, machine, block_zappa, odd_arrow,
    nat_address, alias, v2,
)


def cylinder_tower(word, origin=None):
    """Nested source cylinders and their mixed radix digits, no future oracle."""
    w=tuple(word);G=gamma_word(w)
    if origin is not None:
        odd_arrow(origin)
        check_word(origin,w)
    P=H=1;C=0;r=1;rows=[]
    for i,a in enumerate(w):
        P0=P;r0=r
        C=3*C+P;P*=2**a;H*=3
        r=(P-C)*pow(H,-1,2*P)%(2*P)
        d,rem=divmod(r-r0,2*P0)
        assert rem==0 and 0<=d<2**a
        row=dict(mark=nat_address((43,i)),clock=i+1,letter=a,
                 P=P,H=H,C=C,residue=r,modulus=2*P,
                 digit=d,previous_residue=r0,previous_modulus=2*P0)
        if origin is not None:
            q,q0=(origin-r)//(2*P),(origin-r0)//(2*P0)
            assert q==origin//(2*P) and q0==d+2**a*q
            assert origin==r+2*P*q and q>=0
            row.update(quotient=q,previous_quotient=q0)
        rows.append(row)
    assert (r,2*P)==tuple(cylinder(G)[k] for k in ("residue","modulus"))
    if origin is not None:
        assert r<=origin
        assert (r==origin)==(2*P>origin)
    return dict(gamma=G,origin=origin,rows=tuple(rows),residue=r,modulus=2*P,
                exhausted=None if origin is None else r==origin)


def noninteger_language(n):
    """Aperiodic bounded-alphabet path with strictly growing canonical source.
    At powers of two choose from {3,4}, otherwise {1,2}, excluding the
    canonical source's actual next letter. Every prefix is realized; the
    indefinite policy has no positive origin and is not eventually periodic.
    """
    if type(n) is not int or n<0:raise ValueError("nonnegative length")
    r=1;w=[];witness=[]
    for i in range(n):
        y=check_word(r,w)[-1];a,_=odd_arrow(y)
        clock=i+1; alphabet=(3,4) if clock & (clock-1)==0 else (1,2)
        b=next(z for z in alphabet if z!=a)
        w.append(b);G=gamma_word(w);R=cylinder(G)
        assert R["residue"]>r
        witness.append(dict(mark=nat_address((44,i)),rejected_origin=r,
                            actual_next=a,alphabet=alphabet,chosen=b,new_origin=R["residue"]))
        r=R["residue"]
    T=cylinder_tower(w);assert T["residue"]==r
    return dict(tower=T,witness=tuple(witness))


def rank_envelope(xs):
    """Sharp rank telescopes for a nonempty distinct window of live sources."""
    xs=tuple(xs)
    if not xs or any(type(x) is not int or x<3 or x%2==0 for x in xs) or len(set(xs))!=len(xs):
        raise ValueError("distinct positive odd sources >=3 required")
    m=len(xs);L=(min(xs)-1)//2
    rank=tuple(sorted(xs));assert all(x>=2*(L+j)+1 for j,x in enumerate(rank))
    gain=prod((1+F(1,3*x) for x in xs),start=F(1))
    telescope=prod((F(x+1,x-1) for x in xs),start=F(1))
    upper=F(L+m,L)
    square=sum((F(1,9*x*x) for x in xs),F(0))
    square_cap=(F(1,L)-F(1,L+m))/36
    area=sum(x-1 for x in xs);area_floor=m*(2*L+m-1)
    assert gain**6<telescope<=upper
    assert square<square_cap and area>=area_floor
    return dict(turns=m,L=L,rank=rank,gain=gain,gain6_upper=upper,
                telescope=telescope,response_square=square,square_cap=square_cap,
                area=area,area_floor=area_floor)


def adelic_rank(xs):
    """Distinct native window: after the first state, gcd(x,6)=1.
    Rank the two actual ternary sign rails separately, step six.
    """
    xs=tuple(xs);R=rank_envelope(xs)
    if any(x%3==0 for x in xs[1:]):raise ValueError("not a native ternary rank window")
    single=xs[0] if xs[0]%3==0 else None
    g0=1+F(1,3*single) if single is not None else F(1)
    cap=g0**18;square=F(1,9*single**2) if single is not None else F(0)
    area_floor=single-1 if single is not None else 0
    rails={}
    for sign in (-1,1):
        ys=tuple(sorted(x for x in xs if x%6==sign%6));m=len(ys)
        if not m:rails[sign]=dict(count=0,base=None,cap=F(1),square_cap=F(0),area_floor=0,rank=());continue
        b=ys[0];assert b>=5 and all(y>=b+6*j for j,y in enumerate(ys))
        U=1+F(6*m,b-3);S=(F(1,b-3)-F(1,b-3+6*m))/54
        assert prod((1+F(1,3*y) for y in ys),start=F(1))**18<prod((F(y+3,y-3) for y in ys),start=F(1))<=U
        assert sum((F(1,9*y*y) for y in ys),F(0))<S
        area=m*(b-1)+3*m*(m-1)
        rails[sign]=dict(count=m,base=b,cap=U,square_cap=S,area_floor=area,rank=ys)
        cap*=U;square+=S;area_floor+=area
    assert R["gain"]**18<=cap and R["response_square"]<=square and R["area"]>=area_floor
    assert cap<=g0**18*(1+3*len(xs))**2
    return dict(turns=len(xs),initial_exception=single,initial_factor=g0,rails=rails,
                gain18_upper=cap,square_cap=square,area_floor=area_floor,rank=R)


def response_history(x,n):
    """Exact source-normalized affine response and bipolar PP identity."""
    T=machine(x,n);B=T["source"];E=B["edges"];G=T["gamma"]
    tower=cylinder_tower(G["word"],x)
    gain=F(1);drive=F(0);P=H=1;X=x;raw_square=F(0);active_square=F(0)
    rows=[]
    for i,e in enumerate(E):
        y=e["target"]["x"];a=e["letter"]
        eta=F(1,3*X);gain*=1+eta
        drive+=F(P,3*H);P*=2**a;H*=3
        assert gain==F(P*y,H*x) and F(P*y,H)==x+drive
        raw_square+=eta*eta;active_square+=eta*eta if e["live"] else 0
        rows.append(dict(mark=nat_address((45,i)),parent_mark=e["mark"],clock=i,
                         source=X,target=y,letter=a,response=eta,
                         impedance=3*X,active_response=eta if e["live"] else F(0),
                         gain=gain,normalized_drive=drive,raw_square=raw_square,
                         active_square=active_square,source_digit=tower["rows"][i]))
        X=y
    S=B["live_summary"];bridge=None
    if S is not None:
        q=S["turns"];g=rows[q-1]["gain"];v0,vN=S["stripped_product"]
        R=sum(S["recharge"]);z2=1/(g*g)
        assert z2==F(3**(2*q),2**R)*v0/vN
        bridge=dict(turns=q,recharge=R,stripped=(v0,vN),gain=g,impedance_squared=z2,
                    signed_primitive_ratio=T["primitive_ratio"],loss=T["loss"])
    live=tuple(e["source"]["x"] for e in E if e["live"])
    all_sources=tuple(e["source"]["x"] for e in E)
    first={};repeat=None
    for i,state in enumerate(B["states"]):
        v=state["x"]
        if v in first:
            repeat=(first[v],i,v);break
        first[v]=i
    # Live edges are the prefix strictly before merger, not raw steady.
    bounds=None
    if live and len(set(live))==len(live):
        bounds=rank_envelope(live);q=len(live);r=rows[q-1];a=sum(G["word"][:q])
        assert r["gain"]==bounds["gain"] and 8*sum(B["primitive"])>=bounds["area_floor"]
        assert r["target"]**6*2**(6*a)*bounds["L"] <= x**6*3**(6*q)*(bounds["L"]+q)
        ad=adelic_rank(live);assert 8*sum(B["primitive"])>=ad["area_floor"]
        bounds.update(adelic=ad,dyadic=a,target=r["target"],primitive_floor=F(max(bounds["area_floor"],ad["area_floor"]),8),
                      descent_certificate=2**(6*a)*bounds["L"]>=3**(6*q)*(bounds["L"]+q))
        if bounds["descent_certificate"]:assert r["target"]<x
    return dict(source=T,tower=tower,rows=tuple(rows),gain=gain,impedance=1/gain,
                normalized_drive=drive,raw_square=raw_square,active_square=active_square,
                pp_bridge=bridge,rank=bounds,repeat=repeat,merger=T["merger"],
                raw_sources=all_sources)


def response_zappa(R,M):
    """Raw response-weighted J*0 current with endpoint transport debt.

    Weights are 1/(3*x) on raw source and target; active-stop lanes are
    retained in R separately. No finite residue report identifies x.
    """
    Z=block_zappa(R["source"],M);rows=R["rows"];out=[];n=len(rows)
    lanes={s:{k:[F(0)]*3 for k in ("frozen","transport","motion","before","after",
                                     "excluded","within","cross","coarse","roof_debt","absolute","absolute_motion")}
           for s in (0,1,2)}
    index={m:i for i,m in enumerate(Z["native"]["marks"])}
    for p in Z["events"]:
        pair=p["pair"];i,j=(index[m] for m in pair["marks"])
        h=p["raw_lag"];g=p["block_lag"];kind=p["kind"]
        u=rows[i]["response"]*rows[j]["response"]
        v=F(1,9*rows[i]["target"]*rows[j]["target"])
        frozen=tuple(u*d for d in pair["current"])
        transport=tuple((v-u)*k for k in pair["new"])
        motion=tuple(a+b for a,b in zip(frozen,transport))
        before=tuple(u*k for k in pair["old"]);after=tuple(v*k for k in pair["new"])
        assert motion==tuple(b-a for a,b in zip(before,after))
        out.append(dict(parent=p,source_weight=u,target_weight=v,frozen=frozen,
                        transport=transport,motion=motion,before=before,after=after))
        for s,L in lanes.items():
            d=abs(h)**s
            for l,k in enumerate(frozen):
                z=k/d;L["frozen"][l]+=z;L["transport"][l]+=transport[l]/d
                L["motion"][l]+=motion[l]/d;L["absolute"][l]+=abs(z)
                L["absolute_motion"][l]+=abs(motion[l])/d
                L["before"][l]+=before[l]/d;L["after"][l]+=after[l]/d
                L[kind][l]+=z
                if pair["excluded"]:L["excluded"][l]+=z
                if g:
                    c=k/abs(g)**s;L["coarse"][l]+=c;L["roof_debt"][l]+=z-c
    for s,L in lanes.items():
        for l in range(3):
            assert L["frozen"][l]+L["transport"][l]==L["motion"][l]==L["after"][l]-L["before"][l]
            assert L["within"][l]+L["cross"][l]==L["frozen"][l]==L["within"][l]+L["coarse"][l]+L["roof_debt"][l]
    source_cap=4*R["raw_square"]
    target_cap=4*sum((F(1,9*r["target"]**2) for r in rows),F(0))
    assert all(x<=source_cap for x in lanes[2]["absolute"])
    assert all(x<=source_cap+target_cap for x in lanes[2]["absolute_motion"])
    rank_cap=None
    xs=R["raw_sources"];ys=tuple(r["target"] for r in rows)
    if len(set(xs))==n and min(xs)>=3:
        rank_cap=4*rank_envelope(xs)["square_cap"]
        assert source_cap<rank_cap
    return dict(native=Z,events=tuple(out),spectra=lanes,source_cap=source_cap,
                target_cap=target_cap,rank_cap=rank_cap)


def gamma_pressure(R,epsilon):
    """Exact fixed-origin scale census on the distinct live prefix.
    Conditional finite certificate, not a conjectural future valuation.
    """
    epsilon=F(epsilon)
    if epsilon<=0 or R["rank"] is None:raise ValueError("positive threshold and rank window required")
    B=R["rank"];m=B["turns"];x=R["rows"][0]["source"]
    q=F(1);scales=[];hits=[];cum=F(0)
    for i,r in enumerate(R["rows"][:m]):
        scales.append(q);cum+=q
        if q>=epsilon:hits.append(i)
        q*=F(2**r["letter"],3)
    assert cum==3*R["rows"][m-1]["normalized_drive"]
    assert (1+cum/(3*x))**6<B["gain6_upper"]
    assert (1+len(hits)*epsilon/(3*x))**6<=B["gain6_upper"]
    cap=B["adelic"]["gain18_upper"]
    assert (1+cum/(3*x))**18<=cap
    assert (1+len(hits)*epsilon/(3*x))**18<=cap
    return dict(turns=m,origin=x,epsilon=epsilon,scales=tuple(scales),hits=tuple(hits),
                mass=cum,count=len(hits),density=F(len(hits),m),gain6_upper=B["gain6_upper"],gain18_upper=cap)


def cycle_rank_screen(turns,dyadic,min_source):
    """Necessary arithmetic condition on a nontrivial odd cycle candidate."""
    if any(type(z) is not int for z in (turns,dyadic,min_source)) or turns<1 or dyadic<turns or min_source<3 or min_source%2==0:
        raise ValueError("positive clocks, odd live minimum")
    H=3**turns;P=2**dyadic;L=(min_source-1)//2
    return dict(turns=turns,dyadic=dyadic,min_source=min_source,
                necessary=P>H and P**6*L<H**6*(L+turns),
                max_L=None if P<=H else F(H**6*turns,P**6-H**6))

"""Exact ternary denominator capacity, inverse integer suffix and primitive price.

All raw clocks retained, including 1. Capacity is group order, NOT entropy,
an externally purchased resource, or a proof of Collatz convergence.
"""
from fractions import Fraction as F
from math import gcd
from observational_succ.talisman_common_mode_rigidity import (
    common_mode_history, denominator_zappa, bounded_shadow, vp,
)
from observational_succ.talisman_causal_machine import (
    gamma_word, check_word, odd_arrow, nat_address,
)
from observational_succ.talisman_primitive_compensation import rail_state, edge


def reverse_capacity(word, terminal):
    """Reverse exact minus arrow; first noninteger causes irreversible 3-depth."""
    G=gamma_word(word);w=G["word"]
    if type(terminal) is not int or terminal%2==0:raise ValueError("odd terminal")
    z=F(terminal);rows=[];credit=0;broken=False
    for j,a in enumerate(reversed(w)):
        u=(2**a*z+1)/3
        q0,q=z.denominator,u.denominator
        if q0!=1:
            assert q==3*q0 and broken
        elif q==1:
            assert not broken;credit+=1
        else:
            assert q==3 and not broken;broken=True
        assert u.numerator%2 and u.denominator%2
        rows.append(dict(mark=nat_address((54,j)),reverse_clock=j+1,forward_clock=len(w)-j-1,
                         letter=a,terminal=z,source=u,denominator=q,integer=q==1))
        z=u
    assert z==F(G["C"]+G["P"]*terminal,G["H"])
    assert z.denominator==3**(len(w)-credit)
    return dict(gamma=G,terminal=terminal,source=z,integer_suffix=credit,
                first_fraction=None if not broken else credit+1,
                denominator=z.denominator,rows=tuple(rows))


def capacity_trace(x,n):
    """Clockwise absolute primitive price and exact cyclic-module extension.

    Uses one paid lookahead for the last two-clock primitive maximum.
    No Riemann-Zappa pairs constructed in this lightweight exact trace.
    """
    if type(n) is not int or n<1:raise ValueError("positive length")
    odd_arrow(x);y=x;P=H=1;C=0;w=[];rows=[];taken=set();distinct=True
    for i in range(n+1):
        a,z=odd_arrow(y);old=rail_state(y);target=rail_state(z)
        pi=max(old["primitive_max"],target["primitive_max"])
        assert pi>0 and F(y-1,8)<=pi<=F(3*(y+1),4)
        Q=F(P,H);W=Q*y;assert W==x+F(C,H)
        data=[]
        for sig in (-1,1):
            rail=y+sig;N=P*rail;res=N%H;d=H//gcd(H,N)
            credit=vp(H//d,3);depth=i-credit
            assert d==3**depth and d==F(N,H).denominator
            weight=F(pi,d) if rail else F(0)
            if rail:
                assert d>=F(H,rail) and d>=F(2**i,x+1)
                assert weight<=F(3,4)*(x+1)**2*F(3,4)**i
                split=old["minus" if sig==-1 else "plus"]
                assert split and N//gcd(H,N)==2**(vp(P,2)+split[0])*3**max(split[1]-i,0)*split[2]
            else:assert d==1 and credit==i and weight==0
            data.append(dict(sign=sig,rail=rail,numerator=N,residue=res,denominator=d,
                             depth=depth,credit=credit,zero=not rail,primitive_ratio=weight,
                             primitive=old["minus" if sig==-1 else "plus"]))
        D=[r["denominator"] for r in data];credits=[r["credit"] for r in data]
        assert max(D)==H and min(credits)==0
        assert D[0]*D[1]==H**2//3**sum(credits)
        assert (data[1]["residue"]-data[0]["residue"])%H==2*P%H
        # Full pole exists and is nonzero, even at raw 1. At n=0 H=1.
        live=[r for r in data if not r["zero"]]
        full=F(pi,H);assert full==min(r["primitive_ratio"] for r in live)
        assert full<=F(3,4)*(x+1)*F(1,2)**i
        joint=data[0]["primitive_ratio"]*data[1]["primitive_ratio"]
        assert joint<=F(9,16)*(x+1)**3*F(3,8)**i
        normalized=P*full;assert normalized==Q*pi
        if distinct:
            assert W<2**40*x # only distinct sources so far (end clock may repeat)
            if y>=3:assert F(x,12)<=normalized<=W
        previous=rows[-1] if i else None;transition=None
        if previous:
            alpha=w[-1];p0=previous["P"]
            carries=(4-2**alpha,2**alpha-2);extensions=[]
            for r,r0,c in zip(data,previous["rails"],carries):
                assert r["numerator"]==3*r0["numerator"]+p0*c
                assert r["residue"]==(3*r0["residue"]+p0*c)%H
                trit=r["residue"]%3
                assert trit==p0*c%3
                change=r["depth"]-r0["depth"]
                assert change==1+r0["credit"]-r["credit"]
                extensions.append(dict(sign=r["sign"],carry=c,signed_numerator_carry=p0*c,
                    old_residue=r0["residue"],new_residue=r["residue"],quotient_trit=trit,
                    denominator_depth_change=change,credit_change=r["credit"]-r0["credit"]))
            assert sum(e["quotient_trit"]!=0 for e in extensions)==1
            assert extensions[0]["quotient_trit"]!=0 if alpha%2 else extensions[1]["quotient_trit"]!=0
            transition=dict(letter=alpha,parent_modulus=H//3,modulus=H,kernel_size=3,
                            extensions=tuple(extensions),capacity_growth=3,independent_trit=False)
        rows.append(dict(mark=nat_address((55,i)),origin=x,clock=i,state=y,P=P,H=H,C=C,Q=Q,W=W,
                         source_rail_state=old,lookahead=target,next_letter=a,primitive_max=pi,
                         admittance=F(1,pi),rails=tuple(data),capacity=H,
                         full_pole_ratio=full,normalized_full_pole=normalized,joint_ratio=joint,
                         transition=transition,source_distinct_prefix=distinct))
        if i==n:break
        if y in taken:distinct=False
        taken.add(y)
        w.append(a);C=3*C+P;P*=2**a;H*=3;y=z
    # Verify actual word and the full inverse-suffix debt at final cut.
    assert check_word(x,w)==tuple(r["state"] for r in rows)
    reverse=tuple(reverse_capacity(w,t) for t in (-1,1,3))
    assert tuple(a["denominator"] for a in reverse[:2])==tuple(r["denominator"] for r in rows[-1]["rails"])
    assert tuple(a["integer_suffix"] for a in reverse[:2])==tuple(r["credit"] for r in rows[-1]["rails"])
    assert reverse[2]["denominator"]==H
    weights=tuple(tuple(r["primitive_ratio"] for r in row["rails"]) for row in rows)
    sums=tuple(sum((r[j] for r in weights),F(0)) for j in (0,1))
    assert all(s<=3*(x+1)**2 for s in sums)
    return dict(origin=x,word=tuple(w),rows=tuple(rows),reverse=reverse,weights=weights,sums=sums)


def bounded_relative_price(trace,B):
    """Finite capped positive diagonal lattice: upper bound on pi / q.
    The bound is needed for every admissible shadow, not a claim a shadow exists.
    """
    x=trace["origin"];B=F(B)
    if B<=0:raise ValueError("positive cap")
    r=trace["rows"][-1];P,i,pi=r["P"],r["clock"],r["primitive_max"]
    cap=F(pi)*(x+B)/(2*P)
    uniform=F(3,8)*(x+1)*(x+B)*F(3,4)**i
    assert cap<=uniform
    L=bounded_shadow(x,trace["word"],B)
    if L["status"]=="compatible":
        assert F(pi,L["denominator"])<=cap
    return dict(cap=B,clock=i,denominator_lower=2*P/(x+B),primitive_ratio_cap=cap,
                uniform_ratio_cap=uniform,lattice_slice=L)


def denominator_capacity_history(x,n):
    """Retain every prior Gamma, native primitive, Ping-Pong and shadow record."""
    T=capacity_trace(x,n);A=common_mode_history(x,n)
    for r,b in zip(T["rows"][1:],A["rows"]):
        assert r["state"]==b["actual_target"] and r["Q"]==b["Q"] and r["W"]==b["W"]
        assert tuple(q["denominator"] for q in r["rails"])==tuple(q["denominator"] for q in b["shadows"])
    for r,b in zip(T["rows"],A["native"]["native"]["rows"]):
        assert r["primitive_max"]==b["primitive"]
    lookahead=edge(T["rows"][-1]["state"],n)
    assert lookahead["pair_max"]==T["rows"][-1]["primitive_max"]
    return dict(native=A,trace=T,lookahead=lookahead,origin=x)


def denominator_collision(r,a,s,b):
    """Exact additive residue equality in Q/Z; separately mask zero rails."""
    if r["origin"]!=s["origin"]:raise ValueError("one fixed origin")
    u,v=r["rails"][a],s["rails"][b]
    if u["zero"] or v["zero"]:return False
    same=u["residue"]*s["H"]==v["residue"]*r["H"]
    if same:
        assert u["denominator"]==v["denominator"]
        assert 2**max(r["clock"],s["clock"])<=(r["origin"]+1)*u["denominator"]
        if r["clock"]!=s["clock"]:
            assert not(u["denominator"]==r["H"] and v["denominator"]==s["H"])
    return same


def capacity_zappa(T,M):
    """RZ on the primitive-relative price pi/d, with all earlier pair marks."""
    A=T["native"];Z=denominator_zappa(A,M);weights=T["trace"]["weights"]
    index={m:i for i,m in enumerate(Z["native"]["native"]["native"]["native"]["native"]["marks"])}
    labels=((0,0),(0,1),(1,0),(1,1));events=[]
    keys=("before","after","frozen","transport","motion","absolute","absolute_motion",
          "excluded","within","cross","coarse","roof_debt")
    L={s:{k:[[F(0)]*3 for _ in labels] for k in keys} for s in (0,1,2)}
    screened={s:{k:[[F(0)]*3 for _ in labels] for k in
        ("before","after","motion","removed_before","removed_after","removed_motion")} for s in (0,1,2)}
    rows=T["trace"]["rows"]
    for z in Z["events"]:
        p=z["parent"]["parent"]["parent"]["parent"];pair=p["pair"]
        i,j=(index[m] for m in pair["marks"]);h=p["raw_lag"];g=p["block_lag"]
        old=tuple(weights[i][a]*weights[j][b] for a,b in labels)
        new=tuple(weights[i+1][a]*weights[j+1][b] for a,b in labels)
        K=tuple(denominator_collision(rows[i],a,rows[j],b) for a,b in labels)
        K1=tuple(denominator_collision(rows[i+1],a,rows[j+1],b) for a,b in labels)
        events.append(dict(parent=z,before_weight=old,after_weight=new,
                           denominator_collision=K,next_denominator_collision=K1))
        for l,(u,v) in enumerate(zip(old,new)):
            for s,B in L.items():
                d=abs(h)**s
                for k,J in enumerate(pair["current"]):
                    bef=u*pair["old"][k]/d;aft=v*pair["new"][k]/d
                    fr=u*J/d;tr=(v-u)*pair["new"][k]/d;mo=fr+tr
                    assert aft-bef==mo
                    for key,val in zip(keys[:7],(bef,aft,fr,tr,mo,abs(fr),abs(mo))):B[key][l][k]+=val
                    B[p["kind"]][l][k]+=fr
                    if pair["excluded"]:B["excluded"][l][k]+=fr
                    if g:
                        co=u*J/abs(g)**s;B["coarse"][l][k]+=co;B["roof_debt"][l][k]+=fr-co
                    U=screened[s];f0=bef*K[l];f1=aft*K1[l]
                    for key,val in zip(("before","after","motion","removed_before","removed_after","removed_motion"),
                            (f0,f1,f1-f0,bef-f0,aft-f1,mo-(f1-f0))):U[key][l][k]+=val
    os=tuple(sum(w[a] for w in weights[:-1]) for a in (0,1))
    ns=tuple(sum(w[a] for w in weights[1:]) for a in (0,1))
    for s,B in L.items():
        for l,(a,b) in enumerate(labels):
            for k in range(3):
                assert B["motion"][l][k]==B["after"][l][k]-B["before"][l][k]==B["frozen"][l][k]+B["transport"][l][k]
                assert B["frozen"][l][k]==B["within"][l][k]+B["cross"][l][k]==B["within"][l][k]+B["coarse"][l][k]+B["roof_debt"][l][k]
                assert B["absolute"][l][k]<=os[a]*os[b]
                assert B["absolute_motion"][l][k]<=os[a]*os[b]+ns[a]*ns[b]
                U=screened[s]
                for key in ("before","after","motion"):
                    assert B[key][l][k]==U[key][l][k]+U["removed_"+key][l][k]
                assert U["motion"][l][k]==U["after"][l][k]-U["before"][l][k]
    return dict(native=Z,source=T,weights=weights,events=tuple(events),spectra=L,
                screened_spectra=screened,old_cap=os,new_cap=ns)

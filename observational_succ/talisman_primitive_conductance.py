"""Exact primitive regeneration toll and source-paid historical conductance.

Local extrema and paid-prefix extrema are integer optimization on an
authenticated cylinder, not a choice available to a fixed source.
No weighted charge bound is promoted to unweighted exhaustion.
"""
from fractions import Fraction as F
from math import gcd,prod
from observational_succ.talisman_ternary_dissipation import (
    dissipation_trace,dissipation_zappa,path_price,branch_weight)
from observational_succ.talisman_causal_adiabaticity import _native_rows
from observational_succ.talisman_causal_machine import (
    nat_address,odd_arrow,gamma_word,cylinder,check_word)
from observational_succ.talisman_adelic_convergence import vp
from observational_succ.talisman_retrograde_compensation import SIGNS

ONE=F(1)


def sharp_toll(h,r):
    """Sharp across both signs and all letters/output binary depths.

    Exponential-size exact integer: use on paid event depths, or
    callers explicitly requesting the materialized minimum.
    """
    if any(type(k) is not int or k<1 for k in (h,r)):raise ValueError("positive depths")
    b=2**(3**h);D=F(b+1,3**(h+1))
    assert D.denominator==1 and gcd(D.numerator,6)==1
    K=2*b*3**r
    return K-D.numerator


def resonance_form(eta,h,a,pp,r):
    """All locally admissible nonzero primitive regeneration arrows.

    r is the actual extra ternary depth beyond h+1, NOT the clock cap.
    Input old binary depth is forced by the nonhomogeneous exit.
    """
    if eta not in SIGNS or any(type(k) is not int or k<1 for k in (h,a,pp,r)):
        raise ValueError("positive resonance parameters and old sign")
    lam=1 if eta==1 else 2
    if a<=lam or vp(a-lam,3)!=h:raise ValueError("exact old-reserve resonance")
    sig=1 if a%2 else -1
    p=lam;delta=a+pp-p;K=2**delta*3**r
    n=1-3*eta+sig*2**a
    d=F(n,2**p*3**(h+1));assert d.denominator==1
    d=int(d);assert gcd(d,6)==1
    assert a>=lam+3**h and delta>=3**h+1 and K>=48
    assert F(abs(d),K)<=F(5,216)
    minimum=K-d;assert minimum>0 and gcd(minimum,6)==1
    sharp=sharp_toll(h,r)
    assert minimum>=sharp>=16*3**r-1>=47
    if delta==3**h+1:
        assert pp==1 and a==lam+3**h
        assert abs(d)==2**(3**h+1)*3**r-sharp
    else:assert F(211,216)*K>sharp
    if K==48:
        assert (h,r,pp)==(1,1,1) and a==lam+3 and d==(-1 if eta==1 else 1)
    else:assert K>=96
    return dict(old_sign=eta,new_sign=sig,old_p=p,old_h=h,letter=a,new_p=pp,
                new_h=h+1+r,extra_depth=r,delta=delta,toll_factor=K,
                signed_offset=d,minimum_primitive=minimum,minimum_depletion=minimum-1,
                lower_toll=max(F(sharp),F(211,216)*K),sharp_depth_toll=sharp,
                local_toll_infimum=F(K-d if d>0 else K),local_toll_infimum_attained=d>0)


def local_arrow(A,v):
    """Exact primitive output rank v; positive units modulo 6 only."""
    if type(v) is not int or v<1 or gcd(v,6)!=1:raise ValueError("positive primitive output")
    p,h,a,pp,hh=A["old_p"],A["old_h"],A["letter"],A["new_p"],A["new_h"]
    u=A["toll_factor"]*v-A["signed_offset"]
    x=2**p*3**h*u-A["old_sign"];y=2**pp*3**hh*v-A["new_sign"]
    assert gcd(u,6)==1 and x>=3 and y>=3
    assert odd_arrow(x)==(a,y)
    assert (vp(x+A["old_sign"],2),vp(x+A["old_sign"],3))==(p,h)
    assert (vp(y+A["new_sign"],2),vp(y+A["new_sign"],3))==(pp,hh)
    toll=F(u,v)
    assert toll>=A["lower_toll"] and u>=A["minimum_primitive"]
    assert u-v>=A["minimum_depletion"]>=46
    assert toll>=A["local_toll_infimum"]
    return dict(source=x,target=y,primitive_before=u,primitive_after=v,toll=toll,
                excess=u-A["minimum_primitive"])


def _ceil(a,b):
    return -(-a//b)


def chronological_minimum(word,A):
    """Least local primitive compatible with the full actual paid prefix.

    Minimize over origins in the exact prefix cylinder, NOT over a
    fixed already specified origin. Every selected output is realizable.
    """
    w=tuple(word);t=len(w);h=A["old_h"];r=A["extra_depth"]
    if t<=h:raise ValueError("uncapped old credit requires a longer paid prefix")
    G=gamma_word(w);P,H,C=G["P"],G["H"],G["C"];r0=cylinder(G)["residue"]
    y0=(H*r0+C)//P;assert y0>0 and y0%2
    f=2**A["old_p"]*3**h;coef=f*A["toll_factor"]
    offset=-f*A["signed_offset"]-A["old_sign"]
    lo=max(1,_ceil(y0-offset,coef));g=3**min(t,h+r);M=H//g
    diff=y0-offset
    if diff%g:raise ValueError("incompatible paid ternary base")
    residue=0
    if M==1:
        v=lo
        while gcd(v,6)!=1:v+=1
    else:
        residue=(diff//g)*pow(coef//g,-1,M)%M
        if residue%3==0:raise ValueError("primitive output forced divisible by 3")
        odd=residue if residue%2 else residue+M
        v=odd+2*M*_ceil(lo-odd,2*M)
    R=local_arrow(A,v);x=R["source"];assert x>=y0 and (x-y0)%(2*H)==0
    k=(x-y0)//(2*H);origin=r0+2*P*k
    assert check_word(origin,w)[-1]==x
    return dict(word=w,gamma=G,origin_residue=r0,rank=k,minimum_origin=origin,
                target_floor=y0,coefficient=coef,offset=offset,lower_output=lo,
                output_modulus=M,output_residue=residue,minimum_output=v,
                minimum_input=R["primitive_before"],minimum_arrow=R,
                compatible_toll_infimum=R["toll"] if A["signed_offset"]>0 else F(A["toll_factor"]),
                compatible_toll_infimum_attained=A["signed_offset"]>0)


def _moment_cap(M):
    """Group the AC shell harmonic majorant times bit length^2.
    Use CP's exact polynomial shell moment for logarithmic toll.
    """
    from observational_succ.talisman_primitive_curvature import shell_moment2
    return shell_moment2(M)


def _raw(T):
    C=T["native"];A=C["native"];rows=_native_rows(A["native"])
    CR=A["native"]["native"]["native"]["native"];word=CR["native"]["word"]
    events=[];idx={}
    for k,R in enumerate(CR["transitions"]):
        if not R["unlocked_clocks"] or rows[k+1]["state"]==1:continue
        old,new=rows[k],rows[k+1];eta,sig=R["old_sign"],R["new_sign"]
        z,w=old["state"]+eta,new["state"]+sig
        p,h=vp(z,2),vp(z,3);pp,hh=vp(w,2),vp(w,3);a=word[k]
        r=hh-h-1;assert h<k and r>=1 and len(R["unlocked_clocks"])==min(r,k-h)
        form=resonance_form(eta,h,a,pp,r);assert form["old_p"]==p and form["new_sign"]==sig
        u=z//(2**p*3**h);v=w//(2**pp*3**hh);arrow=local_arrow(form,v)
        assert (arrow["source"],arrow["target"],arrow["primitive_before"])==(old["state"],new["state"],u)
        opt=chronological_minimum(word[:k],form)
        assert u>=opt["minimum_input"]>=form["minimum_primitive"]
        assert arrow["toll"]>=opt["compatible_toll_infimum"]
        origin=rows[0]["state"];P=opt["gamma"]["P"]
        assert opt["minimum_origin"]<=origin and (origin-opt["minimum_origin"])%(2*P)==0
        fixed_rank=(origin-opt["minimum_origin"])//(2*P)
        saturated=origin<2*P
        if saturated:
            assert fixed_rank==0 and (u,v)==(opt["minimum_input"],opt["minimum_output"])
        K=form["toll_factor"];d=form["signed_offset"];toll=arrow["toll"]
        assert toll==K-F(d,v)
        # Exact physical-unit-free charge paired to every paid old clock.
        reg=T["reserve"][k];shares=[]
        for S in reg["shares"]:
            if not S["newly_unlocked"]:continue
            s,t=S["anchor"],k+1;m=t-s;xs=rows[s]["state"];cs=rows[s]["Q"]/3
            assert S["active"] and m>=1 and 2**(m+1)<=xs+1
            path=path_price(rows,word,s,t);o=path["odd_letters"]
            D=S["charge"];assert D==cs*F(3,2**(a+o))
            # Forward raw growth plus exact nonzero ternary suffix floor.
            assert new["state"]+sig>=2*3**m
            assert 2**a*new["state"]<=3*(F(3,2)**(m-1))*(xs+1)-2
            floor=cs*F(3)*(2*3**m-sig)/(2*3**m*(xs+1))
            if sig==-1:floor*=2 # final even letter leaves o<=m-1
            assert D>=floor>=cs*F(5,2)/(xs+1)
            assert D*toll==cs*F(3**(r+1))*F(2)**(pp-p-o)*(1-F(d,K*v))
            # The exact dyadic cost of a cancels against the toll.
            corrected=D*toll/cs
            assert corrected>=F(211,216)*3**(r+1)*F(2)**(pp-p-o)
            # Source-local log toll certificate: u<=old x+1<= (xs+1)^2.
            assert u<=rows[k]["state"]+1<=(xs+1)**2
            shares.append(dict(mark=nat_address((74,s,t)),native=S,anchor=s,landing=t,
                               age=m,odd_letters=o,anchor_charge=cs,charge=D,floor=floor,
                               conductance_corrected=corrected,paid_trits=len(R["unlocked_clocks"]),
                               toll_log_roof=2*xs.bit_length()))
        assert len(shares)==len(R["unlocked_clocks"])
        E=rows[k+1]["Q"]*(new["state"]+sig)/(rows[k]["Q"]*(old["state"]+eta))
        assert F(u,v)==K/E # from normalized signed affine rail factorization
        # E can equivalently be recovered by K/toll; all signed carry retained.
        # TR gate conditions and normalized charges are not stochastic draws.
        item=dict(mark=nat_address((73,k)),clock=k,landing=k+1,parent_mark=R["mark"],
                  parent_reserve=reg,form=form,arrow=arrow,chronological_minimum=opt,
                  uncapped_extra=r,paid_extra=len(shares),normalized_gain=E,
                  fixed_source_rank=fixed_rank,chronologically_saturated=saturated,
                  shares=tuple(shares),toll_charge=1-1/toll,
                  gamma_toll_charge=T["packets"][k]["charge"]*(1-1/toll))
        assert item["toll_charge"]>=F(46,47)
        idx[k+1]=item;events.append(item)
    links=[]
    for L in C["links"]:
        i,j=L["clocks"];U=L["primitive_gain"];source=idx[i];target=idx[j]
        a=source["arrow"];b=target["arrow"];toll=b["toll"]
        gross=F(b["primitive_before"],a["primitive_after"])
        assert U==F(b["primitive_after"],a["primitive_after"]) and gross==U*toll
        assert gross>=47*U
        inc=b["primitive_before"]-a["primitive_after"];lower=None
        if U>1:
            # Both endpoints odd primitive units. A strictly positive net
            # recharge must gain at least two integer primitive units.
            assert b["primitive_after"]>=a["primitive_after"]+2
            lower=46*a["primitive_after"]+94
            assert inc>=lower
        links.append(dict(mark=nat_address((75,i,j)),native=L["mark"],clocks=(i,j),
                          gross=gross,net=U,toll=toll,positive_gross=max(ONE,gross),
                          net_recharge=U>1,gross_increment=inc,positive_net_minimum_increment=lower,
                          gross_charge=max(F(0),1-1/gross),
                          target_regeneration=target["mark"]))
    # Weighted historical log toll bound on old distinct anchors.
    last=T["distinct_anchor_end"];per={}
    for E in events:
        for S in E["shares"]:
            s=S["anchor"]
            if s<=last:
                a=per.setdefault(s,[F(0),F(0)])
                a[0]+=S["charge"];a[1]+=S["charge"]*S["toll_log_roof"]
    log_roof=F(0);moment=F(0)
    for s,(q,l) in per.items():
        xs=rows[s]["state"];anchor=T["anchors"][s]
        assert q<=anchor["reserve_exposure"]<=anchor["packet_cap"]
        assert l==2*xs.bit_length()*q
        assert l<=7*2**40*rows[0]["state"]*F(xs.bit_length()**2,xs)
        log_roof+=l;moment+=F(xs.bit_length()**2,xs)
    cap=F(0)
    if per:
        M=(min(rows[s]["state"] for s in per).bit_length()-1)//5
        assert moment<=_moment_cap(M)
        cap=7*2**40*rows[0]["state"]*_moment_cap(M)
        assert log_roof<=cap
    return dict(native=T,events=tuple(events),links=tuple(links),distinct_anchor_end=last,
                charged_anchors=tuple((s,q,l) for s,(q,l) in sorted(per.items())),
                log_toll_roof=log_roof,log_toll_cap=cap)


def conductance_trace(x,n):
    return _raw(dissipation_trace(x,n))


def conductance_window(T,start,stop):
    """Unweighted cumulative minimum gross recharge over complete live links."""
    if not 0<=start<=stop<len(T["native"]["packets"])+1:raise ValueError("raw clock cut")
    links=tuple(L for L in T["links"] if start<=L["clocks"][0] and L["clocks"][1]<=stop)
    crossing=tuple(L["mark"] for L in T["links"] if L["clocks"][0]<start<=L["clocks"][1]<=stop)
    outgoing=tuple(L["mark"] for L in T["links"] if start<=L["clocks"][0]<=stop<L["clocks"][1])
    E={R["landing"]:R for R in T["events"]};m=len(links)
    gross=prod((L["gross"] for L in links),start=ONE)
    net=prod((L["net"] for L in links),start=ONE)
    toll=prod((L["toll"] for L in links),start=ONE)
    pos=prod((L["positive_gross"] for L in links),start=ONE)
    assert gross==net*toll and pos>=gross and toll>=47**m
    first=last=None
    if links:
        first=E[links[0]["clocks"][0]]["arrow"]["primitive_after"]
        last=E[links[-1]["clocks"][1]]["arrow"]["primitive_after"]
        assert net==F(last,first)
        assert pos>=F(47**m,first)
    return dict(start=start,stop=stop,links=tuple(L["mark"] for L in links),crossing=crossing,
                outgoing=outgoing,complete_links=m,first=first,last=last,net=net,gross=gross,toll=toll,
                positive_gross=pos,minimum_positive_gross=F(47**m,first) if first else ONE)


def charged_anchor_window(T,start,stop):
    """Source-weighted log-toll tail on distinct original anchor clocks."""
    if not 0<=start<=stop<=T["distinct_anchor_end"]:raise ValueError("distinct nonvacuum anchor window")
    A=T["native"]["anchors"][start:stop+1];xs=tuple(a["state"] for a in A)
    M=(min(xs).bit_length()-1)//5;x=T["native"]["packets"][0]["source"]
    moment=sum((F(y.bit_length()**2,y) for y in xs),F(0))
    roof=sum((r[2] for r in T["charged_anchors"] if start<=r[0]<=stop),F(0))
    cap=7*2**40*x*_moment_cap(M)
    assert roof<=7*2**40*x*moment<=cap
    return dict(start=start,stop=stop,shell=M,log_toll_roof=roof,log_toll_cap=cap)


def conductance_zappa(x,n,M):
    """Exact marked bounded unweighted toll, gross refill and priced toll."""
    Z=dissipation_zappa(x,n,M);T=_raw(Z["trace"])
    events={R["clock"]:R for R in T["events"]};links={L["clocks"][1]-1:L for L in T["links"]}
    fields=("toll","gross","priced_toll")
    labels=tuple((a,b) for a in SIGNS for b in SIGNS)
    keys=("before","after","frozen","transport","motion","absolute","absolute_motion",
          "excluded","within","cross","coarse","roof_debt")
    spectra={f:{s:{k:[[F(0)]*3 for _ in labels] for k in keys} for s in (0,1,2)} for f in fields}
    def value(f,k,sig):
        if k not in events or events[k]["form"]["new_sign"]!=sig:return F(0)
        if f=="toll":return events[k]["toll_charge"]
        if f=="priced_toll":return events[k]["gamma_toll_charge"]
        return links[k]["gross_charge"] if k in links else F(0)
    weights={f:tuple(tuple(value(f,k,s) for s in SIGNS) for k in range(n+1)) for f in fields}
    out=[]
    for e in Z["events"]:
        r=e["native"]["native"]["native"];p=r["native"]["parent"]
        while "pair" not in p or "raw_lag" not in p:p=p["parent"]
        pair=p["pair"];h=p["raw_lag"];g=p["block_lag"];i,j=r["before"]["clock_pair"]
        assert r["after"]["clock_pair"]==(i+1,j+1)
        marks={}
        for f,w in weights.items():
            old=tuple(w[i][SIGNS.index(a)]*w[j][SIGNS.index(b)] for a,b in labels)
            new=tuple(w[i+1][SIGNS.index(a)]*w[j+1][SIGNS.index(b)] for a,b in labels)
            marks[f]=(old,new)
            for l,(u,v) in enumerate(zip(old,new)):
                for s,C in spectra[f].items():
                    d=abs(h)**s
                    for k,J in enumerate(pair["current"]):
                        bef=u*pair["old"][k]/d;aft=v*pair["new"][k]/d
                        fr=u*J/d;tr=(v-u)*pair["new"][k]/d;mo=fr+tr
                        assert aft-bef==mo
                        for key,z in zip(keys[:7],(bef,aft,fr,tr,mo,abs(fr),abs(mo))):C[key][l][k]+=z
                        C[p["kind"]][l][k]+=fr
                        if pair["excluded"]:C["excluded"][l][k]+=fr
                        if g:
                            co=u*J/abs(g)**s;C["coarse"][l][k]+=co;C["roof_debt"][l][k]+=fr-co
        out.append(dict(native=e,weights=marks,before=tuple(events[k]["mark"] if k in events else None for k in (i,j)),
                        after=tuple(events[k]["mark"] if k in events else None for k in (i+1,j+1))))
    for f,A in spectra.items():
        for C in A.values():
            for l in range(4):
                for k in range(3):
                    get=lambda key:C[key][l][k]
                    assert get("motion")==get("after")-get("before")==get("frozen")+get("transport")
                    assert get("frozen")==get("within")+get("cross")==get("within")+get("coarse")+get("roof_debt")
    return dict(native=Z,trace=T,events=tuple(out),weights=weights,spectra=spectra)

"""N-rail charge, inverse ternary grounding and paid Gamma pullback.

Reverse weights are a declared normalized dyadic-cylinder routing law,
not a probability assumption about one forward Collatz orbit. All
actual/negative-reference/zero/steady masks and old CP carry retained.
"""
from fractions import Fraction as F
from math import prod
from observational_succ.talisman_primitive_curvature import (
    curvature_trace,curvature_zappa,shell_moment2)
from observational_succ.talisman_causal_adiabaticity import _native_rows
from observational_succ.talisman_causal_machine import nat_address,odd_arrow
from observational_succ.talisman_adelic_convergence import vp
from observational_succ.talisman_retrograde_compensation import SIGNS

ONE=F(1)


def first_letter(y):
    if type(y) is not int or y%2==0 or y%3==0:
        raise ValueError("signed odd non-ground root")
    return 2 if y%3==1 else 1


def branch_weight(a):
    if type(a) is not int or a<1:raise ValueError("positive valuation letter")
    return F(3,2**(a+(a%2)))


def inverse_atom(y,k):
    a0=first_letter(y)
    if type(k) is not int or k<0:raise ValueError("nonnegative inverse rank")
    a=a0+2*k;x=(2**a*y-1)//3
    assert x%2 and 3*x+1==2**a*y and (x>0)==(y>0)
    q=F(3,4**(k+1));assert q==branch_weight(a)
    return dict(root=y,rank=k,letter=a,state=x,nrank=(x-1)//2,positive=x>0,
                weight=q,ground=x%3==0,ternary_depth=vp(x,3) if x%3==0 else 0)


def depth_address(y,d):
    """Unique inverse-rank congruence for 3^d | predecessor; no giant mass materialization."""
    a0=first_letter(y)
    if type(d) is not int or d<0:raise ValueError("nonnegative ground depth")
    r=0;period=1;lifts=[]
    for k in range(1,d+1):
        m=3**(k+1);p=period*3
        z=[r+i*period for i in range(3) if (pow(2,a0,m)*y*pow(4,r+i*period,m)-1)%m==0]
        assert len(z)==1
        old=r;r=z[0];lifts.append((k,r,(r-old)//period));period=p
    assert period==3**d
    return dict(root=y,depth=d,residue=r,period=period,trits=tuple(lifts),
                # mass = (3/4)*4^(-residue)/(1-4^(-period))
                mass_powers=(r,period))


def address_mass(A):
    """Materialize exact geometric mass explicitly (cost exponential in depth)."""
    r,p=A["residue"],A["period"]
    if not 0<=r<p:raise ValueError("rank class")
    return F(3,4)*F(4)**(-r)/(1-F(4)**(-p))


def grounding(y):
    if type(y) is not int or y%2==0:raise ValueError("signed odd")
    if y%3==0:return dict(root=y,absorbed=True,ground_mass=ONE,surviving_mass=F(0),address=None)
    A=depth_address(y,1);g=address_mass(A)
    assert g in (F(1,21),F(4,21),F(16,21))
    return dict(root=y,absorbed=False,ground_mass=g,surviving_mass=1-g,address=A)


def reserve_ground(y):
    """Deep wall of the actual selected signed rail, with no huge exponent allocations."""
    a0=first_letter(y);sig=1 if a0==1 else -1
    z=y+sig
    if not z:return dict(root=y,sign=sig,zero=True,depth=None,address=None)
    h=vp(z,3);assert h>=1
    A=depth_address(y,h-1);p=A["period"]
    assert A["residue"]==(p-1 if sig==-1 else (p-1)//2)
    return dict(root=y,sign=sig,zero=False,depth=h,address=A)


def finite_route(root,width,depth,charge=ONE):
    """Unfold finite histories, retaining omitted infinite-rail mass separately."""
    if type(root) is not int or root%2==0 or type(width) is not int or width<1 or type(depth) is not int or depth<0:
        raise ValueError("odd root, positive width, nonnegative depth")
    charge=F(charge)
    if charge<0:raise ValueError("nonnegative charge")
    active=[];ground=[];tails=[];edges=[]
    def place(y,path,q):
        r=dict(state=y,path=path,charge=q)
        (ground if y%3==0 else active).append(r)
    place(root,(),charge)
    for _ in range(depth):
        old=active;active=[]
        for a in old:
            y=a["state"];path=a["path"];q=a["charge"]
            tail=q*F(1,4**width)
            tails.append(dict(state=y,path=path,first_omitted_rank=width,charge=tail))
            spent=tail
            for k in range(width):
                B=inverse_atom(y,k);c=q*B["weight"];spent+=c
                edges.append(dict(native=B,path=path+(B["letter"],),charge=c))
                place(B["state"],path+(B["letter"],),c)
            assert spent==q
    sums=tuple(sum((r["charge"] for r in a),F(0)) for a in (ground,active,tails))
    assert sum(sums)==charge
    return dict(root=root,width=width,depth=depth,charge=charge,ground=tuple(ground),
                frontier=tuple(active),tails=tuple(tails),edges=tuple(edges),
                grounded=sums[0],frontier_charge=sums[1],unexpanded_charge=sums[2],
                ideal_survival_cap=charge*F(20,21)**depth if root%3 else F(0))


def path_price(rows,word,s,t):
    if not 0<=s<=t<len(rows):raise ValueError("paid clock interval")
    letters=word[s:t];o=sum(a%2 for a in letters)
    q=prod((branch_weight(a) for a in letters),start=ONE)
    assert q==rows[s]["Q"]/rows[t]["Q"]*F(1,2**o)
    return dict(start=s,stop=t,letters=tuple(letters),odd_letters=o,
                gamma_ratio=rows[s]["Q"]/rows[t]["Q"],price=q,parity_price=F(1,2**o))


def shadow_certificate(rows,word,t,sign):
    """Actual/reference common paid inverse suffix. Ground or forced chiral turn."""
    if sign not in SIGNS or not 0<=t<len(rows):raise ValueError("signed paid clock")
    row=rows[t];rail=next(r for r in row["rails"] if r["sign"]==sign)
    c=rail["credit"];z=-sign;out=[]
    q=ONE
    for i in range(t,t-c-1,-1):
        d=rows[i]["state"]-z
        assert d==rows[t]["Q"]/rows[i]["Q"]*(row["state"]+sign)
        assert q==path_price(rows,word,i,t)["price"]
        out.append(dict(clock=i,actual=rows[i]["state"],reference=z,price=q,
                        difference=d,ground=z%3==0))
        if i>t-c:
            a=word[i-1];assert z%3 and a%2==first_letter(z)%2
            z0=2**a*z-1;assert z0%3==0
            z=z0//3;assert z%2
            q*=branch_weight(a)
    s=t-c;stop="origin";blocked=None
    if s:
        assert not rail["zero"] and rows[s]["state"]%3 and z%3!=rows[s]["state"]%3
        stop="ground" if z%3==0 else "parity_turn"
        a=word[s-1]
        assert (2**a*z-1)%3!=0
        if stop=="parity_turn":assert first_letter(z)%2!=a%2
        blocked=dict(letter=a,numerator=2**a*z-1,denominator=3,candidate=F(2**a*z-1,3),
                     actual_residue=rows[s]["state"]%3,reference_residue=z%3)
    return dict(mark=nat_address((68,t,SIGNS.index(sign))),clock=t,sign=sign,
                selected_reference=-sign,zero=rail["zero"],credit=c,stop_clock=s,
                stop=stop,blocked=blocked,rows=tuple(out),positive_reference=sign==-1)


def _trace(T):
    A=T["native"];rows=_native_rows(A["native"])
    CR=A["native"]["native"]["native"]["native"];word=CR["native"]["word"]
    assert len(rows)==len(word)+1
    # Paid future edge amounts: q_k/3 added to W by the unit affine residual.
    packets=[]
    for k,a in enumerate(word):
        u,v=rows[k:k+2];x,y=u["state"],v["state"]
        assert 2**a*y-3*x==1 and v["W"]-u["W"]==u["Q"]/3
        price=branch_weight(a);charge=u["Q"]/3;G=grounding(y)
        rank=(a-first_letter(y))//2
        assert inverse_atom(y,rank)["state"]==x
        assert price*v["Q"]==u["Q"]*F(1,2**(a%2))
        packets.append(dict(mark=nat_address((69,k)),clock=k,landing=k+1,source=x,root=y,
                            charge=charge,letter=a,rank=rank,branch_price=price,
                            native_ground=G,initial_ground=charge*G["ground_mass"],
                            initial_survivor=charge*G["surviving_mass"],
                            source_ground=x%3==0,steady=x==y==1))
    assert sum(p["charge"] for p in packets)==rows[-1]["W"]-rows[0]["W"]
    assert sum(p["initial_ground"]+p["initial_survivor"] for p in packets)==sum(p["charge"] for p in packets)
    distinct_count=min(len(packets),A["distinct_prefix"]["stop"]+1)
    distinct_charge=sum((p["charge"] for p in packets[:distinct_count]),F(0))
    assert distinct_charge==rows[distinct_count]["W"]-rows[0]["W"]
    assert distinct_charge<(2**40-1)*rows[0]["state"]
    # Full formal credit ledger, including zero rail and wrong chirality.
    shadows=tuple(tuple(shadow_certificate(rows,word,t,s) for s in SIGNS) for t in range(len(rows)))
    deep=tuple(reserve_ground(r["state"]) if r["state"]%3 else None for r in rows)
    # CP's local reserve is exactly a binary factor times the ratio of
    # coherent ternary deep-ground periods, without comparing mismatched
    # depths as if they were probabilities of the same event.
    assists=[]
    for L in T["links"]:
        i,j=L["clocks"];di,dj=deep[i],deep[j]
        a,b=di["address"],dj["address"];(p,h),(pp,hh)=L["depths"]
        assert (di["depth"],dj["depth"])==(h,hh)
        rd=F(a["period"],b["period"]);rb=F(2)**(p-pp)
        assert rd==F(3)**(h-hh) and rb*rd==L["reserve_gain"]
        assists.append(dict(mark=nat_address((72,i,j)),native_mark=L["mark"],clocks=(i,j),
                            old=a,new=b,binary_release=rb,ternary_period_release=rd,
                            reserve_gain=rb*rd,primitive_gain=L["primitive_gain"],
                            reference_stops=(shadows[i][SIGNS.index(di["sign"])]["stop"],
                                             shadows[j][SIGNS.index(dj["sign"])]["stop"])))
    # Last nonvacuum clock before first arrival at 1. Repeat/nontrivial
    # cycles would still admit the per-clock algebra, but not the global AC price.
    active=next((i for i,r in enumerate(rows) if r["state"]==1),len(rows))-1
    anchors=[]
    for s in range(active+1):
        L=(rows[s]["state"]-1).bit_length();cs=rows[s]["Q"]/3
        o=0;ref=F(0);influx=F(0);e=0;paid=[]
        for t in range(s,active+1):
            if t>s:
                a=word[t-1];o+=a%2;e+=1-a%2
                assert e<3*(L+o)
                prob=rows[s]["Q"]/rows[t]["Q"]*F(1,2**o)
                deposit=packets[t-1]["charge"]*prob
                assert deposit==cs*F(1,2**o)*F(3,2**a)
                influx+=deposit
                paid.append(dict(clock=t,odd_letters=o,price=prob,deposit=deposit))
            ref+=cs*F(1,2**o)
        bound=cs*(3*L+4)
        assert ref<=bound and influx<=F(3,2)*bound
        anchors.append(dict(mark=nat_address((70,s)),clock=s,state=rows[s]["state"],
                            bit_length=L,reference_charge=cs,reference_exposure=ref,
                            packet_exposure=influx,reference_cap=bound,packet_cap=F(3,2)*bound,
                            paid=tuple(paid)))
    # Charge the actual history paths used by CR's suffix memory, not
    # unidentified fresh digits. Every (anchor, landing) charged at most once.
    regen=[];by_anchor={s:F(0) for s in range(active+1)};seen=set()
    for k,R in enumerate(CR["transitions"]):
        t=k+1;S=shadows[t][SIGNS.index(R["new_sign"])]
        assert tuple(range(t-S["credit"],t))==R["new_interval"]
        shares=[]
        for r in S["rows"][1:]:
            s=r["clock"];assert (s,t) not in seen;seen.add((s,t))
            p=packets[k]["charge"]*r["price"];included=t<=active
            if included:by_anchor[s]+=p
            unlocked=s in R["unlocked_clocks"];shared=s in R["shared_clocks"];born=s==k
            assert sum((unlocked,shared,born))==1
            shares.append(dict(anchor=s,landing=t,price=r["price"],charge=p,
                               reference=r["reference"],actual=r["actual"],
                               newly_unlocked=unlocked,shared=shared,born=born,
                               active=included))
        assert len(shares)==S["credit"]
        regen.append(dict(mark=nat_address((71,k)),native_mark=R["mark"],new_interval=R["new_interval"],
                          retired=R["retired_clocks"],unlocked=R["unlocked_clocks"],
                          shadow=S["mark"],shares=tuple(shares),active=t<=active))
    for r in anchors:
        s=r["clock"];assert by_anchor[s]<=r["packet_exposure"]
        r["reserve_exposure"]=by_anchor[s]
    split={k:sum((s["charge"] for R in regen for s in R["shares"] if s["active"] and s[k]),F(0))
           for k in ("born","shared","newly_unlocked")}
    assert sum(split.values())==sum(by_anchor.values())
    prefix=min(active,A["distinct_prefix"]["stop"])
    selected=anchors[:prefix+1]
    price=sum((r["packet_cap"] for r in selected),F(0))
    moment=sum((F(r["state"].bit_length()**2,r["state"]) for r in selected),F(0))
    cap=F(0)
    if selected:
        M=(min(r["state"] for r in selected).bit_length()-1)//5
        assert moment<=shell_moment2(M)
        cap=F(7,2)*2**40*rows[0]["state"]*shell_moment2(M)
        assert price<=F(7,2)*2**40*rows[0]["state"]*moment<=cap
    return dict(native=T,packets=tuple(packets),shadows=shadows,deep_ground=deep,
                anchors=tuple(anchors),reserve=tuple(regen),assists=tuple(assists),reserve_charge_split=split,last_nonvacuum=active,
                distinct_anchor_end=prefix,distinct_anchor_moment=moment,
                distinct_anchor_charge_cap=cap,distinct_anchor_price=price,
                distinct_reserve_exposure=sum((r["reserve_exposure"] for r in selected),F(0)),
                source_charge=sum((p["charge"] for p in packets),F(0)),
                distinct_packet_count=distinct_count,distinct_source_charge=distinct_charge,
                post_distinct_charge=sum((p["charge"] for p in packets[distinct_count:]),F(0)))


def dissipation_trace(x,n):
    return _trace(curvature_trace(x,n))


def anchor_window(T,start,stop):
    """Paid historical reuse tail on inclusive distinct nonvacuum anchors.

    Futures may extend beyond the anchor cut: each entire paid future
    was priced by DT-07, without importing another origin.
    """
    if not 0<=start<=stop<=T["distinct_anchor_end"]:raise ValueError("distinct nonvacuum anchor window")
    A=T["anchors"][start:stop+1];xs=tuple(r["state"] for r in A)
    assert len(set(xs))==len(xs) and min(xs)>=3
    x=T["packets"][0]["source"];M=(min(xs).bit_length()-1)//5
    moment=sum((F(y.bit_length()**2,y) for y in xs),F(0))
    price=sum((r["packet_cap"] for r in A),F(0))
    active=sum((r["reserve_exposure"] for r in A),F(0))
    cap=F(7,2)*2**40*x*shell_moment2(M)
    assert active<=price<=F(7,2)*2**40*x*moment<=cap
    return dict(start=start,stop=stop,minimum=min(xs),shell=M,moment=moment,
                anchor_price=price,reserve_exposure=active,tail_cap=cap,
                marks=tuple(r["mark"] for r in A))


def dissipation_zappa(x,n,M):
    """Lift one-step ground/survivor charge fractions onto full CP pair marks."""
    Z=curvature_zappa(x,n,M);T=_trace(Z["trace"])
    labels=tuple((a,b) for a in SIGNS for b in SIGNS)
    fields=tuple(mode+"_"+a+b for mode in ("fraction","charge")
                 for a,b in (("g","g"),("g","s"),("s","g"),("s","s"),("t","t")))
    keys=("before","after","frozen","transport","motion","absolute","absolute_motion",
          "excluded","within","cross","coarse","roof_debt")
    spectra={f:{s:{k:[[F(0)]*3 for _ in labels] for k in keys} for s in (0,1,2)} for f in fields}
    # Source clock k holds its emitted packet. The sign is its native landing
    # rail. No nonvacuum pricing claim on steady letters; keep them raw.
    weights={}
    for mode in ("fraction","charge"):
        for k in ("g","s","t"):
            def value(p):
                q={"g":p["native_ground"]["ground_mass"],"s":p["native_ground"]["surviving_mass"],"t":ONE}[k]
                return q*(p["charge"] if mode=="charge" else ONE)
            weights[mode+"_"+k]=tuple(tuple(value(p) if (1 if p["letter"]%2 else -1)==sig
                                            else F(0) for sig in SIGNS) for p in T["packets"])
    for mode in ("fraction","charge"):
        for a,b,c in zip(weights[mode+"_g"],weights[mode+"_s"],weights[mode+"_t"]):
            assert tuple(x+y for x,y in zip(a,b))==c
    out=[]
    for e in Z["events"]:
        r=e["native"]["native"];p=r["native"]["parent"]
        while "pair" not in p or "raw_lag" not in p:p=p["parent"]
        pair=p["pair"];h=p["raw_lag"];g=p["block_lag"];i,j=r["before"]["clock_pair"]
        assert r["after"]["clock_pair"]==(i+1,j+1)
        marks={}
        for f in fields:
            mode,k=f.split("_")
            w,v=weights[mode+"_"+k[0]],weights[mode+"_"+k[1]]
            old=tuple(w[i][SIGNS.index(a)]*v[j][SIGNS.index(b)] for a,b in labels)
            new=tuple(w[i+1][SIGNS.index(a)]*v[j+1][SIGNS.index(b)] for a,b in labels)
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
        out.append(dict(native=e,weights=marks,before=tuple(T["packets"][k]["mark"] for k in (i,j)),
                        after=tuple(T["packets"][k]["mark"] for k in (i+1,j+1))))
    for f,A in spectra.items():
        for C in A.values():
            for l in range(4):
                for k in range(3):
                    get=lambda key:C[key][l][k]
                    assert get("motion")==get("after")-get("before")==get("frozen")+get("transport")
                    assert get("frozen")==get("within")+get("cross")==get("within")+get("coarse")+get("roof_debt")
    for mode in ("fraction","charge"):
        for power in (0,1,2):
            A=spectra[mode+"_tt"][power]
            for key in keys:
                for i in range(4):
                    for j in range(3):
                        z=sum(spectra[mode+"_"+k][power][key][i][j] for k in ("gg","gs","sg","ss"))
                        if key=="absolute_motion":assert A[key][i][j]<=z
                        else:assert A[key][i][j]==z
    return dict(native=Z,trace=T,events=tuple(out),weights=weights,spectra=spectra)

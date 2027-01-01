"""Native fixed-origin renewal quantization and binary-exit rigidity.

All inequalities on actual paid distinct raw windows; no probability law
or assumption of global return. Exact finite certificates, not numeric log
estimates. The negative fixed rail is an algebraic comparison only.
"""
from fractions import Fraction as F
from math import gcd
from observational_succ.talisman_causal_reflection import reflect_trace,reflect_zappa
from observational_succ.talisman_residual_transport import _marked_native
from observational_succ.talisman_causal_admittance import harmonic_tail
from observational_succ.talisman_adelic_convergence import vp
from observational_succ.talisman_causal_machine import nat_address
from observational_succ.talisman_retrograde_compensation import SIGNS


def factor_normalized(f):
    """F=2^beta 3^(-d) u, signed d (do not truncate the early cap)."""
    f=F(f)
    if f<=0:raise ValueError("positive live normalized rail")
    beta=vp(f.numerator,2);v=vp(f.numerator,3);D=vp(f.denominator,3)
    if f.denominator!=3**D:raise ValueError("not a native Gamma denominator")
    u=f.numerator//(2**beta*3**v);d=D-v
    assert gcd(u,6)==1 and f==F(2**beta*u)*F(3)**(-d)
    return dict(value=f,beta=beta,d=d,u=u,frontier=max(d,0))


def renewal_fraction(A,B):
    """Reduced positive quotient and signed relative shift, all local factors."""
    b=B["beta"]-A["beta"];d=B["d"]-A["d"];g=gcd(A["u"],B["u"])
    N=2**max(b,0)*3**max(-d,0)*(B["u"]//g)
    D=2**max(-b,0)*3**max(d,0)*(A["u"]//g)
    gain=F(N,D);rho=F(N-D,D)
    assert gcd(N,D)==1 and gain==B["value"]/A["value"] and rho==gain-1
    # Integral numerator gap supplies a rational lower bound on |log gain|.
    # log(1+t)>=t/(1+t), -log(1-t)>=t, t>=0 in respective domains.
    log_lower=F(abs(N-D),max(N,D))
    quantum=F(1,D+1) if N!=D else F(0)
    assert log_lower>=quantum
    return dict(source=A,target=B,binary_advance=b,ternary_advance=d,
                common_primitive=g,primitive_ratio=F(B["u"],A["u"]),
                reduced_source_primitive=A["u"]//g,reduced_target_primitive=B["u"]//g,
                N=N,D=D,gain=gain,rho=rho,numerator_gap=N-D,
                signed_quantum=(quantum if N>D else -quantum if N<D else F(0)),
                quantum=quantum,log_lower=log_lower,
                signed_retreat=max(-d,0),frontier_retreat=max(A["frontier"]-B["frontier"],0))


def binary_exit(rows,word,i,j,sign):
    """Actual first mismatch with the selected signed fixed rail.

    i and j denote source clocks of live events, so the comparison starts
    at i+1. The final letter at j is in word (paid by j's live event).
    """
    if sign not in SIGNS or not 0<=i<j<len(word):raise ValueError("paid live endpoints")
    s=i+1;lam=1 if sign==1 else 2
    z=rows[s]["state"]+sign;p=vp(z,2);A0=vp(rows[s]["P"],2)
    assert z>0
    paid=[]
    for k in range(s,j+1):
        a=word[k];x=rows[k]["state"];D=vp(x+sign,2)
        assert D==p-lam*(k-s) and D>=1
        if a==lam:
            assert D>lam
            paid.append(dict(clock=k,letter=a,depth=D,next_depth=D-lam,state=x))
            assert vp(rows[k+1]["state"]+sign,2)==D-lam
        else:
            assert D==min(a,lam)
            beta=vp(rows[k]["P"],2)+D
            assert beta==A0+p
            return dict(mark=nat_address((63,i,j)),reference=-sign,letter=lam,source_clock=s,
                        source_local_depth=p,source_prefix_depth=A0,matched=tuple(paid),
                        exit_clock=k,exit_letter=a,exit_local_depth=D,beta=beta)
    raise ValueError("no paid exit before purported live target")


def _native_rows(T):
    return T["native"]["native"]["native"]["native"]["rows"]


def log_window(rows,i,j):
    """Exact rational upper bound for the log-gain of selected live rails."""
    state=lambda r:rows[r]["state"]
    hi=sum((F(1,state(k)) for k in range(i+1,j+1)),F(0))
    ends=F(1,state(i+1))+F(1,state(j+1))
    # log(W_{j+1}/W_{i+1})<=hi/3, and |log(1+sign/state)|<=3/(2 state).
    m=min(state(k) for k in range(i+1,j+2))
    roof=F(j-i,3)+3
    assert hi/3+F(3,2)*ends<=roof/m
    return dict(first=i+1,last=j+1,minimum_state=m,lag=j-i,interior_harmonic=hi,endpoint_harmonic=ends,
                cap=hi/3+F(3,2)*ends,minimum_cap=roof/m)


def _link_row(L,rows,word):
    B=L["native"];i,j=B["i"],B["j"];s=B["old_sign"];t=B["new_sign"]
    A,C=factor_normalized(B["normalized_before"]),factor_normalized(B["normalized_after"])
    for E,k,eta in ((A,i,s),(C,j,t)):
        z=rows[k+1]["state"]+eta;T=rows[k+1]
        p=vp(z,2);h=vp(z,3);u=z//(2**p*3**h)
        assert E["value"]==T["Q"]*z and E["beta"]==vp(T["P"],2)+p
        assert E["d"]==k+1-h and E["u"]==u and z>0 and T["state"]>=3
        assert E["frontier"]==(k-B["old_c"]-B["gate"]["old"]["s"] if k==i else k-B["new_c"]-B["gate"]["new"]["s"])
    X=binary_exit(rows,word,i,j,s);Q=renewal_fraction(A,C)
    assert X["beta"]==A["beta"] and X["exit_clock"]<=j
    a=word[j]; assert a>=4
    assert Q["binary_advance"]>=a-1>=3**B["new_c"]
    assert B["signed_carry"]!=0 and Q["rho"]==L["relative_shift"] and Q["N"]%2==0 and Q["D"]%2==1
    # First mismatch gives exact K binary valuation after stripping prefix.
    assert vp(B["signed_carry"],2)==A["beta"]-vp(rows[i]["P"],2)
    assert Q["D"]==(A["u"]//Q["common_primitive"])*3**max(Q["ternary_advance"],0)
    assert Q["frontier_retreat"]==len(B["additional_clocks"])
    W=log_window(rows,i,j)
    assert Q["quantum"]<=Q["log_lower"]<=W["cap"]
    # Primitive numerator depletion factor; includes signed uncapped advance.
    assert C["u"]*2**Q["binary_advance"]*F(3)**(-Q["ternary_advance"])==A["u"]*Q["gain"]
    assert W["minimum_state"]<=(F(j-i,3)+3)*(Q["D"]+1)
    min_lag=3*F(W["minimum_state"],Q["D"]+1)-9
    assert j-i>=min_lag
    is_stall=Q["ternary_advance"]<=0
    bottleneck=None
    if is_stall:
        assert Q["D"]==Q["reduced_source_primitive"]
        z=rows[i+1]["state"]+s;v,w=vp(z,2),vp(z,3)
        cost=2**v*3**w*Q["common_primitive"]
        assert cost*W["minimum_state"]<=2*(F(j-i,3)+3)*z
        bottleneck=dict(local_binary=v,local_ternary=w,shared_primitive=Q["common_primitive"],
                        pole_cost=cost,old_rail=z,minimum_state=W["minimum_state"],
                        descent_ratio=F(W["minimum_state"],z),
                        ratio_cap=2*(F(j-i,3)+3)/cost)
        if abs(Q["rho"])<=F(1,2):
            assert F(C["u"],A["u"])<=F(3,2**(Q["binary_advance"]+1)*3**Q["signed_retreat"])
    return dict(mark=nat_address((64,i,j)),native=L,exit=X,renewal=Q,log_budget=W,
                nonpositive_ternary_advance=is_stall,minimum_required_lag=min_lag,bottleneck=bottleneck)


def _window_certificate(links,rows,start,stop,require_distinct=True):
    """Consecutive selected links inside an inclusive raw target-clock window.

    The crossing link is retained separately, never used as a cheap tail link.
    """
    if not(0<=start<=stop<len(rows)):raise ValueError("raw window")
    xs=tuple(r["state"] for r in rows[start:stop+1]);distinct=len(set(xs))==len(xs)
    if require_distinct and not distinct:raise ValueError("distinct raw window")
    selected=tuple(L for L in links if start<=L["log_budget"]["first"] and L["log_budget"]["last"]<=stop)
    crossing=tuple(L["mark"] for L in links if L["log_budget"]["first"]<start<=L["log_budget"]["last"]<=stop)
    outgoing=tuple(L["mark"] for L in links if start<=L["log_budget"]["first"]<=stop<L["log_budget"]["last"])
    S=sum((F(1,x) for x in xs),F(0));M=(min(xs).bit_length()-1)//5
    exact=sum((L["log_budget"]["cap"] for L in selected),F(0))
    q=sum((L["renewal"]["quantum"] for L in selected),F(0))
    stronger=sum((L["renewal"]["log_lower"] for L in selected),F(0))
    assert q<=stronger<=exact<=F(10,3)*S
    global_cap=None
    if distinct:
        H=harmonic_tail(M);assert S<=H;global_cap=F(10,3)*H
    heads=sum(L["native"]["actual_in_head"] for L in selected)
    # For an actual-head link abs(rho)>=1/2, log_lower>=1/3.
    assert F(heads,3)<=stronger
    ret=tuple(L for L in selected if L["renewal"]["frontier_retreat"])
    B=sum(L["renewal"]["binary_advance"] for L in ret)
    R=sum(L["renewal"]["signed_retreat"] for L in ret)
    P=F(1) # exact primitive consumption factor, not a floating logarithm
    gain=F(1)
    for L in ret:
        Q=L["renewal"];P*=1/Q["primitive_ratio"];gain*=Q["gain"]
    assert P*gain==2**B*3**R
    assert sum(L["renewal"]["quantum"] for L in ret)<=q
    return dict(start=start,stop=stop,states=xs,distinct=distinct,shell=M,harmonic=S,
                actual_log_cap=F(10,3)*S,link_log_cap=exact,tail_cap=global_cap,
                quantum_sum=q,log_lower_sum=stronger,head_count=heads,
                links=tuple(L["mark"] for L in selected),crossing=crossing,outgoing=outgoing,
                retreat_marks=tuple(L["mark"] for L in ret),retreat_bits=B,retreat_signed_trits=R,
                retreat_primitive_depletion=P,retreat_gain=gain)


def adiabatic_trace(x,n):
    T=reflect_trace(x,n);rows=_native_rows(T);word=T["native"]["native"]["native"]["native"]["word"]
    # capacity_trace carries one paid next letter on its last row, but links
    # end at source clocks <= n-1, hence word contains j's letter.
    out=tuple(_link_row(L,rows,word) for L in T["links"])
    for L,R in zip(out,out[1:]):
        assert L["renewal"]["target"]==R["renewal"]["source"]
    # Preserve a longest distinct raw prefix; extra live links remain marked
    # but cannot use its harmonic budget. Include both target endpoints.
    used=set();k=0
    for row in rows:
        if row["state"] in used:break
        used.add(row["state"]);k+=1
    assert k>=1
    W=_window_certificate(out,rows,0,k-1)
    # Exact telescoping fixed-origin supply: product on complement * product
    # on retreat = u_final/u_first for selected consecutive live links.
    sel=tuple(L for L in out if L["mark"] in W["links"])
    recharge=F(1);deplete=F(1)
    for L in sel:
        q=L["renewal"]
        if q["frontier_retreat"]:deplete*=q["primitive_ratio"]
        else:recharge*=q["primitive_ratio"]
    if sel:
        assert recharge*deplete==F(sel[-1]["renewal"]["target"]["u"],sel[0]["renewal"]["source"]["u"])
    assert deplete*W["retreat_primitive_depletion"]==1
    return dict(native=T,links=out,distinct_prefix=W,complement_primitive_gain=recharge,
                retreat_primitive_gain=deplete)


def tail_window(T,start,stop):
    return _window_certificate(T["links"],_native_rows(T["native"]),start,stop)


def threshold_count(W,D):
    """Certified finite cap on nonzero links of reduced denominator <=D."""
    if type(D) is not int or D<1:raise ValueError("positive cap")
    H=W["tail_cap"] if W["tail_cap"] is not None else W["actual_log_cap"]
    return (D+1)*H


def moving_alias(x,n,k):
    """Same paid word with all ternary chronology capped, different origin.

    q_i scales, K, delta and normalized transport agree; absolute F values
    shift by the source displacement. Test actual event masks explicitly.
    """
    if type(k) is not int or k<1:raise ValueError("positive rank shift")
    T=adiabatic_trace(x,n);rows=_native_rows(T["native"]);P=rows[n]["P"]
    dx=2*P*k
    U=adiabatic_trace(x+dx,n)
    A,B=T["links"],U["links"]
    rr=lambda V:V["native"]["native"]["native"]["rows"]
    # Same capped old/new interval, carrry and resonance events. Raw
    # primitive values are not assumed constant under the moving origin.
    fields=("case","old_credit","new_credit","old_sign","new_sign","letter","unlocked_clocks","new_interval")
    for a,b in zip(rr(T),rr(U)):
        if a["live_revelation"]!=b["live_revelation"] or a["formal_unlock"]!=b["formal_unlock"]:
            raise ValueError("terminal/live mark mutation; use a nonterminal window")
        for key in fields:
            assert a["parent"].get(key)==b["parent"].get(key)
    # On a nonterminal live window, ternary caps are unchanged under
    # x_i' - x_i = Q_i^-1 dx. Terminal mask may differ, so fail explicitly.
    if [(a["native"]["native"]["i"],a["native"]["native"]["j"]) for a in A]!=[(b["native"]["native"]["i"],b["native"]["native"]["j"]) for b in B]:
        raise ValueError("terminal/live mark mutation; use a nonterminal window")
    for a,b in zip(A,B):
        q,r=a["renewal"],b["renewal"]
        assert a["native"]["native"]["signed_carry"]==b["native"]["native"]["signed_carry"]
        assert b["renewal"]["source"]["value"]==a["renewal"]["source"]["value"]+dx
        assert b["renewal"]["target"]["value"]==a["renewal"]["target"]["value"]+dx
        assert r["rho"]*(q["source"]["value"]+dx)==q["rho"]*q["source"]["value"]
        assert abs(r["rho"])<abs(q["rho"])
    return dict(original=T,alias=U,shift=dx,rank=k)


def adiabatic_zappa(x,n,M):
    """Marked renewal quantum and signed quantum on both native chronologies.

    Retain raw and block lag, all inherited parent events, exclusions and
    roof debt, and do not substitute the price for the old spectra.
    """
    Z=reflect_zappa(x,n,M);T=adiabatic_trace(x,n+1)
    assert T["native"]==Z["trace"]
    ids={L["native"]["native"]["j"]:L for L in T["links"]}
    labels=tuple((a,b) for a in SIGNS for b in SIGNS)
    keys=("before","after","frozen","transport","motion","absolute","absolute_motion",
          "excluded","within","cross","coarse","roof_debt")
    fields=("quantum","signed_quantum")
    spectra={f:{s:{k:[[F(0)]*3 for _ in labels] for k in keys} for s in (0,1,2)} for f in fields}
    weights={f:tuple(tuple(ids[k]["renewal"][f] if k in ids and ids[k]["native"]["native"]["new_sign"]==sig else F(0)
                           for sig in SIGNS) for k in range(n+1)) for f in fields}
    E=[]
    for r in Z["events"]:
        p=r["native"]["parent"]
        while "pair" not in p or "raw_lag" not in p:p=p["parent"]
        pair=p["pair"];h=p["raw_lag"];g=p["block_lag"]
        i,j=r["before"]["clock_pair"];a,b=r["after"]["clock_pair"];assert (a,b)==(i+1,j+1)
        vals={}
        for f,w in weights.items():
            old=tuple(w[i][SIGNS.index(a)]*w[j][SIGNS.index(b)] for a,b in labels)
            new=tuple(w[i+1][SIGNS.index(a)]*w[j+1][SIGNS.index(b)] for a,b in labels)
            vals[f]=dict(before_weight=old,after_weight=new)
            for l,(u,v) in enumerate(zip(old,new)):
                for s,B in spectra[f].items():
                    d=abs(h)**s
                    for k,J in enumerate(pair["current"]):
                        bef=u*pair["old"][k]/d;aft=v*pair["new"][k]/d
                        fr=u*J/d;tr=(v-u)*pair["new"][k]/d;mo=fr+tr
                        assert aft-bef==mo
                        for key,z in zip(keys[:7],(bef,aft,fr,tr,mo,abs(fr),abs(mo))):B[key][l][k]+=z
                        B[p["kind"]][l][k]+=fr
                        if pair["excluded"]:B["excluded"][l][k]+=fr
                        if g:
                            co=u*J/abs(g)**s;B["coarse"][l][k]+=co;B["roof_debt"][l][k]+=fr-co
        E.append(dict(native=r,weights=vals,renewal_before=tuple(ids[k]["mark"] if k in ids else None for k in (i,j)),
                      renewal_after=tuple(ids[k]["mark"] if k in ids else None for k in (i+1,j+1))))
    caps={}
    for f,w in weights.items():
        os=tuple(sum(abs(t[a]) for t in w[:-1]) for a in (0,1));ns=tuple(sum(abs(t[a]) for t in w[1:]) for a in (0,1))
        caps[f]=(os,ns)
        for s,B in spectra[f].items():
            for l,(a,b) in enumerate(labels):
                a,b=SIGNS.index(a),SIGNS.index(b)
                for k in range(3):
                    assert B["motion"][l][k]==B["after"][l][k]-B["before"][l][k]==B["frozen"][l][k]+B["transport"][l][k]
                    assert B["frozen"][l][k]==B["within"][l][k]+B["cross"][l][k]==B["within"][l][k]+B["coarse"][l][k]+B["roof_debt"][l][k]
                    assert B["absolute"][l][k]<=os[a]*os[b] and B["absolute_motion"][l][k]<=os[a]*os[b]+ns[a]*ns[b]
    return dict(native=Z,trace=T,events=tuple(E),weights=weights,spectra=spectra,caps=caps)

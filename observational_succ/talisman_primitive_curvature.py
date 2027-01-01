"""Paid virtual-pole affine geometry and covariant primitive work ledger.

No physical stress-energy identification or global Collatz return assumed.
All logarithmic observables are carried as exact positive rational arguments;
tensor coefficients are rational polynomials in their formal logarithms.
"""
from fractions import Fraction as F
from math import prod
from observational_succ.talisman_causal_adiabaticity import (
    adiabatic_trace, adiabatic_zappa, tail_window, _native_rows)
from observational_succ.talisman_causal_machine import nat_address
from observational_succ.talisman_adelic_convergence import vp
from observational_succ.talisman_causal_admittance import harmonic_tail, BETA, ALPHA, SHELL
from observational_succ.talisman_retrograde_compensation import SIGNS

ONE=F(1)
PRIMITIVE=(1,1,-1,1,0)
FRAME=(0,0,-1,1,0)
EXPANSION=(0,0,0,0,1)
RESERVE=(0,0,-1,1,-1)
NORMALIZED=(1,1,0,0,0)


def pole(a):
    if type(a) is not int or a<1:raise ValueError("positive letter")
    return F(1,2**a-3)


def affine_commutator(a,b):
    """Ordered branch comparison, NOT an admissible common-origin loop."""
    p,q=pole(a),pole(b);r,s=F(3,2**a),F(3,2**b)
    d=(1-r)*(1-s)*(q-p)
    assert d==F(2**a-2**b,2**(a+b))
    return d


def pole_rows(rows):
    frames=[]
    for r in rows:
        a=r["next_letter"];p=pole(a);Q=r["Q"];x=r["state"]
        z=Q*(x-p)
        frames.append(dict(mark=nat_address((65,r["clock"])),native_mark=r["mark"],
                           clock=r["clock"],state=x,rank=(x-1)//2,letter=a,pole=p,Q=Q,Z=z,
                           metric=Q*Q,energy=z*z/2,zero=z==0))
    steps=[]
    for u,v in zip(frames,frames[1:]):
        r=F(3,2**u["letter"]);I=v["Q"]*(u["pole"]-v["pole"])
        assert 2**(u["letter"]+1)*v["rank"]==6*u["rank"]+4-2**u["letter"]
        assert v["state"]-u["pole"]==r*(u["state"]-u["pole"])
        assert v["metric"]*r*r==u["metric"]
        assert v["Z"]==u["Z"]+I
        work=u["Z"]*I+I*I/2
        assert v["energy"]-u["energy"]==work
        gain=None;cap=None
        if u["state"]>=3 and v["state"]>=3:
            gain=v["Z"]/u["Z"];cap=F(3,v["state"])
            assert gain>0 and abs(gain-1)<=cap
            assert abs(gain-1)/max(gain,1)<=cap
            assert abs(gain*gain-1)<=3*cap
        steps.append(dict(mark=nat_address((66,u["clock"])),source=u,target=v,
                          tangent=r,impulse=I,work=work,gain=gain,relative_cap=cap,
                          terminal_or_steady=gain is None))
    return tuple(frames),tuple(steps)


def log_argument(args,covector):
    """Exact multiplicative encoding of an integral log contraction."""
    args=tuple(args);covector=tuple(covector)
    if len(args)!=len(covector) or any(type(c) is not int for c in covector):
        raise ValueError("integral covector and matching dimensions")
    if any(a<=0 for a in args):raise ValueError("positive log arguments")
    return prod((F(a)**c for a,c in zip(args,covector)),start=ONE)


def log_interval(x,n=24):
    """Rational rigorous enclosure, range reduce to [1,2), not float logs."""
    x=F(x)
    if x<=0 or type(n) is not int or n<1:raise ValueError("positive log argument/terms")
    k=x.numerator.bit_length()-x.denominator.bit_length()
    y=x/F(2)**k
    if y<1:k-=1;y*=2
    if y>=2:k+=1;y/=2
    assert 1<=y<2
    def atanh(z):
        z=F(z);v=z;t=F(0)
        for j in range(n):
            t+=2*v/(2*j+1);v*=z*z
        return t,t+2*v/((2*n+1)*(1-z*z))
    l,h=atanh((y-1)/(y+1));a,b=atanh(F(1,3))
    return l+k*(a if k>=0 else b),h+k*(b if k>=0 else a)


def _term(out,key,c):
    if c:
        out[key]=out.get(key,F(0))+c
        if not out[key]:del out[key]


def _linear(arg):
    arg=F(arg)
    if arg<=0:raise ValueError("positive log argument")
    if arg==1:return {}
    return {arg:F(1)} if arg>1 else {1/arg:F(-1)}


def momentum(args,J=None):
    """Formal log vector in a declared chart; J maps contravariantly."""
    base=tuple(_linear(a) for a in args)
    if J is None:return base
    if any(len(r)!=len(base) for r in J):raise ValueError("chart dimensions")
    out=[]
    for row in J:
        v={}
        for c,b in zip(row,base):
            for key,z in b.items():_term(v,key,F(c)*z)
        out.append(v)
    return tuple(out)


def first_moment(vectors,weights):
    """Signed momentum current; rational coefficients, no dropped directions."""
    vectors=tuple(vectors);weights=tuple(map(F,weights))
    if len(vectors)!=len(weights) or any(w<0 for w in weights):raise ValueError("nonnegative weights")
    d=len(vectors[0]) if vectors else 5
    out=tuple({} for _ in range(d))
    for v,w in zip(vectors,weights):
        if len(v)!=d:raise ValueError("chart dimensions")
        for a,b in zip(out,v):
            for k,c in b.items():_term(a,k,w*c)
    return out


def stress(vectors,weights):
    """Uncentered positive log Gram tensor; include source weights explicitly."""
    vectors=tuple(vectors);weights=tuple(map(F,weights))
    if len(vectors)!=len(weights) or any(w<0 for w in weights):raise ValueError("nonnegative weights")
    d=len(vectors[0]) if vectors else 5
    if any(len(v)!=d for v in vectors):raise ValueError("chart dimensions")
    M=[[{} for _ in range(d)] for _ in range(d)]
    for v,w in zip(vectors,weights):
        for i in range(d):
            for j in range(d):
                for a,c in v[i].items():
                    for b,e in v[j].items():_term(M[i][j],tuple(sorted((a,b))),w*c*e)
    return tuple(tuple(row) for row in M)


def transport_tensor(T,J):
    if any(len(row)!=len(T) for row in J) or any(len(row)!=len(T) for row in T):
        raise ValueError("chart dimensions")
    out=[]
    for a in J:
        row=[]
        for b in J:
            z={}
            for i,c in enumerate(a):
                for j,e in enumerate(b):
                    for key,v in T[i][j].items():_term(z,key,F(c)*F(e)*v)
            row.append(z)
        out.append(tuple(row))
    return tuple(out)


def pressure(T,ell):
    if len(ell)!=len(T):raise ValueError("covector dimensions")
    return transport_tensor(T,(ell,))[0][0]


def _link(L,rows,frames,steps):
    B=L["native"]["native"];q=L["renewal"];i,j=B["i"]+1,B["j"]+1
    u,v=frames[i],frames[j];x,y=u["state"],v["state"]
    s,t=B["old_sign"],B["new_sign"];f,g=q["source"]["value"],q["target"]["value"]
    P=tuple(steps[i:j]);assert x>=3 and y>=3
    assert all(z["gain"] is not None for z in P)
    pole_gain=v["Z"]/u["Z"]
    assert pole_gain==prod((z["gain"] for z in P),start=ONE)
    R,S=f/u["Z"],g/v["Z"]
    assert R==F(x+s)/(x-u["pole"]) and S==F(y+t)/(y-v["pole"])
    port_gain=S/R
    b,d=q["binary_advance"],q["ternary_advance"]
    p,h=vp(x+s,2),vp(x+s,3);pp,hh=vp(y+t,2),vp(y+t,3)
    branch=u["Q"]/v["Q"];reserve=F(2**p*3**h,2**pp*3**hh)
    assert d==j-i+h-hh and b==vp(rows[j]["P"],2)-vp(rows[i]["P"],2)+pp-p
    assert branch*reserve==F(3)**d/2**b
    args=(pole_gain,port_gain,F(2)**b,F(3)**d,branch)
    assert log_argument(args,RESERVE)==reserve
    assert log_argument(args,NORMALIZED)==q["gain"]
    assert log_argument(args,PRIMITIVE)==q["primitive_ratio"]
    E=q["gain"];U=q["primitive_ratio"];frame=branch*reserve
    pcap=sum((z["relative_cap"] for z in P),F(0))
    portcap=3*(F(1,x)+F(1,y))
    # exact rational lower bounds on the corresponding log variations
    assert abs(pole_gain-1)/max(pole_gain,1)<=pcap
    assert abs(port_gain-1)/max(port_gain,1)<=portcap
    charge=max(F(0),1-1/U)
    assert charge<=max(F(0),U-1)
    return dict(mark=nat_address((67,i,j)),native=L,clocks=(i,j),steps=tuple(z["mark"] for z in P),
                args=args,ports=(R,S),depths=((p,h),(pp,hh)),pole_gain=pole_gain,
                port_gain=port_gain,branch_gain=branch,reserve_gain=reserve,frame_gain=frame,
                primitive_gain=U,normalized_gain=E,pole_log_cap=pcap,port_log_cap=portcap,
                replenishment_charge=charge,relative_pole_charge=(pole_gain-1)/max(pole_gain,1))


def shell_moment2(M):
    """Uniform sum bit_length(x)^2/x on a distinct native high window.

    Group the AC shell majorant by j=5m+r; (j+1)^2<=25(m+1)^2.
    Exact geometric moments of degrees zero through three.
    """
    if type(M) is not int or M<0:raise ValueError("nonnegative shell")
    def terms(t):
        z=1-t
        s0=1/z;s1=t/z**2;s2=t*(1+t)/z**3;s3=t*(1+4*t+t*t)/z**4
        # (m+1)^2 and (1+3m)(m+1)^2, m=M+n
        a=M+1
        p=t**M*(a*a*s0+2*a*s1+s2)
        q=(1+3*M)*p+3*t**M*(a*a*s1+2*a*s2+s3)
        return p,q
    return 25*(5*terms(BETA)[0]+F(10,3)*terms(ALPHA)[0]
               +SHELL*terms(F(27,256))[0]/3+SHELL*terms(F(1,32))[1])


def work_window(T,start,stop):
    """Distinct high raw window. No cross-boundary or terminal-relative subsidy."""
    W=tail_window(T["native"],start,stop)
    if min(W["states"])<3:raise ValueError("positive nonvacuum window")
    links=tuple(L for L in T["links"] if L["native"]["mark"] in W["links"])
    steps=T["steps"][start:stop];S=W["harmonic"]
    polecap=sum((s["relative_cap"] for s in steps),F(0));assert polecap<=3*S
    assert sum((L["pole_log_cap"] for L in links),F(0))<=polecap
    assert sum((L["port_log_cap"] for L in links),F(0))<=6*S
    # Products encode *unweighted* positive variation, not net growth.
    def positive(key):return prod((max(ONE,L[key]) for L in links),start=ONE)
    U=positive("primitive_gain");G=positive("branch_gain");V=positive("reserve_gain")
    Fp=positive("frame_gain")
    err=prod((max(L["normalized_gain"],1/L["normalized_gain"]) for L in links),start=ONE)
    assert U<=Fp*err and Fp<=U*err and Fp<=G*V
    # Exact source consumption and complement, including negative transfers.
    retreat=tuple(L for L in links if L["native"]["renewal"]["frontier_retreat"])
    retgain=prod((L["primitive_gain"] for L in retreat),start=ONE)
    cost=2**W["retreat_bits"]*3**W["retreat_signed_trits"]
    retE=prod((L["normalized_gain"] for L in retreat),start=ONE)
    assert retgain*cost==retE
    if links:
        first=links[0]["native"]["renewal"]["source"]["u"]
        last=links[-1]["native"]["renewal"]["target"]["u"]
        assert prod((L["primitive_gain"] for L in links),start=ONE)==F(last,first)
        assert cost<=first*U*err
        # Pay the normalized gain only once: complement frame gain and
        # all normalized gains reconstruct the retreat price exactly.
        comp_frame=prod((L["frame_gain"] for L in links if not L["native"]["renewal"]["frontier_retreat"]),start=ONE)
        all_error=prod((L["normalized_gain"] for L in links),start=ONE)
        assert cost==F(first,last)*comp_frame*all_error
        assert cost<=first*Fp*err<=first*G*V*err
    else:first=last=None;assert cost==1
    # Absolute Gamma-normalized momentum and work budget only on source-distinct prefix.
    impulse=sum((abs(s["impulse"]) for s in steps),F(0))
    work=sum((abs(s["work"]) for s in steps),F(0))
    origin=T["frames"][0]["state"];prefix=stop<T["native"]["distinct_prefix"]["stop"]+1
    if prefix:
        roof=F(4,3)*2**40*origin
        assert impulse<=2*2**40*origin*S
        assert work<=roof*impulse
    # The positive primitive log flux and its squared projection have a
    # source-normalized Gamma price. The larger endpoint controls the
    # absolute log ratio; use min(Q_i,Q_j) for that two-sided pressure.
    weighted_flux_roof=F(0);pressure_roof=F(0);gamma_weights=[]
    for L in links:
        i,j=L["clocks"];a,b=T["frames"][i],T["frames"][j]
        target_weight=b["Q"]/origin
        weight=min(a["Q"],b["Q"])/origin;gamma_weights.append(weight)
        if L["primitive_gain"]>1:
            weighted_flux_roof+=target_weight*b["state"].bit_length()
        pressure_roof+=weight*max(a["state"].bit_length(),b["state"].bit_length())**2
    moment=sum((F(x.bit_length()**2,x) for x in W["states"]),F(0))
    M=W["shell"];moment_cap=shell_moment2(M);assert moment<=moment_cap
    gamma_cap=None
    if prefix:
        assert weighted_flux_roof<=2**40*moment
        assert pressure_roof<=2**41*moment
        gamma_cap=(2**40*moment_cap,2**41*moment_cap)
    args=tuple(L["args"] for L in links)
    vectors=tuple(momentum(a) for a in args)
    weights=tuple(L["native"]["renewal"]["quantum"] for L in links)
    return dict(native=W,link_marks=tuple(L["mark"] for L in links),pole_log_cap=polecap,
                geometric_log_cap=9*S,normalized_log_cap=W["link_log_cap"],error_product=err,
                positive_primitive_product=U,positive_frame_product=Fp,positive_expansion_product=G,
                positive_reserve_release_product=V,retreat_cost=cost,first_primitive=first,
                last_primitive=last,impulse_total=impulse,work_total=work,source_prefix=prefix,
                tensor=stress(vectors,weights),unweighted_tensor=stress(vectors,(1,)*len(vectors)),
                weights=weights,current=first_moment(vectors,(1,)*len(vectors)),
                gamma_current=first_moment(vectors,gamma_weights),gamma_weights=tuple(gamma_weights),
                gamma_tensor=stress(vectors,gamma_weights),gamma_flux_roof=weighted_flux_roof,
                gamma_pressure_roof=pressure_roof,source_moment=moment,
                shell_moment_cap=moment_cap,gamma_tail_cap=gamma_cap)


def _lift(T):
    rows=_native_rows(T["native"]);frames,steps=pole_rows(rows)
    links=tuple(_link(L,rows,frames,steps) for L in T["links"])
    return dict(native=T,frames=frames,steps=steps,links=links)


def curvature_trace(x,n):
    return _lift(adiabatic_trace(x,n))


def curvature_zappa(x,n,M):
    """Native pair lift of bounded rational charge and signed pole motion.
    Parent chronology, exclusion flags, raw/coarse roof and Gamma remain intact.
    """
    Z=adiabatic_zappa(x,n,M);T=_lift(Z["trace"])
    ids={L["clocks"][1]-1:L for L in T["links"]}
    fields=("replenishment_charge","relative_pole_charge")
    labels=tuple((a,b) for a in SIGNS for b in SIGNS)
    keys=("before","after","frozen","transport","motion","absolute","absolute_motion",
          "excluded","within","cross","coarse","roof_debt")
    spectra={f:{s:{k:[[F(0)]*3 for _ in labels] for k in keys} for s in (0,1,2)} for f in fields}
    weights={f:tuple(tuple(ids[k][f] if k in ids and ids[k]["native"]["native"]["native"]["new_sign"]==sig
                           else F(0) for sig in SIGNS) for k in range(n+1)) for f in fields}
    out=[]
    for e in Z["events"]:
        r=e["native"];p=r["native"]["parent"]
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
        out.append(dict(native=e,weights=marks,before=tuple(ids[k]["mark"] if k in ids else None for k in (i,j)),
                        after=tuple(ids[k]["mark"] if k in ids else None for k in (i+1,j+1))))
    for f,A in spectra.items():
        for C in A.values():
            for l in range(4):
                for k in range(3):
                    get=lambda key:C[key][l][k]
                    assert get("motion")==get("after")-get("before")==get("frozen")+get("transport")
                    assert get("frozen")==get("within")+get("cross")==get("within")+get("coarse")+get("roof_debt")
    return dict(native=Z,trace=T,events=tuple(out),weights=weights,spectra=spectra)

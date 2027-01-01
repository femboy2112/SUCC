"""Native equality-case resonance CRT, fixed-source tail, six-cell refinement.

Uncapped source density is NOT a probability law for one Collatz orbit.
Only distinct-window injection transfers the exact finite shell counts.
"""
from fractions import Fraction as F
from math import gcd
from observational_succ.talisman_retrograde_compensation import (
    retrograde_trace, retrograde_history, retrograde_zappa, anchor_offset, SIGNS,
)
from observational_succ.talisman_adelic_convergence import vp
from observational_succ.talisman_causal_machine import nat_address, odd_arrow
from observational_succ.talisman_causal_admittance import BETA, ALPHA, shell_bound


def resonance_cylinder(eta,a,s):
    """Uncapped U>=s equality-case CRT cylinder, distinct from clock cap."""
    if type(s) is not int or s<1:raise ValueError("positive revelation depth")
    A=anchor_offset(eta,a);c=A["depth"]
    if c is None or c<1:raise ValueError("positive finite resonance distance")
    B=2**(a+1);H=3**(c+s)
    b=(2**a-1)*pow(3,-1,B)%B
    h=(-A["rebased_anchor"])%H
    M=B*H;r=(b+B*((h-b)*pow(B,-1,H)%H))%M
    assert r%2 and r%B==b and r%H==h
    assert a>=A["threshold"]+3**c
    return dict(offset=A,c=c,s=s,binary_modulus=B,ternary_modulus=H,
                binary_residue=b,ternary_residue=h,modulus=M,residue=r,
                odd_density=F(2,M),required_clock=c+s,
                live_source_lower=2**a*3**(c+s))


def six_refinement(C):
    """One added binary and ternary digit: six equally sized CRT children."""
    r,M=C["residue"],C["modulus"];B,H=C["binary_modulus"],C["ternary_modulus"]
    D=resonance_cylinder(C["offset"]["old_sign"],C["offset"]["letter"],C["s"]+1)
    rows=[]
    for k in range(6):
        z=r+k*M
        rows.append(dict(residue=z,modulus=6*M,
                         binary_digit=(z//B)%2,ternary_digit=(z//H)%3,
                         relative_mass=F(1,6),deeper_revelation=z%D["modulus"]==D["residue"]))
    assert len({(z["binary_digit"],z["ternary_digit"]) for z in rows})==6
    assert sum(z["deeper_revelation"] for z in rows)==2
    return dict(parent=C,children=tuple(rows),deeper=D,deeper_relative_mass=F(1,3))


def zeta_scalar_bridge():
    """Exact scalar normalization from classical zeta special values, not local dynamics."""
    z2=F(1,6) # zeta(2)/pi^2
    zm=F(-1,12);g=F(-2) # Gamma(-1/2)/sqrt(pi)
    n2,n3=F(1,2),F(1,3)
    assert z2==g*zm==n2*n3
    e2=1/(1-F(1,4));e3=1/(1-F(1,9))
    assert e2*e3==F(3,2)!=6
    return dict(zeta2_over_pi_squared=z2,zeta_minus1=zm,gamma_minus_half_over_sqrt_pi=g,
                completed_2_over_pi=z2,completed_minus1_over_pi=g*zm,
                local_norms=(n2,n3),joint_refinement_mass=n2*n3,
                inverse_joint_mass=1/(n2*n3),euler_factors_at_2=(e2,e3),
                euler_product_2_3=e2*e3)


def density_bound(r,s):
    if type(r) is not int or type(s) is not int or min(r,s)<1:raise ValueError("positive thresholds")
    t=F(1,2**(3**r))
    return F(3,4)*F(1,3**(r+s))*t/(1-t)


def density_certificate(r,s,terms=3):
    """Odd-aperture density interval via disjoint exact-letter cylinders."""
    if type(terms) is not int or terms<1:raise ValueError("positive term count")
    D=density_bound(r,s);partial=F(0)
    for c in range(r,r+terms):
        t=F(1,2**(3**c))
        partial+=F(3,4*3**(c+s))*(t+t*t)/(1-t**3)
    tail=density_bound(r+terms,s)
    assert partial<=D and partial+tail<=D
    return dict(r=r,s=s,terms=terms,lower=partial,upper=partial+tail,coarse=D)


def _progression_count(lo,hi,r,M):
    return (hi-1-r)//M-(lo-1-r)//M


def cylinder_count(lo,hi,r,s):
    """Exact count of positive live uncapped resonance sources in [lo,hi)."""
    if type(lo) is not int or type(hi) is not int or lo<1 or hi<=lo:
        raise ValueError("nonempty positive interval")
    density_bound(r,s);rows=[];total=0
    for a in range(1,(3*(hi-1)+1).bit_length()):
        for eta in SIGNS:
            A=anchor_offset(eta,a);c=A["depth"]
            if c is None or c<r:continue
            C=resonance_cylinder(eta,a,s);M=C["modulus"];b=C["residue"]
            raw=_progression_count(lo,hi,b,M)
            root=(2**a-1)//3 if a%2==0 else None
            removed=int(root is not None and lo<=root<hi and root%M==b)
            count=raw-removed
            assert count>=0
            if count:assert hi>C["live_source_lower"]
            rows.append(dict(cylinder=C,raw=raw,zero_target_removed=removed,count=count))
            total+=count
    # At most one old sign can have positive resonance distance for a given letter.
    assert len(rows)<=max(0,(3*(hi-1)+1).bit_length()-1)
    return dict(lower=lo,upper=hi,r=r,s=s,count=total,rows=tuple(rows))


def resonance_tail(r,s):
    """Distinct-window harmonic tail: source support plus CRT + AC shell cap."""
    density_bound(r,s)
    J=3**r+(3**(r+s)).bit_length()
    assert F(1,2)*density_bound(r,s)<=F(1,2**J)
    assert BETA**8<F(1,2) and ALPHA<BETA
    cap=F(41*J+246,2**J)
    return dict(r=r,s=s,first_shell=J,split_shell=40*J,harmonic_cap=cap,
                primitive_cap=12*cap,gamma_cap_per_origin=2**40*cap)


def primitive_charge(c,U):
    if type(c) is not int or type(U) is not int or min(c,U)<1:raise ValueError("positive live resonance")
    return 2**((3**c-1)//2+U)


def resonance_trace(x,n):
    T=retrograde_trace(x,n);rows=T["native"]["rows"];out=[];weights=[]
    distinct_moment=F(0);distinct_gamma=F(0);live_thresholds={}
    for i,R in enumerate(T["transitions"]):
        u,v=R["parent_source"],R["parent_target"]
        c=R["old_credit"];U=len(R["unlocked_clocks"]);a=R["letter"];eta=R["old_sign"];sig=R["new_sign"]
        eq=R["case"]=="resonance";certificate=None;live=bool(U and v["state"]!=1)
        # Authenticate the complete residual also when equality does not unlock.
        if eq:
            assert eta is not None and c<i and c>=1 and R["offset"]["depth"]==c
            q=u["rails"][SIGNS.index(eta)]
            assert not q["zero"] and q["primitive"] is not None
            b,h,p=q["primitive"];assert h==c
            D=R["offset"]["difference"]//3**c
            assert D%3 and D*3**c==R["offset"]["difference"]
            residual=2**b*p+D
            assert residual==(u["state"]+R["offset"]["rebased_anchor"])//3**c
            depth=None if residual==0 else vp(residual,3)
            assert U==(i-c if depth is None else min(i-c,depth))
            certificate=dict(binary_depth=b,ternary_depth=c,primitive=p,offset_unit=D,
                             signed_residual=residual,residual_depth=depth,unlocked=U,
                             clock_cap=i-c,zero_residual=not residual)
        C=None;E=0;gate=None
        if live:
            assert eq and u["state"]>1 and c>=1
            C=resonance_cylinder(eta,a,U);assert i>=C["required_clock"]
            assert u["state"]%C["modulus"]==C["residue"] and u["state"]>=C["live_source_lower"]
            E=primitive_charge(c,U);gate=resonance_tail(c,U)
            if R["distinct_source_prefix"]:
                distinct_moment+=u["admittance"]*E;distinct_gamma+=u["Q"]*E
                live_thresholds.setdefault((c,U),[F(0),F(0)])
                live_thresholds[(c,U)][0]+=u["admittance"]
                live_thresholds[(c,U)][1]+=u["Q"]
        elif U:
            assert eq and v["state"]==1 and certificate["zero_residual"]
        # Every nonzero terminal-accessible clock has a finite local source life.
        life=[]
        if v["state"]+sig:
            for j in R["new_interval"]:
                z=rows[j]["state"];age=i+1-j
                deadline=j+(z+1).bit_length()-2
                assert 2**(age+1)<=z+1 and i+1<=deadline
                life.append(dict(mark=nat_address((58,i,j)),clock=j,state=z,age=age,deadline=deadline,
                                 newly_unlocked=j in R["unlocked_clocks"]))
        W=tuple(u["admittance"]*E if t==sig else F(0) for t in SIGNS)
        weights.append(W);out.append(dict(mark=nat_address((59,i)),parent=R,residual=certificate,
                    live_revelation=live,formal_unlock=U,charge=E,cylinder=C,tail=gate,
                    lifetime=tuple(life),primitive_charge=u["admittance"]*E,gamma_charge=u["Q"]*E))
    # Exact thresholds, not empirical rates of the orbit.
    for c,s in live_thresholds:
        p=sum(v[0] for (r,k),v in live_thresholds.items() if r>=c and k>=s)
        g=sum(v[1] for (r,k),v in live_thresholds.items() if r>=c and k>=s)
        G=resonance_tail(c,s);assert p<=G["primitive_cap"] and g<=x*G["gamma_cap_per_origin"]
    assert distinct_moment<=2952 and distinct_gamma<=246*2**40*x
    return dict(native=T,origin=x,rows=tuple(out),weights=tuple(weights),
                distinct_primitive_moment=distinct_moment,distinct_gamma_moment=distinct_gamma,
                primitive_moment=sum(r["primitive_charge"] for r in out),
                gamma_moment=sum(r["gamma_charge"] for r in out))


def resonance_history(x,n):
    if type(n) is not int or n<1:raise ValueError("positive length")
    T=resonance_trace(x,n+1);D=retrograde_history(x,n)
    assert T["native"]["transitions"][:n]==D["trace"]["transitions"]
    return dict(native=D,trace=T,origin=x,n=n,lookahead=T["rows"][-1])


def resonance_zappa(T,M):
    """Exponential-charge weighted native RZ; keep signed/coarse/roof debts."""
    Z=retrograde_zappa(T["native"],M);w=T["trace"]["weights"]
    index={m:i for i,m in enumerate(Z["native"]["native"]["native"]["native"]["native"]["native"]["native"]["marks"])}
    labels=((0,0),(0,1),(1,0),(1,1));keys=("before","after","frozen","transport","motion",
       "absolute","absolute_motion","excluded","within","cross","coarse","roof_debt")
    L={s:{k:[[F(0)]*3 for _ in labels] for k in keys} for s in (0,1,2)};events=[]
    for z in Z["events"]:
        p=z["parent"]["parent"]["parent"]["parent"]["parent"]["parent"];pair=p["pair"]
        i,j=(index[m] for m in pair["marks"]);h=p["raw_lag"];g=p["block_lag"]
        old=tuple(w[i][a]*w[j][b] for a,b in labels);new=tuple(w[i+1][a]*w[j+1][b] for a,b in labels)
        events.append(dict(parent=z,before_weight=old,after_weight=new,
              source_resonance=T["trace"]["rows"][i]["mark"],target_resonance=T["trace"]["rows"][j]["mark"]))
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
    os=tuple(sum(t[a] for t in w[:-1]) for a in (0,1))
    ns=tuple(sum(t[a] for t in w[1:]) for a in (0,1))
    for s,B in L.items():
        for l,(a,b) in enumerate(labels):
            for k in range(3):
                assert B["motion"][l][k]==B["after"][l][k]-B["before"][l][k]==B["frozen"][l][k]+B["transport"][l][k]
                assert B["frozen"][l][k]==B["within"][l][k]+B["cross"][l][k]==B["within"][l][k]+B["coarse"][l][k]+B["roof_debt"][l][k]
                assert B["absolute"][l][k]<=os[a]*os[b]
                assert B["absolute_motion"][l][k]<=os[a]*os[b]+ns[a]*ns[b]
    return dict(native=Z,source=T,weights=w,events=tuple(events),spectra=L,old_cap=os,new_cap=ns)

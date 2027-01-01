"""Exact reverse-integer suffix overlap, valuation resonance and marked RZ.

Shared clocks do not imply identical dual integer values. Zero rail
formal credit is preserved but masked from physical/live arithmetic flux.
"""
from fractions import Fraction as F
from observational_succ.talisman_primitive_denominator import (
    capacity_trace, denominator_capacity_history, capacity_zappa, reverse_capacity,
)
from observational_succ.talisman_adelic_convergence import vp
from observational_succ.talisman_causal_machine import nat_address, odd_arrow
from observational_succ.talisman_causal_admittance import BETA, ALPHA, shell_bound

SIGNS=(-1,1)


def anchor_offset(eta,a):
    """New selected terminal anchor transported back one step; exact distance."""
    if eta not in SIGNS or type(a) is not int or a<1:raise ValueError("pole and letter")
    sig=1 if a%2 else -1;num=1+sig*2**a
    assert num%3==0
    t=num//3;threshold=1 if eta==1 else 2
    diff=t-eta
    if a==threshold:assert t==eta;depth=None
    else:
        depth=vp(a-threshold,3)
        assert diff and vp(diff,3)==depth
    return dict(old_sign=eta,new_sign=sig,letter=a,threshold=threshold,
                rebased_anchor=t,difference=diff,depth=depth)


def _poly_tail(r,M):
    return (r**M/(1-r),r**M*(F(M,1)/(1-r)+r/(1-r)**2),
        r**M*(F(M*M,1)/(1-r)+2*M*r/(1-r)**2+r*(1+r)/(1-r)**3))


def retrograde_tail(M=0):
    """Explicit distinct-window logarithmic harmonic cap for sum (2j+3)/x."""
    if type(M) is not int or M<0:raise ValueError("nonnegative lower shell")
    total=F(0)
    for r,k in ((BETA,F(1)),(ALPHA,F(2,3)),(F(27,256),F(1,3))):
        s0,s1,_=_poly_tail(r,M);total+=k*(10*s1+11*s0)
    s0,s1,s2=_poly_tail(F(1,32),M)
    total+=11*s0+43*s1+30*s2
    return 5*total


def path_spectrum(m):
    """Comparison on actual ordered clock positions, unit path graph (not circle).

    Exact inverse-square lag sums and centered-distance Green trace.
    Empty and singleton paths have no nonzero Laplacian eigenvalues.
    """
    if type(m) is not int or m<0:raise ValueError("nonnegative cardinality")
    if m==0:return dict(size=0,unordered_pairs=0,distance_sum=0,
                         rz2=F(0),green_trace=F(0),normalized_trace=F(0))
    dist=m*(m*m-1)//6 # unordered sum of distances
    assert dist==sum(h*(m-h) for h in range(1,m))
    tr=F(dist,m)
    return dict(size=m,unordered_pairs=m*(m-1)//2,distance_sum=dist,
                rz2=sum((F(m-h,h*h) for h in range(1,m)),F(0)),
                green_trace=tr,normalized_trace=tr/(m*m))


def _g(row):
    return tuple(r["credit"] if not r["zero"] else 0 for r in row["rails"])


def retrograde_trace(x,n):
    D=capacity_trace(x,n);rows=D["rows"];w=D["word"];trans=[]
    weights=tuple(tuple(r["admittance"]*g for g in _g(r)) for r in rows)
    distinct=[];seen=set()
    for i,(u,v,a) in enumerate(zip(rows,rows[1:],w)):
        old_sign=SIGNS[0] if u["rails"][0]["credit"] else SIGNS[1] if u["rails"][1]["credit"] else None
        new_sign=1 if a%2 else -1
        c=sum(r["credit"] for r in u["rails"]);cn=sum(r["credit"] for r in v["rails"])
        assert cn>=1 and v["rails"][SIGNS.index(new_sign)]["credit"]==cn
        # At i=0 no earlier clock is accessible, so no old pole selected.
        A=anchor_offset(old_sign,a) if old_sign is not None else None
        lp=cn-1;r=None if A is None else A["depth"]
        O=min(c,lp)
        if A is None:assert c==O==lp==0;case="origin"
        elif r is None:assert lp==c;case="homogeneous"
        elif r<c:assert lp==r;case="retire"
        elif r>c:assert lp==c;case="retain"
        else:
            assert lp>=c
            case="resonance" if c<i else "capped"
        if A is not None:assert O==(c if r is None else min(c,r))
        old_interval=tuple(range(i-c,i));new_interval=tuple(range(i+1-cn,i+1))
        overlap=tuple(sorted(set(old_interval)&set(new_interval)))
        unlocked=tuple(sorted(set(new_interval)-set(old_interval)-{i}))
        retired=tuple(sorted(set(old_interval)-set(new_interval)))
        assert len(overlap)==O and len(retired)==c-O and len(unlocked)==lp-O
        assert cn-c==1+len(unlocked)-len(retired)
        assert not(unlocked and retired)
        if unlocked:assert case=="resonance"
        # Actual integers in the two reverse histories on shared clocks.
        witnesses=[]
        if A is not None:
            z,t=F(old_sign),F(A["rebased_anchor"]);d=t-z;P=H=1
            for j,b in enumerate(reversed(w[i-O:i])):
                z=(2**b*z+1)/3;t=(2**b*t+1)/3;P*=2**b;H*=3
                assert z.denominator==t.denominator==1 and t-z==F(P,H)*d
                witnesses.append(dict(mark=nat_address((56,i,j)),clock=i-j-1,
                                      old=z,new=t,difference=t-z,scale=F(P,H)))
        g0,g1=_g(u),_g(v);lc,ln=sum(g0),sum(g1)
        LO=O if lc and ln else 0
        cross=LO if old_sign!=new_sign else 0;same=LO-cross
        retire=lc-LO;birth=ln-LO
        assert retire>=0 and birth>=0
        variation=sum(abs(b-a) for a,b in zip(g0,g1))
        traffic=retire+birth+2*cross
        assert variation<=traffic<=lc+ln
        charge=3**cross-1
        if cross:assert A["depth"] is not None and 3**cross<=abs(a-A["threshold"])
        assert charge<=a
        y=u["state"];j=y.bit_length()-1
        assert lc<=j+1 and ln<=j+2 and traffic<=2*j+3 and a<=2*j+3
        Y=u["admittance"];Q=u["Q"];assert Y<=F(12,y)
        # Signed vector balance with separate shared-clock cross transfer.
        p0=tuple(retire if old_sign==s else 0 for s in SIGNS)
        p1=tuple(birth if new_sign==s else 0 for s in SIGNS)
        tr=tuple((cross if new_sign==s else 0)-(cross if old_sign==s else 0) for s in SIGNS)
        assert tuple(b-a for a,b in zip(g0,g1))==tuple(b-a+t for a,b,t in zip(p0,p1,tr))
        if y in seen:distinct_flag=False
        else:distinct_flag=len(seen)==i
        seen.add(y)
        row=dict(mark=nat_address((57,i)),clock=i,parent_source=u,parent_target=v,letter=a,
                 old_sign=old_sign,new_sign=new_sign,old_credit=c,new_credit=cn,offset=A,
                 residual_credit=lp,case=case,old_interval=old_interval,new_interval=new_interval,
                 shared_clocks=overlap,unlocked_clocks=unlocked,retired_clocks=retired,
                 overlap_witnesses=tuple(witnesses),old_live=g0,new_live=g1,
                 live_overlap=LO,same_pole_overlap=same,cross_overlap=cross,
                 born=birth,retired=retire,retired_vector=p0,born_vector=p1,transfer_vector=tr,
                 variation=variation,traffic=traffic,cross_charge=charge,
                 primitive_variation=Y*variation,primitive_traffic=Y*traffic,
                 primitive_cross_charge=Y*charge,gamma_variation=Q*variation,
                 gamma_traffic=Q*traffic,gamma_cross_charge=Q*charge,
                 distinct_source_prefix=distinct_flag,shared_path=path_spectrum(LO),
                 raw_shared_path=path_spectrum(O),old_path=path_spectrum(lc),new_path=path_spectrum(ln))
        trans.append(row)
        if distinct_flag:distinct.append(row)
    S=sum((r["primitive_traffic"] for r in distinct),F(0))
    M=min((r["parent_source"]["state"].bit_length()-1)//5 for r in distinct)
    cap=retrograde_tail(M)
    assert S<=12*cap
    assert sum((r["primitive_cross_charge"] for r in distinct),F(0))<=12*cap
    assert sum((r["gamma_traffic"] for r in distinct),F(0))<=2**40*x*cap
    assert sum((r["gamma_cross_charge"] for r in distinct),F(0))<=2**40*x*cap
    return dict(native=D,origin=x,transitions=tuple(trans),weights=weights,
                distinct_length=len(distinct),distinct_M=M,distinct_log_harmonic_cap=cap,
                distinct_primitive_traffic=S,
                primitive_variation=sum((r["primitive_variation"] for r in trans),F(0)),
                primitive_traffic=sum((r["primitive_traffic"] for r in trans),F(0)))


def backwards_native(target,n,last_letter=None):
    """Moving-origin stress family with prescribed final actual target.
    Choose a positive odd integer predecessor avoiding multiples of 3.
    """
    if type(n) is not int or n<1 or target<=1 or target%2==0 or target%3==0:
        raise ValueError("unit positive odd terminal >1, positive length")
    y=target;rev=[]
    for j in range(n):
        candidates=(last_letter,) if j==0 and last_letter is not None else range(1,7)
        for a in candidates:
            p=2**a*y-1
            if p%3==0 and (p//3)%3 and p//3>0:
                u=p//3;assert odd_arrow(u)==(a,y);rev.append(a);y=u;break
        else:raise ValueError("no valid predecessor in requested slice")
    return dict(origin=y,target=target,word=tuple(reversed(rev)))


def retrograde_history(x,n):
    T=retrograde_trace(x,n);D=denominator_capacity_history(x,n)
    assert T["native"]==D["trace"]
    return dict(native=D,trace=T,origin=x)


def retrograde_zappa(T,M):
    """Native PP/RZ with credit admittance and exact frame/weight transport."""
    A=T["native"];Z=capacity_zappa(A,M);w=T["trace"]["weights"]
    index={m:i for i,m in enumerate(Z["native"]["native"]["native"]["native"]["native"]["native"]["marks"])}
    labels=((0,0),(0,1),(1,0),(1,1))
    keys=("before","after","frozen","transport","motion","absolute","absolute_motion",
          "excluded","within","cross","coarse","roof_debt")
    L={s:{k:[[F(0)]*3 for _ in labels] for k in keys} for s in (0,1,2)};ev=[]
    for z in Z["events"]:
        p=z["parent"]["parent"]["parent"]["parent"]["parent"];pair=p["pair"]
        i,j=(index[m] for m in pair["marks"]);h=p["raw_lag"];g=p["block_lag"]
        old=tuple(w[i][a]*w[j][b] for a,b in labels);new=tuple(w[i+1][a]*w[j+1][b] for a,b in labels)
        ev.append(dict(parent=z,before_weight=old,after_weight=new,
                       source_credit_transition=T["trace"]["transitions"][i]["mark"],
                       target_credit_transition=T["trace"]["transitions"][j]["mark"]))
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
    os=tuple(sum(t[a] for t in w[:-1]) for a in (0,1));ns=tuple(sum(t[a] for t in w[1:]) for a in (0,1))
    for s,B in L.items():
        for l,(a,b) in enumerate(labels):
            for k in range(3):
                assert B["motion"][l][k]==B["after"][l][k]-B["before"][l][k]==B["frozen"][l][k]+B["transport"][l][k]
                assert B["frozen"][l][k]==B["within"][l][k]+B["cross"][l][k]==B["within"][l][k]+B["coarse"][l][k]+B["roof_debt"][l][k]
                assert B["absolute"][l][k]<=os[a]*os[b]
                assert B["absolute_motion"][l][k]<=os[a]*os[b]+ns[a]*ns[b]
    return dict(native=Z,source=T,weights=w,events=tuple(ev),spectra=L,old_cap=os,new_cap=ns)

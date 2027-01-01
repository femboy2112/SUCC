"""Reproducible independent literal controls: actual time, cloud, birth and ports."""
from fractions import Fraction as F
from pathlib import Path
from random import Random
import json
import renormalization as R


def literal(x,J,b,c,X):
    """Independent raw replay, no parent compiler, all actual occurrence weights."""
    ys=[x];ks=[];W=[F(x+1)];gamma=[F(1)];ds=[]
    P=Q=1
    for _ in range(J):
        old=ys[-1];y=3*old+1;k=0
        while y%2==0:y//=2;k+=1
        P*=2**k;Q*=3;g=F(P,Q)
        gamma.append(g);W.append(g*(y+1));ds.append(W[-1]-W[-2])
        ys.append(y);ks.append(k)
    Z=sum(W[:-1]);raw=F(0);crit=F(0);charge=F(0);local=F(0);l_total=F(0);low=0
    birth=0;weight=F(1)
    for j in range(J):
        if j and ks[j-1]>=2:birth=j;weight=ds[j-1]
        l_total+=weight
        if (ys[j]+1)%(2**b*3**c)==0:
            raw+=1;crit+=W[j];charge+=gamma[j];local+=weight
            low+=ys[birth]<=X
    tv=sum(abs(w/Z-F(1,J)) for w in W[:-1])/2
    return dict(ys=ys,ks=tuple(ks),W=W,ds=ds,gamma=gamma,raw=raw/J,
                crit=crit/Z,charge=charge/sum(gamma[:-1]),local=local/l_total,
                low=low,tv=tv)


def run():
    rng=Random(202612271152);cohort=rng.sample(range(24001,31000,2),320)
    turns=discharges=rawdeep=0;compared=0;repeat=0;resonant=0;resonant_strict=0;max_k=0
    for x in cohort:
        b=rng.randrange(1,9);c=rng.randrange(0,5);X=32768
        L=literal(x,40,b,c,X);s=R.history(x,40)
        assert (L["ys"],L["ks"],L["W"],L["ds"])==(s["states"],s["word"],s["W"],s["d"])
        z=R.critical(s);q=R.critical_cells(s,b,c);v=R.cloud_census(s,b,c,X)
        assert (L["raw"],L["crit"],L["charge"],L["local"],L["low"],L["tv"])==(
            q["raw"],q["critical"],q["charge"],v["local_mass"],v["low_receiver_count"],z["time_tv"])
        a=R.adelic_vertices(s)
        assert R.suffix_carry(s,7)["source_shifted_residue"]==(x+1)%(2**R.suffix_carry(s,7)["depth2"])
        discharges+=len(a);resonant+=sum(e["resonant"] for e in a)
        resonant_strict+=sum(e["resonant"] and e["c_after"]>e["c_before"]+1 for e in a)
        turns+=40;compared+=1;max_k=max(max_k,max(s["word"]));rawdeep+=v["raw_count"]
        repeat+=len(set(s["states"]))<len(s["states"])
    native=[]
    for h in (1,7,31,55,127,255,10087):
        native.append(R.native_certificate(h,6,2,1,128,True))
    high_carried=R.native_certificate(27,10,2,1,16,True)
    assert high_carried["actual_carried_high_lower"]==10 and high_carried["lattice_lower"]==5
    # Positive varying-source controls whose long receiving rail is actually performed.
    hostile=[]
    for m in (4,8,16,32,64):
        y=5*2**(4*m)-1;x=(4*y-1)//3;J=4*m+1
        s=R.history(x,J)
        assert s["states"][1]==y and s["word"][0]==2 and s["d"][0]==F(2,3)
        z=R.cloud_census(s,2*m,m);q=R.critical_cells(s,2*m,m)
        assert z["raw_count"]==m+1
        assert z["local_mass"]==F(2*(m+1),3+8*m)
        assert q["charge"]==4*F(2,3)**m*(1-F(2,3)**(m+1))/(5-4*F(2,3)**(4*m))
        hostile.append(dict(m=m,source_bits=x.bit_length(),raw=q["raw"],critical=q["critical"],
                            charge=q["charge"],local=z["local_mass"],tv=q["tv"]))
    # Finite exact actual root controls for retrospective memory localization.
    root=[]
    for J in (8,32,96):
        z=R.critical(R.history(1,J))
        root.append(dict(J=J,birth_tv=z["product_tv"],time_tv=z["time_tv"],survival=z["survival"]))
    assert all(root[i]["time_tv"]<root[i+1]["time_tv"] for i in range(len(root)-1))
    # Exact zero-address recharge controls, native complete next generated rail.
    recharge=[]
    for a in range(2,7):
        g=R.OS.zero_quotient_recharge(a);h=g["h"]
        s=R.DG.native_history(h,2,False);clouds=R.rail_clouds(s)
        assert clouds[1]["a"]==a and clouds[1]["t"]==a
        assert s["macro"]["initial_q"]==s["macro"]["q_final"]==0
        recharge.append(dict(a=a,L=g["L"],source_bits=h.bit_length(),
                             outgoing_depth=clouds[1]["a"],carried=s["macro"]["executed_carry"]))
    # Prime support outside 5,7,11,13 is read exactly, not inferred from phase.
    prime=[]
    for k in (2,4,8,16,32,64,128):
        x=(2**k-1)//3
        e=R.adelic_vertices(R.history(x,1))[0]
        prime.append({key:e[key] for key in ("k","r","v2","v3","unit","prime_caps","unread_prime_part")})
    # Independent exhaustive source lattice counts for receiver cap, no orbit claim.
    lattice_cases=0
    for X in (1,9,31,100,511):
        for b in range(1,8):
            for c in range(5):
                observed=0
                for y in range(1,X+1,2):
                    z=y
                    while True:
                        observed+=(z+1)%(2**b*3**c)==0
                        if (3*z+1)%4==0:break
                        z=(3*z+1)//2
                assert observed==R.receiver_lattice_bound(X,b,c)["exact_lattice"]
                lattice_cases+=1
    ex=R.history(7,5,True)
    return dict(holdout=dict(count=compared,turns=turns,vertices=discharges,deep=rawdeep,
                            repeat_seen=repeat,resonant=resonant,resonant_strict=resonant_strict,resonant_equal=resonant-resonant_strict,max_rank=max_k),
                native=native,high_carried=high_carried,hostile=hostile,root=root,recharge=recharge,
                prime=prime,lattice_cases=lattice_cases,example=dict(
                    cells=R.critical_cells(ex,2,1),cloud=R.cloud_census(ex,2,1,12),
                    suffix=R.suffix_carry(ex,3,True),tails=R.local_cloud_tail(ex,2,1),
                    moment=R.cloud_moment(ex),jets=[R.jet_memory(ex,m) for m in (1,2,4,16)]))

if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True,default=str))

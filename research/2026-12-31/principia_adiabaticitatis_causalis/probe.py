"""Exact binary-exit/renewal receipts, moving-origin controls and marked RZ."""
import sys,json,argparse,hashlib,random
from fractions import Fraction as F
from itertools import product
from observational_succ.talisman_causal_adiabaticity import *
from observational_succ.talisman_causal_adiabaticity import _native_rows
from observational_succ.talisman_causal_machine import odd_arrow
sys.set_int_max_str_digits(0)

def cv(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [cv(v) for v in x]
    return x
def enc(x):return json.dumps(cv(x),sort_keys=True,separators=(",",":"))
def dig(x):return hashlib.sha256(enc(x).encode()).hexdigest()

def independent(T):
    """Direct raw accelerated word and normalized signed rail from source."""
    rows=_native_rows(T["native"]);x=rows[0]["state"];P=1;H=1;states=[x];scales=[F(1)];w=[]
    for r in rows[1:]:
        a,x=odd_arrow(x);P*=2**a;H*=3
        assert x==r["state"] and (P,H)==(r["P"],r["H"])
        states.append(x);scales.append(F(P,H));w.append(a)
    for L in T["links"]:
        B=L["native"]["native"];i,j=B["i"],B["j"]
        A=scales[i+1]*(states[i+1]+B["old_sign"]);C=scales[j+1]*(states[j+1]+B["new_sign"])
        z=C/A;Q=L["renewal"];assert (z.numerator,z.denominator)==(Q["N"],Q["D"])
        # Independent first exit: actual 2-adic distance to the fixed signed
        # reference predicts the entire repeated-letter run before mismatch.
        p=vp(states[i+1]+B["old_sign"],2);lam=1 if B["old_sign"]==1 else 2
        m=(p-1)//lam;ell=i+1+m
        assert (ell,m)==(L["exit"]["exit_clock"],len(L["exit"]["matched"]))
        assert all(a==lam for a in w[i+1:ell]) and w[ell]!=lam and ell<=j
        assert L["exit"]["beta"]==vp(scales[i+1].numerator,2)+p
        assert Q["quantum"]<=L["log_budget"]["cap"]
        assert F(3)**Q["source"]["d"]*(rows[0]["state"]+1)>=2**(i+1)
        assert F(3)**Q["target"]["d"]*(rows[0]["state"]+1)>=2**(j+1)
    return len(w)


def run(quick,full):
    C={};details=[];stats=dict(traces=0,links=0,retreats=0,stalls=0,forward=0,
                              negative_shifts=0,positive_shifts=0,unit_numerator_gap=0,
                              binary_reference_plus=0,binary_reference_minus=0,
                              matched_runs=0,actual_heads=0)
    def rec(kind,data,detail=None):
        h=dig(data);a=C.setdefault(kind,[0,hashlib.sha256()])
        a[0]+=1;a[1].update(bytes.fromhex(h))
        if full:print(enc(dict(kind=kind,digest=h,record=data)))
        if detail is not None:details.append(dict(kind=kind,digest=h,summary=detail))
    def trace(x,n,kind,detail=False):
        T=adiabatic_trace(x,n);N=independent(T);stats["traces"]+=1;stats["links"]+=len(T["links"])
        for L in T["links"]:
            Q=L["renewal"];B=L["native"]["native"]
            stats["retreats"]+=Q["frontier_retreat"]>0
            stats["stalls"]+=Q["ternary_advance"]==0
            stats["forward"]+=Q["ternary_advance"]>0
            stats["negative_shifts" if Q["rho"]<0 else "positive_shifts"]+=1
            stats["unit_numerator_gap"]+=abs(Q["numerator_gap"])==1
            stats["binary_reference_plus" if L["exit"]["reference"]==1 else "binary_reference_minus"]+=1
            stats["matched_runs"]+=bool(L["exit"]["matched"]);stats["actual_heads"]+=L["native"]["actual_in_head"]
        rec(kind,T,dict(origin=x,n=n,checked_arrows=N,window=T["distinct_prefix"],
             links=[dict(i=L["native"]["native"]["i"],j=L["native"]["native"]["j"],
                         renewal=L["renewal"],exit=L["exit"],log_budget=L["log_budget"],
                         bottleneck=L["bottleneck"]) for L in T["links"]]) if detail else None)
        return T
    # Independent gcd-reduction checks, including arbitrary nonnative
    # homogeneous or decreasing-beta controls, never marked as live.
    for b,d,u,B,D,V in product(range(2 if quick else 3),range(-1,2),(1,5),range(2 if quick else 3),range(-1,2),(1,7)):
        x=F(2**b*u)*F(3)**(-d);y=F(2**B*V)*F(3)**(-D)
        Q=renewal_fraction(factor_normalized(x),factor_normalized(y));z=y/x
        assert (z.numerator,z.denominator)==(Q["N"],Q["D"])
        rec("rational_controls",Q)
    triple=133554870028580552267027101660698150873
    retreat=268932414164392776572772172233326412733
    T=trace(triple,10,"discovery_trace",True);R=trace(retreat,109,"discovery_trace",True)
    for x in range(1,16 if quick else 128,2):trace(x,16,"small_trace")
    rng=random.Random(202612310139)
    for _ in range(4 if quick else 96):trace(rng.getrandbits(128)|1,64,"holdout_trace")
    for lo,hi in ((0,109),(18,109),(29,109),(106,109),(108,109)):
        W=tail_window(R,lo,hi);S=set(W["links"]);v=[]
        for D in (1,3,128,10**15,10**35):
            got=sum(L["renewal"]["D"]<=D for L in R["links"] if L["mark"] in S)
            cap=threshold_count(W,D);assert got<=cap
            v.append(dict(D=D,observed=got,cap=cap))
        rec("threshold_windows",dict(window=W,counts=v))
    for k in ((1,10**6) if quick else (1,10**6,10**12)):
        a=moving_alias(retreat,109,k);independent(a["alias"])
        q=a["original"]["links"][-1]["renewal"];r=a["alias"]["links"][-1]["renewal"]
        assert q["frontier_retreat"]==r["frontier_retreat"]==1
        rec("moving_alias",a,dict(k=k,shift=a["shift"],before=q["rho"],after=r["rho"],
                                  old_D=q["D"],new_D=r["D"]))
    for x,n in ((triple,10),(1,6)) if quick else ((triple,10),(1,6),(18207,16)):
        rec("marked_zappa",adiabatic_zappa(x,n,6))
    assert stats["retreats"] and stats["forward"] and stats["unit_numerator_gap"]
    print(enc(dict(quick=quick,stats=stats,records=sum(v[0] for v in C.values()),
                   categories={k:dict(count=v[0],sha256=v[1].hexdigest()) for k,v in C.items()},details=details)))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--quick",action="store_true");p.add_argument("--full",action="store_true");a=p.parse_args();run(a.quick,a.full)

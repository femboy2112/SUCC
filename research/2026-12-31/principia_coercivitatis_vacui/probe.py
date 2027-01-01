"""Exact rational compact/full replay of fixed-origin recharge."""
import argparse,json,sys
from dataclasses import asdict,is_dataclass
from hashlib import sha256
from itertools import product
sys.set_int_max_str_digits(0)
from observational_succ.talisman_vacuum_coercivity import *
from observational_succ.talisman_spectral_relaxation import centered_edge,silent_alias,silent_parameter

def cv(x):
    if isinstance(x,F):return str(x)
    if is_dataclass(x):return cv(asdict(x))
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [cv(v) for v in x]
    return x
def digest(x):return sha256(json.dumps(cv(x),sort_keys=True,separators=(",",":")).encode()).hexdigest()
def summary(T):
    P=T["primitive"];H=T["lanes"]
    return dict(length=len(T["charges"]),terminal=T["source"]["e"][-1]+1,merger=T["first_merger"],
                b0=T["initial_depth"],B=T["envelope_constant"],charge=H["charge_total"],
                harmonic=H["harmonic_total"],oil=T["oil_limit_interval"],oil_tail=T["oil_tail"],
                gamma=T["gamma"],primitive=dict(length=P["length"],eta=P["weighted_eta"],w=P["weighted_w"],
                distinct=P.get("distinct"),reciprocal_cap=P.get("eta_upper")),
                abel=[abel_window(T,t) for t in (F(1,2),F(9,10),F(99,100))],
                zeta=[integer_dirichlet(T,p) for p in (2,3)],digest=digest(T))
def run(full):
    normal=[];aliases=[];delayed=[];arrows=[];references=[]
    for x,n in [(x,n) for x,n in product((1,3,27,703,6171,10087),(12,32))]+[(12345,64),(99991,128),(837799,128),(670617279,128)]:
        T=native_coercivity(x,n);R=weighted_rz(T,4,3);S=rebase_compare(T,n//2,F(9,10))
        r=dict(seed=x,**summary(T),rz=dict(unweighted=R["native"]["motion"]["signed_current"],
                 weights=R["mass"],current=R["signed_current"],excluded=R["excluded"],remaining=R["remaining"],
                 purity=(R["purity_before"],R["purity_after"]),digest=digest(R)),
               rebase=dict(cut=S["cut"],root=S["root"],absolute=S["absolute"],local=S["local"],
                 debt=S["shift_debt"],debt_tail=S["shift_tail_upper"],digest=digest(S)))
        if full:r.update(history=T,weighted_rz=R,rebasing=S)
        normal.append(r)
    for n,d,c in ((4,2,1),(8,4,3),(16,8,4),(32,8,4),(64,4,3)):
        G=growing_alias(n,d,c);V=silent_alias(n,d,c);T=native_coercivity(V["source"],n);Z=weighted_rz(T,d,c)
        assert G["rz"]["native"]["motion"]["purities"]==Z["native"]["motion"]["purities"]
        r=dict(turns=n,aperture=(d,c),growth_seed=G["seed"],vacuum_seed=V["source"],
               growth=summary(G["history"]),vacuum=summary(T),same_pair_purities=True,
               pair_current=(G["rz"]["signed_current"],Z["signed_current"]),
               digest=digest((G,V,T,Z)))
        if full:r.update(growing=G,vacuum_full=V,vacuum_charge=T,vacuum_rz=Z)
        aliases.append(r)
    for k in (4,5,8):
        L=silent_parameter(k);x=2**(L+1)-1;n=L+2+k;T=native_coercivity(x,n)
        event=next(e for e in T["source"]["source"]["edges"] if e[0]==L+1)
        assert event[14]==k
        r=dict(R=k,L=L,lag_one_pulse=event[14],**summary(T))
        if full:r["history"]=T
        delayed.append(r)
    # Independent direct raw integer source check for every odd source in
    # the parent's finite basin: one arrow only, no forward trajectory oracle.
    for x in range(1,4096,2):
        t=3*x+1;a=(t&-t).bit_length()-1;y=t>>a;z=centered_edge(x)
        assert (a,y)==(z["letter"],z["y"])
        if x>1 and y>1:
            b=((x-1)&-(x-1)).bit_length()-1;B=((y-1)&-(y-1)).bit_length()-1
            r=a+B-b;assert r==z["recharge"]
            assert F(2)**r*F(y,2**B)/F(x,2**b)==F(3*x+1,x)
        bplus=((x+1)&-(x+1)).bit_length()-1
        k=max(0,bplus-2);X=x;path=[]
        for i in range(k):
            E=centered_edge(X,i)
            assert E["status"]=="live" and E["recharge"]==1
            path.append(E);X=E["y"]
        exit=centered_edge(X,k)
        assert exit["status"]!="live" or exit["recharge"]!=1
        arrows.append(dict(arrow=z,unit_run=k,unit_path=path,unit_exit=exit))
    for n in (8,32,128,256):
        B=oily_bbp_reference(n)
        r=dict(cutoff=n,finite_part=B["finite_part"],scaled_last=B["scaled_last"],digest=digest(B))
        if full:r["source"]=B
        references.append(r)
    t=dict(native=normal,aliases=aliases,delayed=delayed,reference=references,
           one_arrow=dict(sources=len(arrows),digest=digest(arrows)))
    if full:t["one_arrow_full"]=arrows
    return cv(t)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(json.dumps(run(a.full),sort_keys=True,indent=2))

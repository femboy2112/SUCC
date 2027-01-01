"""Exact compact/full replay of Gamma births, temporal carry, and RZ/PP."""
from collections import Counter
from fractions import Fraction
from dataclasses import asdict,is_dataclass
from hashlib import sha256
import argparse,json,sys
sys.set_int_max_str_digits(0)
from observational_succ.talisman_horizon_reconstruction import *
from observational_succ.talisman_riemann_zappa import native_atlas
from observational_succ.talisman_perfect_bridge import Tree,tree_cut,phase_purity,tree_rows
from observational_succ.talisman_entanglement import silent_parameter

def cv(x):
    if isinstance(x,Fraction):return str(x)
    if is_dataclass(x):return cv(asdict(x))
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [cv(v) for v in x]
    return x

def digest(x):return sha256(json.dumps(cv(x),sort_keys=True,separators=(",",":")).encode()).hexdigest()

def run(full=False,levels=(1,2,3,4,5),epochs=(6,7,9)):
    pads=[];layers=[]
    for ell in levels:
        P=birth_pad(ell);D=P["deck"];stats=pad_statistics(D,Counter(r["pad"] for r in P["rows"]))
        assert stats["charge"]==1
        a=dict(ell=ell,clocks=P["clocks"],deck=D.moduli,charge=stats["charge"],rows=len(P["rows"]),
               born=P["total"].ratio,source_digest=digest(P["source"]),rail_digest=digest(P["rows"]),
               gamma_digest=digest((P["left"],P["right"],P["total"])))
        if full:a["payload"]=P
        pads.append(a)
        # Actual fine-code pure carry spectrum, new local dimension three.
        L=layer_geometry(ell-1)
        b={k:v for k,v in L.items() if k!="rows"};b["rail_digest"]=digest(L["rows"])
        if full:b["rows"]=L["rows"]
        layers.append(b)
    native={}
    for m in epochs:
        n=native_atlas(m);data={}
        for chart in (False,True):
            T=native_report_step(n,completed=chart)
            r=[t["transport"] for t in T]
            a=dict(cells=len(r),marks=sum(t["N"] for t in r),boundary_marks=len(r),
                mergers=sum(t["mergers"] for t in r),splits=sum(t["splits"] for t in r),
                complete_current=sum(t["complete_current"] for t in r)/len(r),
                excluded_current=sum(t["excluded_current"] for t in r)/len(r),
                remaining_current=sum(t["remaining_current"] for t in r)/len(r),
                digest=digest(T))
            if full:a["transports"]=T
            data["completed" if chart else "raw"]=a
        native[m]=dict(B=n.raw.B,L=n.raw.L,M=n.raw.M,H=n.raw.H,source_digest=digest(n),charts=data)
        if full:native[m]["source"]=n
    pp=[]
    for x in (1,3,27,703,10087):
        T=lag_one(x,96)
        witnesses=tuple(masked_branch(T["states"][i],h,i,x) for i in range(min(16,len(T["letters"]))) for h in range(9))
        channels=tuple((e[0],correction_capacity(e[-1],2,4),correction_capacity(e[-1],3,4),bipolar_volume(e[-1],4,5)) for e in T["edges"] if e[-1])
        A=sum(z[1]["valuation"] for z in channels);B=sum(z[2]["valuation"] for z in channels)
        assert (A,B)==(T["recharge"],-T["signed_loss"])
        r=dict(source=x,edges=len(channels),recharge=A,signed_loss=-B,mask_count=len(witnesses),
               source_digest=digest(T),mask_digest=digest(witnesses),channel_digest=digest(channels))
        if full:r.update(tape=T,witnesses=witnesses,channels=channels)
        pp.append(r)
    silent=[]
    for R in (2,3,4,5,8):
        L=silent_parameter(R);x=2**(L+1)-1;T=lag_one(x,L+2+R);e=T["edges"][L+1]
        C=correction_capacity(e[-1],2,4);assert C["valuation"]==R
        r=dict(R=R,L=L,rank=vp(e[9],2),kernel=C["channel"]["kernel"],censored=C["censored"],volume=bipolar_volume(e[-1],4,5),digest=digest(T))
        if full:r["tape"]=T
        silent.append(r)
    return cv(dict(pads=pads,layers=layers,native=native,ping_pong=pp,silent=silent))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");p.add_argument("--levels",nargs="+",type=int,default=(1,2,3,4,5));p.add_argument("--epochs",nargs="+",type=int,default=(6,7,9));a=p.parse_args()
    print(json.dumps(run(a.full,a.levels,a.epochs),sort_keys=True,indent=2))

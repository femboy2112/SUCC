"""Deterministic exact centered vacuum, recharge and spectral receipts."""
import argparse,json,sys
from dataclasses import asdict,is_dataclass
from hashlib import sha256
from itertools import product
sys.set_int_max_str_digits(0)
from observational_succ.talisman_spectral_relaxation import *

def cv(x):
    if isinstance(x,F):return str(x)
    if is_dataclass(x):return cv(asdict(x))
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [cv(v) for v in x]
    if isinstance(x,(set,frozenset)):return [cv(v) for v in sorted(x)]
    return x
def digest(x):return sha256(json.dumps(cv(x),sort_keys=True,separators=(",",":")).encode()).hexdigest()

def run(full):
    B=certify_basin(4095,256);assert B["certified"]
    records=[];silent=[];alias=[];runs=[]
    for x,n in [(x,n) for x,n in product((1,3,27,703,10087,6171),(12,32))]+[(12345,32),(99991,128)]:
        T=native_relaxation(x,n);H=hitting_certificate(T["e"],T["f"],B)
        P=spectral_power(T["e"],T["f"]);D=spectral_power(T["delta"],T["g"])
        L=lag_relaxation(T["e"],T["f"],1);R=vacuum_rz(T["e"],T["f"],4,3)
        F0=valuation_bound(T);V=vacuum_run(x)
        Z=R["motion"];first=next((i for i,z in enumerate(T["e"]) if z<4096),None)
        r=dict(seed=x,turns=n,terminal=T["e"][-1]+1,vacuum_run=V,live_edges=T["live_edges"],
               centered_recharge=T["centered_recharge"],centered_loss=T["centered_loss"],pp_recharge=T["pp_recharge"],skew=T["skew"],
               energy=T["state_energy"],transverse_energy=T["delta_energy"],spectral_power_digest=digest((P,D)),
               signed_lag_energy=L["total"],rz=dict(purities=Z["purities"],mergers=Z["mergers"],splits=Z["splits"],lag1=R["lag1"],
                   complete=Z["signed_current"],excluded=Z["excluded_current"],remaining=Z["remaining_current"],remaining_lag1=R["remaining_lag1"]),
               basin_certificate=H,first_basin_observed=first,valuation=F0,digest=digest((T,H,P,D,L,R,F0)))
        if full:r.update(history=T,state_power=P,delta_power=D,lag=L,rz_full=R)
        records.append(r)
    for k in (4,5,8):
        L=silent_parameter(k);x=2**(L+1)-1;n=L+2+k
        T=native_relaxation(x,n);P=spectral_power(T["e"],T["f"])
        edge=next(e for e in T["source"]["edges"] if e[0]==L+1)
        assert edge[14]==k
        r=dict(R=k,L=L,turns=n,lag_one_pulse=edge[14],centered_recharge=T["centered_recharge"],
               skew=T["skew"],energy=T["state_energy"],transverse_energy=T["delta_energy"],
               digest=digest((T,P)))
        if full:r.update(history=T,state_power=P)
        silent.append(r)
    for n,d,c in ((4,4,3),(8,4,3),(16,8,4),(32,8,4)):
        T=silent_alias(n,d,c)
        r=dict(source=T["source"],terminal=T["terminal"],turns=n,aperture=(d,c),
               signed_drive=T["history"]["state_energy"]["signed_sum"],
               vacuum_run=vacuum_run(T["source"])["run"],all_reports_vacuum=True,digest=digest(T))
        if full:r["payload"]=T
        alias.append(r)
    for b,u in product((3,4,8,9,16,17,32,33),(1,5)):
        runs.append(vacuum_run(1+2**b*u))
    V=vacuum_reference(64)
    summary=dict(native=records,silent=silent,aliases=alias,runs=runs,
                 basin=dict(bound=B["bound"],cap=B["cap"],seeds=len(B["rows"]),max_turns=B["max_turns"],failures=B["failures"],digest=digest(B)),
                 floors=survivor_floors(4095),vacuum=dict(rows=len(V["rows"]),digest=digest(V)))
    if full:summary.update(basin_full=B,vacuum_full=V)
    return cv(summary)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(json.dumps(run(a.full),sort_keys=True,indent=2))

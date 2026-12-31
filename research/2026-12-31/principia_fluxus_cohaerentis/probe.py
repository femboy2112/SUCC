"""Complete exact temporal spectrum, authentic Gamma and hostile native replays."""
from collections import Counter
from fractions import Fraction
from dataclasses import asdict,is_dataclass
from hashlib import sha256
import argparse,json,sys
sys.set_int_max_str_digits(0)
from observational_succ.talisman_carry_coherence import *
from observational_succ.talisman_perfect_bridge import phase_purity

def cv(x):
    if isinstance(x,Fraction):return str(x)
    if is_dataclass(x):return cv(asdict(x))
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [cv(v) for v in x]
    return x

def digest(x):return sha256(json.dumps(cv(x),sort_keys=True,separators=(",",":")).encode()).hexdigest()

def run(full=False,epochs=(6,7,9),levels=(1,2,3,4,5)):
    births=[]
    for ell in levels:
        P=chronological_pad(ell);r=P["rows"]
        a=dict(ell=ell,clocks=[z.end for z in P["births"]],labels=len(r),
               source_digest=digest(P["tower"]),rail_digest=digest(r),
               section_mismatches=sum(z["pad"]!=z["old_pad"] for z in r),
               total_phase_digest=digest([z["phase"] for z in r]))
        if full:a["payload"]=P
        births.append(a)
    temporal=[]
    for ell in (2,4,8,12,20,32):
        for label,R in (("prefix",tuple(range(ell//2))),
                        ("alternating",tuple(range(0,ell,2))),
                        ("middle",tuple(range(ell//4,3*ell//4)))):
            S=temporal_spectrum(ell,R,enumerate_weights=False)
            temporal.append(dict(case=label,**{k:v for k,v in S.items() if k!="weights"}))
    # Boundary labels in noncontiguous chronological partitions are exactly
    # the respective coordinate crossings, not the count of chronological jumps.
    phases=[]
    for ell in (2,3,4):
        d=eisenstein_deck(ell)
        for c in (0,1,-1,3):
            rows=digit_tensor_rows(ell,c)
            for k in range(ell+1):
                P=phase_prefix(ell,k,c)
                assert phase_purity(rows,range(k),d.moduli[0])==P["purity"]
                x={z:w for z,w in P.items() if z not in ("rows","sectors","weights")}
                x["weight_histogram"]=Counter(P["weights"])
                x["rail_digest"]=digest(P["rows"])
                if full:x["rows"]=P["rows"]
                phases.append(x)
    native=[]
    for m in epochs:
        N=native_carry_pairs(m,4)
        C=Counter();zero=0
        for r in N["rows"]:
            state=tuple(next(z["outgoing"] for z in reversed(r["rail"]) if z["coordinate"]==k) for k in (0,1))
            C[state]+=1;zero+=int(r["secret"][0]==r["pad"][0]==0)
        n=len(N["rows"]);assert zero==n and n>0
        charge=F(16*sum(z*z for z in C.values()),n*n);assert charge>=4
        x=dict(epoch=m,selected_pairs=n,collapsed=zero,occupied=len(C),charge=charge,
               counts=C,rail_digest=digest(N["rows"]),source_digest=digest(N["source"]))
        if full:x["payload"]=N
        native.append(x)
    pp=[]
    for x in (1,3,27,703,10087):
        P=pp_carry_current(x,96,3);T=P["transport"]
        r=dict(source=x,edges=len(P["rows"]),rail_digest=digest(P["rows"]),source_digest=digest(P["tape"]),
               complete_current=T["complete_current"] if T else None,
               purity=T["purities"] if T else None,mergers=T["mergers"] if T else 0,splits=T["splits"] if T else 0)
        if full:r["payload"]=P
        pp.append(r)
    return cv(dict(transition=transition(),births=births,temporal=temporal,phases=phases,native=native,ping_pong=pp,
                   separator=separator_information(100,20,30)))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");p.add_argument("--epochs",nargs="+",type=int,default=(6,7,9));p.add_argument("--levels",nargs="+",type=int,default=(1,2,3,4,5));a=p.parse_args()
    print(json.dumps(run(a.full,a.epochs,a.levels),sort_keys=True,indent=2))

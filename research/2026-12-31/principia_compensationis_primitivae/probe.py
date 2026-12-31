"""Exact native CUCC primitive pair, resonance, CRT and spectral receipts."""
import argparse,json,sys
from dataclasses import asdict,is_dataclass
from hashlib import sha256
from itertools import product
from collections import Counter
sys.set_int_max_str_digits(0)
from observational_succ.talisman_primitive_compensation import *
from observational_succ.talisman_spectral_relaxation import certify_basin,silent_parameter

def cv(x):
    if isinstance(x,F):return str(x)
    if is_dataclass(x):return cv(asdict(x))
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [cv(v) for v in x]
    return x
def digest(x):return sha256(json.dumps(cv(x),sort_keys=True,separators=(",",":")).encode()).hexdigest()
def summary(T):
    return dict(turns=len(T["edges"]),terminal=T["states"][-1]["x"],merger=T["first_merger"],
                joint=T["live_summary"],raw_primitive_max=max(z["pair_max"] for z in T["edges"]),
                cases=dict(Counter(z["coercive_case"] for z in T["edges"])),
                resonance=dict(Counter((s,r["case"]) for z in T["edges"] for s,r in enumerate(z["resonance"]))),
                caps=tuple(truncated_spectrum(T,K) for K in (4,64,512)),digest=digest(T))
def run(full):
    B=certify_basin(4095,256);assert B["certified"]
    native=[];aliases=[];resonances=[];macros=[];silent=[];arrows=[];fibres=[]
    for x,n in [(x,n) for x,n in product((1,3,27,233,703,6171),(12,32))]+[(10087,64),(99991,128),(837799,128),(670617279,128)]:
        T=native_compensation(x,n);Z=joint_zappa(T,18);H=primitive_hitting(T,B)
        minus=harmonic_lanes(T["rminus"]);plus=harmonic_lanes(T["rplus"])
        r=dict(seed=x,**summary(T),hitting=H,
               zappa=dict(purity=Z["purity"],debt=Z["debt"],spectrum=Z["spectrum"],
                          excluded=Z["excluded"],remaining=Z["remaining"],digest=digest(Z)),
               oily=dict(harmonic=(minus["harmonic_total"],plus["harmonic_total"]),defect=(minus["finite_part"],plus["finite_part"]),digest=digest((minus,plus))))
        if full:r.update(history=T,rz=Z,harmonic_minus=minus,harmonic_plus=plus)
        native.append(r)
    for x,n,M in ((27,12,6),(703,24,12),(6171,32,18),(10087,32,30),(837799,64,18)):
        A=alias(x,n,M,3);T=A["history"];S=A["lifted"]
        X=joint_zappa(T,M);Y=joint_zappa(S,M)
        assert X["reports"]==Y["reports"] and X["spectrum"]==Y["spectrum"]
        r=dict(seed=x,lifted=A["alias"],turns=n,modulus=M,step=A["step"],same_reports=True,
               primitive_max=(max(z["pair_max"] for z in T["edges"]),max(z["pair_max"] for z in S["edges"])),
               digest=digest((A,X,Y)))
        if full:r.update(history=A,zappa=(X,Y))
        aliases.append(r)
    for k,sign in product((2,3,8,16,32,64),(-1,1)):
        E=resonance_family(k,sign);r=dict(depth=k,sign=sign,seed=E["source"]["x"],target=E["target"]["x"],
                 resonance=E["resonance"][0 if sign==-1 else 1],digest=digest(E))
        if full:r["edge"]=E
        resonances.append(r)
    for b,k in ((1,2),(3,8),(5,16),(27,32),(11,64)):
        E=rail_macro(b,k);r=dict(mantissa=b,depth=k,source=E["source"],target=E["target"],turns=E["turns"],digest=digest(E))
        if full:r["macro"]=E
        macros.append(r)
    for k in (4,5,8):
        L=silent_parameter(k);x=2**(L+1)-1;n=L+2+k;T=native_compensation(x,n)
        event=next(e for e in T["source"]["source"]["edges"] if e[0]==L+1);assert event[14]==k
        r=dict(R=k,L=L,pulse=event[14],**summary(T))
        if full:r["history"]=T
        silent.append(r)
    case_count=Counter();sharp=F(0);witness=[]
    def independent(z):
        if not z:return None
        b=d=0
        while z%2==0:z//=2;b+=1
        while z%3==0:z//=3;d+=1
        return b,d,z
    for x in range(1,8192,2):
        E=edge(x);a,y=odd_arrow(x)
        for z,S in ((x,E["source"]),(y,E["target"])):
            assert (independent(z-1),independent(z+1))==(S["minus"],S["plus"])
        case_count[E["coercive_case"]]+=1
        ratio=F(x-1,E["pair_max"])
        if ratio>sharp:sharp=ratio;witness=[x]
        elif ratio==sharp:witness.append(x)
        arrows.append(E)
    assert sharp==8 and 233 in witness
    # Independent finite CRT census on one full period (terminal excluded).
    for x,M in product(range(3,64,2),(6,12)):
        r=report(x,M);A=join_reports(*r,M);L=A["modulus"]
        z=tuple(y for y in range(1,L+1,2) if report(y,M)==r)
        assert z==(A["residue"] or L,)
        fibres.append(dict(source=x,M=M,period=L,report=r,solutions=z))
    result=dict(native=native,aliases=aliases,resonance=resonances,macros=macros,silent=silent,
                basin=dict(bound=B["bound"],max_turns=B["max_turns"],origins=len(B["rows"]),digest=digest(B)),
                arrows=dict(count=len(arrows),cases=dict(case_count),sharp=sharp,witnesses=witness,digest=digest(arrows)),
                fibres=dict(count=len(fibres),digest=digest(fibres)))
    if full:result.update(basin_full=B,arrows_full=arrows,fibres_full=fibres)
    return cv(result)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(json.dumps(run(a.full),sort_keys=True,indent=2))

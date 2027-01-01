"""Deterministic exact holdouts for factorized native Hermitian lag transport."""
import argparse,hashlib,json,sys
from dataclasses import asdict
from fractions import Fraction as F
from random import Random
from observational_succ.talisman_factorization import (
    factor_rail,formal_hyperbolic,gauge_debt_bound,lifted_norm,child_lag,
    native_intertwiner,row_inner,rectangular_control,nonreturn_control,
)
from observational_succ.talisman_pascal_growth import native_ladder,native_pair,return_profile
from observational_succ.talisman_overlap import Overlap,certified_bank,aperture
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_history import seam_control
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_existential import origin_ledger
from observational_succ.talisman_coherence import exact_origin
from observational_succ.talisman_logarithm import log_transport

if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)

def unpack(x):
    if hasattr(x,"__dataclass_fields__"):return unpack(asdict(x))
    if isinstance(x,dict):return {k:unpack(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [unpack(v) for v in x]
    return x

def digest(x):
    return hashlib.sha256(json.dumps(unpack(x),sort_keys=True,separators=(",",":"),default=str).encode()).hexdigest()

def card(I):
    return {"order":I.order,"signed":I.signed,"active":(I.active_rows,I.active_cols),
            "rank_bound":I.rank_bound,"frob_sq":(I.forward_frobenius_sq,I.symmetric_frobenius_sq),
            "bound_sq":(I.forward_bound_sq,I.symmetric_bound_sq),"cells":len(I.cells)}

def native(X,full):
    o=Overlap.replay(certified_bank(X));d=2;M=16**d
    actual=source_states(o);assert exact_origin(o)==actual[0]
    seam,idx=seam_control(o);lock=literal_force_lock(o,M,X//8)
    port=max(o.ports,key=lambda p:p.order)
    profiles=tuple(return_profile(o,h) for h in range(1,o.N))
    exc=tuple(h for h,p in enumerate(profiles,1) if h<=o.N//M or 3*sum(v for _,_,v in p)>=len(p))
    rails=(factor_rail(o.N-1,F(1,2)),factor_rail(o.N-1,F(1,3)))
    debts=tuple(gauge_debt_bound(r) for r in rails)
    cases={}
    for name,vals in (("literal",actual),("wrong_entry",lock.scaled),("seam",seam)):
        H,done,threshold,raw,complete=native_ladder(o,d,vals)
        marks={"states":vals,"D":o.D,"Q":o.Q,"L":o.L,"ports":o.ports,
               "origin":origin_ledger(o,vals),"original":o.scaled,"signed_taps":o.taps,
               "history":H,"completed":done,"thresholds":threshold,
               "transport":tuple(log_transport(o,H,j,scaled=vals) for j in range(d)),
               "native_pair":tuple(native_pair(o,n,h,vals) for h in (1,3,11) for n in (o.start,o.end-h))}
        assert bool(marks["origin"][1][0])==(name!="literal") and not any(marks["origin"][1][1:])
        rows=[]
        for j in range(d):
            W=H.words[j];Y=tuple(b-16*a for a,b in zip(W,H.words[j+1]))
            WC=tuple(w//16**(d-j) for w in done.completed)
            YC=tuple(w//16**(d-j-1)%16 for w in done.completed)
            T=child_lag(W,Y)
            same=(W==WC and Y==YC)
            TC=T if same else child_lag(WC,YC)
            assert T.diagonal+sum(T.signed)==raw[j].mass_excess
            assert TC.diagonal+sum(TC.signed)==complete[j].mass_excess
            R=[];C=[]
            for rail in rails:
                a,phase=native_intertwiner(o,T,rail,port,exc)
                b=a if same else native_intertwiner(o,TC,rail,port,exc)[0]
                R.append(a);C.append(b)
            assert R[0].direct==R[1].direct and C[0].direct==C[1].direct
            assert R[0].signed[0]==R[1].signed[0] and C[0].signed[0]==C[1].signed[0]
            # Signed gauge components individually bounded by exact total variation.
            for r,t in ((R[1],T),(C[1],TC)):
                bound=15*debts[1][1]
                assert abs(r.signed[3])<=bound
            rows.append({"depth":j,"same_raw_completed":same,"raw_mass":raw[j].mass_excess,
                         "completed_mass":complete[j].mass_excess,
                         "raw":list(map(card,R)),"completed":list(map(card,C)),
                         "raw_paid_diag":T.diagonal,"raw_paid_exceptions":sum(T.signed[h] for h in exc),
                         "completed_paid_diag":TC.diagonal,
                         "completed_paid_exceptions":sum(TC.signed[h] for h in exc)})
            marks[str(j)]={"raw_lag":T,"completed_lag":TC,"raw_matrices":R,"completed_matrices":C,
                           "phase":phase,"words":(W,Y,WC,YC)}
        cases[name]={"origin_nonzero":bool(marks["origin"][1][0]),"seams":H.seam_starts,
                     "completion_changes":sum(bool(t) for t in threshold),
                     "rows":rows,"raw_sha256":digest(marks)}
        if full:cases[name]["marks"]=unpack(marks)
    assert idx in cases["seam"]["seams"]
    out={"X":X,"N":o.N,"bank":[p.p for p in o.ports],"depth":d,"prescribed_aperture":aperture(X),
         "port":(port.p,port.order),"exception":exc,"profiles_sha256":digest(profiles),
         "factor_sha256":digest(rails),"gauges":[(r.alpha,q[0],q[1],max(q[2])) for r,q in zip(rails,debts)],
         "cases":cases}
    if full:out.update(profiles=profiles,rails=unpack(rails))
    return out

def main():
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    rng=Random(651123)
    factors=[];norms=[]
    for N,alpha in ((149,F(2,5)),(227,F(3,7)),(311,F(49,100))):
        rail=factor_rail(N,alpha);A,B,P,Q=formal_hyperbolic(N,alpha-F(1,2))
        assert (A,B)==(rail.A,rail.B)
        deb=gauge_debt_bound(rail);factors.append((N,alpha,digest(rail),deb[0],deb[1],max(deb[2])))
        x=tuple(F(rng.randrange(-30,31),rng.randrange(1,11)) for _ in range(N))
        w=tuple(F(rng.randrange(12),9) for _ in x)
        norms.append(lifted_norm(rail,x,w))
    signed=[formal_hyperbolic(167,t) for t in (F(-7,5),F(5,4),F(3,2))]
    controls=[(r,k,rectangular_control(r,k)) for r,k in ((9,1),(14,1),(21,7),(25,10),(33,0))]
    synthetic=[]
    for _ in range(24):
        from observational_succ.talisman_factorization import factor_intertwiner
        N=rng.randrange(20,75);r=rng.randrange(2,32);alpha=rng.choice((F(1,2),F(2,5),F(1,4)))
        W=tuple(rng.randrange(5) for _ in range(N));Y=tuple(rng.randrange(16) for _ in W)
        T=child_lag(W,Y);R=factor_intertwiner(T,factor_rail(N-1,alpha),r,
            tuple(h for h in range(1,N) if h%7==0))
        synthetic.append((W,Y,alpha,T,R))
    result={"factor_holdouts":factors,"norm_holdouts":len(norms),"norm_digest":digest(norms),
            "signed_holdouts":len(signed),"signed_digest":digest(signed),
            "rectangle_controls":controls,"nonreturn_controls":[(r,nonreturn_control(r)[:3]) for r in (11,24,35)],"matrix_holdouts":len(synthetic),"matrix_digest":digest(synthetic),
            "native":[native(X,a.full) for X in (1328,2064,2944)]}
    if a.full:result.update(norms=unpack(norms),signed=signed,synthetic=unpack(synthetic))
    print(json.dumps(result,sort_keys=True,indent=2,default=str))

if __name__=="__main__":main()

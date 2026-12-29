"""Exact independent Newton realization holdouts, inherited pair/FE handoff."""
import argparse, hashlib, json, sys
from dataclasses import asdict
from fractions import Fraction as F
from observational_succ.talisman_realization import (
    lanes,newton_tail,mixed_tail,gamma_tail_sew,forcing_gram,recover_lanes,
    rational_control,determinant,phase_pair_budget,spectral_budget,realize,seam_continuations,completion_seam_control,
)
from observational_succ.duck_bbp import tail_interval
from observational_succ.talisman_overlap import Overlap,certified_bank,aperture
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_history import seam_control,history
from observational_succ.talisman_memory import completed_words
from observational_succ.talisman_pascal_growth import native_pair,return_profile
from observational_succ.talisman_factorization import factor_rail,child_lag,native_intertwiner
from observational_succ.talisman_logarithm import log_transport

if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)

def unpack(x):
    if hasattr(x,"__dataclass_fields__"):return unpack(asdict(x))
    if isinstance(x,dict):return {str(k):unpack(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [unpack(v) for v in x]
    return x

def digest(x):
    return hashlib.sha256(json.dumps(unpack(x),sort_keys=True,separators=(",",":"),default=str).encode()).hexdigest()

def native(X,full):
    print(f"scale {X}",file=sys.stderr,flush=True)
    o=Overlap.replay(certified_bank(X));d=2;M=16**d
    actual=source_states(o);seam,idx=seam_control(o)
    lock=literal_force_lock(o,M,X//8)
    profiles=tuple(return_profile(o,h) for h in range(1,o.N))
    exc=tuple(h for h,p in enumerate(profiles,1) if h<=o.N//M or 3*sum(v for _,_,v in p)>=len(p))
    port=max(o.ports,key=lambda p:p.order)
    rail=factor_rail(o.N-1,F(1,3))
    cases={}
    for name,vals in (("literal",actual),("wrong_entry",lock.scaled),("seam",seam),("completion_seam",completion_seam_control(o,d))):
        print(f"  {name}",file=sys.stderr,flush=True)
        R,extended,continuation=seam_continuations(o,d,2,scaled=vals)
        mt=completed_words(o,d,scaled=vals);done=R.completed
        assert (done.integer,done.completed,done.raw,done.carry)==(mt.integer,mt.completed,mt.raw,mt.carry)
        assert bool(R.origin[1][0])==(name!="literal") and not any(R.origin[1][1:])
        H=history(o,d,scaled=vals)
        if name=="seam":assert idx in H.seam_starts
        if name=="completion_seam":
            assert done.carry[0]==1 and continuation[0][3] and continuation[0][4]==0
        traces=[]
        for j in (d-1,):
            pair=[];previous=None
            for words,g in ((done.raw,R.raw_growth[j]),(done.completed,R.completed_growth[j])):
                W=tuple(w//16**(d-j) for w in words)
                Y=tuple(w//16**(d-j-1)%16 for w in words)
                if previous==(W,Y):
                    T,I,phase=pair[-1]
                else:
                    T=child_lag(W,Y)
                    I,phase=native_intertwiner(o,T,rail,port,exc)
                assert T.diagonal+sum(T.signed)==g.mass_excess
                pair.append((T,I,phase));previous=(W,Y)
            traces.append(tuple(pair))
        marks={"realization":R,"extended":extended,"continuation":continuation,"old_MT":mt,
               "history":H,"trace":traces,"ports":o.ports,"bank":(o.D,o.Q,o.L),
               "signed_taps":o.taps,"raw_primary":o.scaled,"profiles":profiles,
               "native_pairs":tuple(native_pair(o,n,h,vals) for h in (1,3,19) for n in (o.start,o.end-h)),
               "log_transport":tuple(log_transport(o,H,j,scaled=vals) for j in range(d))}
        cases[name]={"origin_nonzero":bool(R.origin[1][0]),"newton_order":done.tail_depth,
                     "MT_depth":mt.tail_depth,"word_changes":sum(bool(c) for c in done.carry),
                     "eligible_seams":sum(c==1 and e for _,c,_,e,_ in continuation),
                     "raw_mass":[g.mass_excess for g in R.raw_growth],
                     "complete_mass":[g.mass_excess for g in R.completed_growth],
                     "signed_FE":[[v[1].signed for v in pair] for pair in traces],
                     "digest":digest(marks)}
        if full:cases[name]["marks"]=unpack(marks)
    return {"X":X,"N":o.N,"bank":[p.p for p in o.ports],"prescribed_aperture":aperture(X),
            "tested_aperture":M,"port":(port.p,port.order),"paid_exception_count":len(exc),
            "phase_budgets":[(h,phase_pair_budget(o.start,h,16)) for h in (1,3,19)],
            "fourier_squared_budget":spectral_budget(o.start,M//2),"cases":cases}

def main():
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    tails=[];cubes=[];sews=[];grams=[]
    for n in (2,17,61,257,4093):
        arr=[]
        for K in range(6):
            t=newton_tail(n,K);lo,hi=tail_interval(n,K)
            assert max(lo,t.low)<=min(hi,t.high)
            if arr:assert arr[-1].low<=t.low<t.high<=arr[-1].high
            arr.append(t)
        tails.append(arr)
        for lags in ((2,),(2,7),(3,4,21),(1,2,5,8)):
            cubes.append(mixed_tail(n,lags,4))
        for h in (3,17):sews.append(gamma_tail_sew(n,h,4))
        H,D=forcing_gram(n,8);C=tuple(tuple(rational_control(n+i+j)[0] for j in range(8)) for i in range(8))
        assert determinant(C)>0
        grams.append((H,D,C,determinant(C)))
    clocks=(2,19,71,263);c,_,_=recover_lanes(clocks,tuple(sum(lanes(n)) for n in clocks))
    assert c==(4,-2,-1,-1)
    control=[];U=F(0)
    for n in range(20):
        r,t=rational_control(n);assert U+t==F(16**n,32);control.append((r,t,U));U=16*U+r
    result={"tail_orders":30,"tail_digest":digest(tails),"cube_count":len(cubes),"cube_digest":digest(cubes),
            "sew_count":len(sews),"sew_digest":digest(sews),"gram_count":len(grams),"gram_digest":digest(grams),
            "recovered_rails":c,"rational_control_digest":digest(control),
            "native":[native(X,a.full) for X in (1456,2176,3072)]}
    if a.full:result.update(tails=unpack(tails),cubes=unpack(cubes),sews=unpack(sews),grams=unpack(grams),rational=control)
    print(json.dumps(result,sort_keys=True,indent=2,default=str))
if __name__=="__main__":main()

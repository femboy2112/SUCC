"""Fresh exact finite diagnostics: pole quotient, harmonic seams and dual twists."""
import argparse,hashlib,json,sys
from dataclasses import asdict
from fractions import Fraction as F
from random import Random
from observational_succ.talisman_recursive import (
    BBP,atoms,signature,transformed,coboundary,shift_eval,pascal,block_filter,
    harmonic_seam,rational_null_control,null_control_tape,reduce_monomials,
    filtered_polynomial,tail_poles,native_filter,phase_split,dual_certificate,
    phase_energy,frequency_transport_budget,aligned_weights,
)
from observational_succ.talisman_overlap import Overlap,certified_bank,aperture
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_history import seam_control,history
from observational_succ.talisman_realization import realize,completion_seam_control,mixed_tail
from observational_succ.talisman_memory import completed_words,mixed_difference
from observational_succ.talisman_pascal_growth import native_pair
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
    print("scale",X,file=sys.stderr,flush=True)
    o=Overlap.replay(certified_bank(X));d=2;M=aperture(X);K=M//2
    a=source_states(o);seam,idx=seam_control(o);lock=literal_force_lock(o,16**d,X//8)
    port=min(o.ports,key=lambda p:p.order)
    lag_sets=((),(1,3,7),(port.order,),(1,port.order))
    assert sum(lag_sets[-1])<o.N
    cases={}
    for name,tape in (("literal",a),("wrong_entry",lock.scaled),("primary_seam",seam),
                      ("completion_seam",completion_seam_control(o,d))):
        R=realize(o,d,scaled=tape);old=completed_words(o,d,scaled=tape)
        assert (R.completed.integer,R.completed.completed,R.completed.carry)==(old.integer,old.completed,old.carry)
        assert bool(R.origin[1][0])==(name!="literal") and not any(R.origin[1][1:])
        H=history(o,d,scaled=tape)
        if name=="primary_seam":assert idx in H.seam_starts
        if name=="completion_seam":assert R.completed.carry[0]==1
        rows=[];records=[]
        for hs in lag_sets:
            p,c=pascal(hs)
            mark=native_filter(o,o.start+1,p,scaled=tape)
            lo,hi,*_=mixed_tail(o.start+1,hs,3)
            assert max(lo,mark.tail_interval[0])<=min(hi,mark.tail_interval[1])
            if len(hs)==1:assert mark.exact==-native_pair(o,o.start+1,hs[0],tape)[4]
            if hs and name=="literal":assert mark.exact==(-1)**len(hs)*mixed_difference(o,o.start+1,hs)[0]
            dual=dual_certificate(o,p,scaled=tape,k=7)
            if hs==(port.order,):assert port.p not in dual["active"]
            # Exact CRT phase, same unwrapped marks (no resampling).
            ctr=tuple(phase_split(o,mark.exact,k) for k in (1,7,16))
            records.append((hs,c,mark,dual,ctr))
            rows.append({"lags":hs,"N":dual["N"],"period":dual["period"],"active":len(dual["active"]),
                         "dual_bound":dual["bound"],"root_terms":len(dual["root_polynomial"]),
                         "clock_digest":digest(records[-1])})
        energy=phase_energy(tape,o.D,K,4096)
        # Artificial alignment with the actual primary character, complex
        # unit weights; not an alternative valid native recurrence.
        b=tuple(v%o.Q for v in tape);eta=pow(o.L,-1,o.Q);w=aligned_weights(b,o.Q,eta)
        assert all((eta*x+y)%o.Q==0 for x,y in zip(b,w))
        marks={"realization":R,"old_MT":old,"history":H,"raw_states":tape,
               "bank":(o.D,o.Q,o.L,o.ports),"taps":o.taps,"clock_records":records,
               "energy":energy,"alignment":(b,eta,w),
               "LE":tuple(log_transport(o,H,j,scaled=tape) for j in range(d)),
               "pair_marks":tuple(native_pair(o,o.start,h,tape) for h in (1,3,port.order))}
        cases[name]={"origin_nonzero":bool(R.origin[1][0]),"completion_carries":sum(bool(c) for c in R.completed.carry),
                     "raw_mass":[g.mass_excess for g in R.raw_growth],"complete_mass":[g.mass_excess for g in R.completed_growth],
                     "selected_energy":energy[:2],"energy_eps":energy[2],"twisted_clock_rows":rows,
                     "digest":digest(marks)}
        if full:cases[name]["marks"]=unpack(marks)
    return {"X":X,"N":o.N,"bank":[p.p for p in o.ports],"min_port":(port.p,port.order),
            "prescribed_aperture":M,"tested_word_depth":d,"frequency_count":K,
            "transport_budgets":[(h,frequency_transport_budget(o.start,o.N-h,h,K)) for h in (1,2,3)],
            "cases":cases}

def main():
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");arg=p.parse_args()
    rng=Random(281271);A=atoms(BBP);S=signature(A);filters=[];cobs=[];blocks=[];seams=[]
    for hs in ((2,4),(3,3,5),(2,11,17),(1,5,9,15),(7,8,13,23,29)):
        poly,cs=pascal(hs);B=transformed(A,poly);f=shift_eval(poly)
        assert signature(B)=={k:f*v for k,v in S.items()}
        P=filtered_polynomial(BBP,poly)
        assert reduce_monomials(P)==tuple(f*v for v in reduce_monomials(BBP))
        J=max(j for _,j,_ in B)+7
        assert tail_poles(B,J)=={(a,J,m):v*F(16)**(-J-1) for (a,j,m),v in signature(B).items()}
        filters.append((hs,poly,cs,B,J,tail_poles(B,J)))
    for h in (2,4,6,9,13):
        B=transformed(A,block_filter(h));assert len(signature(B,h))==4*h
        blocks.append((h,B,signature(B,h)))
        for _ in range(3):
            G={(F(a,7),j,m):F(rng.randrange(1,18)*rng.choice((-1,1)),13)
               for a in (2,6) for j in range(-5,8) for m in (1,2,4)}
            C=transformed(G,{0:16**h,h:-1});assert coboundary(C,h)==G
            cobs.append((h,G,C))
    for n in (2,11,43,137,659):
        b=harmonic_seam(n);assert b[2]==0
        filtered=harmonic_seam(n,filtered_polynomial(BBP,pascal((2,3))[0]))
        assert filtered[2]==0
        seams.append((n,b,filtered,harmonic_seam(n,(4,))))
    control=rational_null_control();P=control[0];N=atoms(P);tape=null_control_tape(48)
    assert len(signature(N))==7
    for h in (3,9,17):assert len(signature(transformed(N,block_filter(h)),h))==7*h
    root_controls=[phase_energy(v,D,K,2048) for v,D,K in (((0,1,2,3,4),5,5),((0,)*13,17,9),((0,1,0,1),2,6))]
    for r,target in zip(root_controls,(1,9,3)):assert r[0]<=target<=r[1]
    result={"filter_holdouts":len(filters),"filter_digest":digest(filters),"block_holdouts":len(blocks),
            "block_digest":digest(blocks),"coboundary_holdouts":len(cobs),"coboundary_digest":digest(cobs),
            "harmonic_holdouts":len(seams),"harmonic_digest":digest(seams),
            "rational_null":{"P":P,"bounds":control[-1],"signature":unpack(signature(N)),"tape_digest":digest(tape)},
            "root_controls":[r[:3] for r in root_controls],
            "native":[native(X,arg.full) for X in (1648,2448,3456)]}
    if arg.full:result.update(filters=unpack(filters),blocks=unpack(blocks),cobs=unpack(cobs),seams=unpack(seams),control=unpack(control),control_tape=unpack(tape))
    print(json.dumps(unpack(result),sort_keys=True,indent=2,default=str))

if __name__=="__main__":main()

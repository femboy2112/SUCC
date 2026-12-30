"""Predeclared native finite checks; --full emits unrounded carry and marks."""
import argparse
from fractions import Fraction as F
from pathlib import Path
import json,runpy,sys
from observational_succ.talisman_aperture import *
from observational_succ.talisman_overlap import Overlap,certified_bank
from observational_succ.talisman_activation import power_age
from observational_succ.talisman_holography import integer_power,native_boundary
from observational_succ.talisman_solenoidal_flux import primary_complement
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_history import history
from observational_succ.talisman_memory import completed_words
from observational_succ.talisman_realization import realize

parent=runpy.run_path(str(Path(__file__).resolve().parents[1]/"principia_fluxus_solenoidalis"/"probe.py"))
digest,serial=parent["digest"],parent["serial"]
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
S=2**128
def down(x):return F(floor(x*S),S)
def up(x):return F(ceil(x*S),S)

def native(X,full):
    o=Overlap.replay(certified_bank(X));B=o.start;N=B
    t=power_age(B,41,20);L=integer_power(B,9,20);K=4
    assert B+N-1+t<=o.end
    lock=literal_force_lock(o,16,N-1+t)
    cases=[]
    for name,vals in (("literal",source_states(o)),("wrong_entry",lock.scaled)):
        print(X,B,name,file=sys.stderr,flush=True)
        moderate=native_moderate(o,B,N,t,K,L,scaled=vals)
        R=realize(o,2,scaled=vals);MT=completed_words(o,2,scaled=vals)
        assert (R.completed.integer,R.completed.completed,R.completed.carry)==(MT.integer,MT.completed,MT.carry)
        assert bool(R.origin[1][0])==(name=="wrong_entry") and not any(R.origin[1][1:])
        wave=[]
        for r in moderate["rows"]:
            lo,hi=r.completed;word=MT.completed[r.n+t-o.start]
            assert any(j%256==word for j in range(floor(256*lo),floor(256*hi)+1))
            a,b=floor(16*lo),floor(16*hi)
            marks=() if a!=b else (wavefront(16,lo),wavefront(16,hi))
            if marks:assert marks[0][0]==marks[1][0]==word//16
            wave.append((r.n,a,b,word,marks))
        joint=[]
        for n in (B,B+N//2,B+N-L-4):
            for k in (1,2):
                cuts=(Cut(t,k,L),Cut(t+2,k,L),Cut(t+1,2*k,L),Cut(t,3*k,L))
                j=native_joint(o,n,cuts,scaled=vals)
                assert len(j["joint"]["groups"])==3 and j["selected"] is not None
                if name=="wrong_entry":assert j["selected"]["certain"]==1
                a,b=cuts[:2];merged=sew((a,b))[0][0]
                mass,cov=overlap(a.mask(),b.mask())
                assert mass==2*merged.mask().alpha
                independent=4*a.mask().alpha*b.mask().alpha
                assert mass>independent
                joint.append((n,k,j,mass,cov,independent))
        raw=dict(moderate=moderate,wavefront=wave,joint=joint,
                 deck=primary_complement(o,vals),realization=R,words=MT,
                 history=history(o,2,scaled=vals),boundary=native_boundary(o,B,11,5,scaled=vals),
                 tape=vals,taps=o.taps)
        summary={}
        for idx,tau in enumerate((F(1,2),F(3,4))):
            recs=moderate["records"];states={z:sum(row[-1][idx][1]==z for row in recs) for z in ("inside","outside","ambiguous")}
            debt=max(row[-1][idx][2]["grid_debt"] for row in recs if row[-1][idx][2] is not None)
            possible=[row for row in recs if row[-1][idx][1]!="outside"]
            certain=[row for row in recs if row[-1][idx][1]=="inside"]
            summary[str(tau)]=dict(states=states,weighted_possible=F(sum(j-i for i,j,*_ in possible),N),
                                   weighted_certain=F(sum(j-i for i,j,*_ in certain),N),
                                   grid_debt_upper=up(debt))
        case=dict(name=name,moderate=summary,aliases=tuple(
            (n,k,j["selected"]["certain"],j["selected"]["possible"],
             mass,cov,independent,j["joint"]["intersection"].a,j["joint"]["intersection"].alpha,
             up(F(j["joint"]["screen"]["uniform_upper"],j["joint"]["screen"]["D"]//j["joint"]["screen"]["Q"])))
            for n,k,j,mass,cov,independent in joint),
            wavefront_resolved=sum(bool(z[-1]) for z in wave),word_carry=sum(bool(x) for x in MT.carry),
            completed_energy=(down(sum(F(j-i,N)*lo for i,j,k,lo,hi,*_ in moderate["records"])),
                              up(sum(F(j-i,N)*hi for i,j,k,lo,hi,*_ in moderate["records"]))),
            digest=digest(raw))
        if full:case["full"]=raw
        cases.append(case)
    return dict(X=X,B=B,N=N,t=t,K=K,L=L,bank=tuple(p.p for p in o.ports),
                historical_complement_bits=moderate["Lc"].bit_length(),
                explicit_prime_factor_bits=moderate["P"].bit_length(),
                explicit_primes=len(moderate["prime_marks"]),cases=cases)

def main():
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(json.dumps(serial(dict(native=[native(X,a.full) for X in (1576,2096,2752)])),sort_keys=True,indent=2))
if __name__=="__main__":main()

"""Fresh exact native selected branch and higher-congruence lock holdouts."""
import argparse,json,runpy,sys
from fractions import Fraction as F
from pathlib import Path

from observational_succ.talisman_transcendence import *
from observational_succ.talisman_overlap import Overlap,certified_bank
from observational_succ.talisman_activation import power_age
from observational_succ.talisman_holography import integer_power,native_boundary
from observational_succ.talisman_solenoidal_flux import primary_complement
from observational_succ.talisman_history import history
from observational_succ.talisman_memory import completed_words
from observational_succ.talisman_realization import realize
from observational_succ.talisman_redistribution import native_cage

parent=runpy.run_path(str(Path(__file__).resolve().parents[2]/"2026-12-29"/"principia_fluxus_solenoidalis"/"probe.py"))
digest,serial=parent["digest"],parent["serial"]
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
UNIT=2**128
def down(x):return F(floor(x*UNIT),UNIT)
def up(x):return F(-floor(-x*UNIT),UNIT)

def native(X,full):
    o=Overlap.replay(certified_bank(X));B=o.start;N=B
    t=power_age(B,41,20);L=integer_power(B,9,20);K=4
    T=conductor_tower(o.end)
    assert all(F(z.scaled,z.D)==F(o.scaled[z.n],o.D) for z in T)
    b=B//8;d=B//2;D=T[B].D
    low=coarse_report(D,o.Q,T[b].D,N,t,K,L)
    half=coarse_report(D,o.Q,T[d].D,N,t,K,L)
    P,primes=reserve_primes(B,b,D,low["E"])
    P2,primes2=reserve_primes(B,d,D,half["E"])
    assert low["mu"]==half["mu"]==F(K*ceil_div(N,L),N)
    assert all(z[3]["degree_safe"] for a in (low,half) for z in a["records"])
    lock=coarse_lock(o,B,b,N,t,K)
    alt=coarse_lock(o,B,b,N,t,K,coset=o.Q)
    assert lock.offset_numerator%low["E"]==0
    assert alt.offset_numerator%low["E"]==o.Q
    assert min(lock.block_energy_lower,alt.block_energy_lower)>F(99,100)
    branch=[]
    for name,vals,off in (("literal",source_states(o),0),("coarse_lock",lock.tape,lock.offset_numerator)):
        print(X,B,name,file=sys.stderr,flush=True)
        data=selected_energy(o,B,N,t,K,L,scaled=vals)
        path=selected_shell_path(T,o.Q,data,B,K,L)
        assert all(p==L for p in path["levels"][d][-1])
        assert path["first"]==(low["mu"],low["mu"])
        R=realize(o,2,scaled=vals);MT=completed_words(o,2,scaled=vals)
        assert (R.completed.integer,R.completed.completed,R.completed.carry)==(MT.integer,MT.completed,MT.carry)
        assert bool(R.origin[1][0])==(name=="coarse_lock") and not any(R.origin[1][1:])
        for row in data["rows"]:
            lo,hi=row.completed;word=MT.completed[row.n+t-o.start]
            assert any(j%256==word for j in range(floor(256*lo),floor(256*hi)+1))
        # Evaluate all actual branch congruence marks from the fixed late
        # offset. These are not claimed to reconstruct its pre-B past.
        residue_marks=tuple((r,E,off%E) for r,E,S,periods in path["levels"])
        assert all(z==0 for r,E,z in residue_marks if r<=b)
        if name=="coarse_lock":
            assert data["energy"][0]>F(99*K,100)
            assert data["energy"][1]>=K*lock.block_energy_lower
        raw=dict(data=data,path=path,residue_marks=residue_marks,tape=vals,
                 deck=primary_complement(o,vals),realization=R,words=MT,
                 history=history(o,2,scaled=vals),boundary=native_boundary(o,B,11,5,scaled=vals),
                 taps=o.taps)
        item=dict(name=name,energy=(down(data["energy"][0]),up(data["energy"][1])),
                  first_change=path["events"][1][0] if len(path["events"])>1 else None,
                  events=tuple((r,p,down(lo),up(hi),down(ds[0]),up(ds[1])) for r,p,lo,hi,ds in path["events"]),
                  positive=(down(path["positive"][0]),up(path["positive"][1])),
                  carry_count=sum(bool(z) for z in MT.carry),digest=digest(raw))
        if full:item["full"]=raw
        branch.append(item)
    common=dict(tower=T,coarse=low,half=half,prime_marks=primes,half_prime_marks=primes2,
                lock=lock,nonzero_coset_lock=alt,ports=o.ports)
    report=dict(X=X,B=B,N=N,t=t,K=K,L=L,b=b,half=d,mu=low["mu"],
                D_bits=D.bit_length(),S_bits=low["S"].bit_length(),half_S_bits=half["S"].bit_length(),
                P_bits=P.bit_length(),half_P_bits=P2.bit_length(),prime_count=len(primes),half_prime_count=len(primes2),
                lock_energy_lower=down(lock.block_energy_lower),alt_energy_lower=down(alt.block_energy_lower),
                lock_turn_bound=up(lock.turn_bound),cases=branch,common_digest=digest(common))
    if full:report["full_common"]=common
    return report

def main():
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(json.dumps(serial(dict(native=[native(X,a.full) for X in (1664,2208,2880)])),sort_keys=True,indent=2))
if __name__=="__main__":main()

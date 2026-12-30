"""Fresh exact native holdouts. --full emits all underlying records."""
import argparse
from fractions import Fraction as F
from pathlib import Path
import runpy
import json
import sys

from observational_succ.talisman_redistribution import *
from observational_succ.talisman_overlap import Overlap, certified_bank
from observational_succ.talisman_activation import power_age
from observational_succ.talisman_holography import integer_power, native_boundary
from observational_succ.talisman_solenoidal_flux import primary_complement
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_history import history
from observational_succ.talisman_memory import completed_words
from observational_succ.talisman_realization import realize

parent=runpy.run_path(str(Path(__file__).resolve().parents[1]/"principia_fluxus_solenoidalis"/"probe.py"))
digest,serial=parent["digest"],parent["serial"]
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)

# Compact outward enclosures; --full emits the original exact fractions.
S=2**128
def down(x):return F(floor(x*S),S)
def up(x):return F(ceil(x*S),S)
def compact_aggregate(rows):
    return tuple((k,down(f),up(c),tuple((down(lo),up(hi)) for lo,hi in bands))
                 for k,f,c,bands in rows)

def native(X,full):
    o=Overlap.replay(certified_bank(X));B=o.start;N=B
    t=power_age(B,41,20);L=integer_power(B,9,20);K=4
    assert B+N-1+t<=o.end
    lock=literal_force_lock(o,16,N-1+t)
    cases=[]
    for name,vals in (("literal",source_states(o)),("wrong_entry",lock.scaled)):
        print(X,B,name,file=sys.stderr,flush=True)
        data=native_contrast(o,B,N,t,K,L,scaled=vals)
        rows=data["rows"]
        R=realize(o,2,scaled=vals);MT=completed_words(o,2,scaled=vals)
        assert (R.completed.integer,R.completed.completed,R.completed.carry)==(MT.integer,MT.completed,MT.carry)
        assert bool(R.origin[1][0])==(name=="wrong_entry")
        assert not any(R.origin[1][1:])
        for r in rows:
            lo,hi=r.completed;w=MT.completed[r.n+t-o.start]
            assert any(j%256==w for j in range(floor(256*lo),floor(256*hi)+1))
        cages=[]
        for k in range(1,K+1):
            for n in (B,B+N//2,B+N-L):
                cg=native_cage(o,n,k*16**t,L,scaled=vals)
                a,b,*_=cg
                assert a.certain<=a.upper and a.possible>=a.certain
                # In the comparison tape, early completed phase is near an
                # integer throughout the paid lock horizon.
                if name=="wrong_entry":assert b.certain==1
                cages.append((n,k,cg))
        raw=dict(data=data,cages=cages,deck=primary_complement(o,vals),
                 realization=R,words=MT,history=history(o,2,scaled=vals),
                 boundary=native_boundary(o,B,11,5,scaled=vals),tape=vals,taps=o.taps)
        report=dict(name=name,aggregate=compact_aggregate(data["aggregate"]),
                    alias_free=sum(c is not None and c.alias_free for _,_,ms in data["blocks"] for _,c,*_ in ms),
                    blocks=len(data["blocks"]),terminal=data["blocks"][-1][1]-data["blocks"][-1][0],
                    cage_marks=tuple((n,k,up(F(c[0].possible,c[0].D//c[0].Q)),
                        up(F(c[0].upper,c[0].D//c[0].Q)),c[1].certain,c[1].possible,
                        c[0].D.bit_length(),c[0].multiplicity) for n,k,c in cages),
                    carry_count=sum(bool(x) for x in MT.carry),digest=digest(raw))
        if full:report["full"]=raw
        cases.append(report)
    assert tuple(r[:3] for r in cases[0]["aggregate"])==tuple(r[:3] for r in cases[1]["aggregate"])
    return dict(X=X,B=B,N=N,t=t,L=L,K=K,bank=tuple(p.p for p in o.ports),cases=cases)

def main():
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(json.dumps(serial(dict(native=[native(X,a.full) for X in (1408,1920,2560)])),sort_keys=True,indent=2))

if __name__=="__main__":main()

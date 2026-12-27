"""Compact deterministic receipt; --full emits all source and conditional carry."""
import argparse,json,hashlib,sys
from fractions import Fraction as F
import reaction as A
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
def encode(x):
    if isinstance(x,F):return [x.numerator,x.denominator]
    raise TypeError(type(x))
def dump(x):return json.dumps(x,default=encode,sort_keys=True,separators=(",",":"))
def hashof(x):return hashlib.sha256(dump(json.loads(dump(x))).encode()).hexdigest()
def shrink(x,k,full):
    x[k+"_sha256"]=hashof(x[k])
    if not full:del x[k]
def build(full=False):
    rows,null,births=A.E.recover(386)
    rails=A.IO.null_rows(rows,null)
    banks=[A.IM.cover(2,2,F(3,5)),A.IM.cover(3,3,F(1,2))]
    cases=[];locks=[];tubes=[]
    for x,N,h,j in [(64,64,1,0),(192,64,-3,0),(320,64,1,1)]:
        bank=banks[j]
        r=A.IM.shell(rows,x,N,h,bank)
        c=A.actual_case(rows,null,r,bank,cut_power=2)
        c.update(h=h,bank_index=j)
        cases.append(c)
        if h>0:
            # Actual fixed outer bank if it contains the lock cell, plus a one-cell control.
            for outer in (bank["outer"],[bank["q"]-1]):
                z=A.lock_case(rows,null,x,N,h,bank["q"],outer,bank["M"],cut_power=2)
                z.update(h=h,bank_index=j);locks.append(z)
            tubes.append(A.tube_bound(x,N,h,bank["q"]))
    for c in cases:
        for k in ("path","repeat","fixed_reward_trial","work","report"):shrink(c[k],"records",full)
    for c in locks:
        for k in ("path","repeat"):shrink(c[k],"records",full)
    for b in banks:shrink(b,"certificates",full)
    z=dict(scope="exact comparison carry law on actual force path; nonrare selected exposure open",
           clocks=386,births=len(births),source=rows,null=null,birth_ledger=births,rail_ledger=rails,
           banks=banks,actual=cases,lock_controls=locks,tubes=tubes)
    for k in ("source","null","birth_ledger","rail_ledger"):shrink(z,k,full)
    return z
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(dump(build(a.full)))

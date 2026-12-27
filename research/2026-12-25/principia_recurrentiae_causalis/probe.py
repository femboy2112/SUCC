"""Exact reproducible calibration, compact receipt with --full payloads."""
import argparse,json,hashlib
from fractions import Fraction as F
import recurrence as R

def encode(x):
    if isinstance(x,F):return [x.numerator,x.denominator]
    raise TypeError(type(x))
def dump(x):return json.dumps(x,default=encode,sort_keys=True,separators=(",",":"))
def digest(x):return hashlib.sha256(dump(json.loads(dump(x))).encode()).hexdigest()
def compact(x,key,full):
    x[key+"_sha256"]=digest(x[key])
    if not full:del x[key]

def build(full=False):
    rows,null,births=R.E.recover(322)
    banks=[R.IM.cover(2,2,F(3,5)),R.IM.cover(3,3,F(1,2))]
    streams=[];flows=[];grids=[];crt=[];capital=[]
    for bank,x,h in [(banks[0],64,1),(banks[1],192,-3)]:
        shell=R.IM.shell(rows,x,96,h,bank)
        streams.append(shell)
        cap=R.repeat_capital(rows,null,shell,bank,F(2));compact(cap,"records",full);capital.append(cap)
        for adaptive,coarse in ((False,False),(True,False),(True,True)):
            flow=R.online(rows,null,shell,bank,4,adaptive,coarse)
            if not coarse:
                for idx in (0,16,47,95):
                    grids.append(dict(adaptive=adaptive,**R.direct_grid_check(flow["records"][idx],flow["q"],h)))
            compact(flow,"records",full);flows.append(flow)
        ns=[x,x+7,x+19,x+31,x+47]
        # Also include an actual reduced ternary-lattice loss and ordinary prime birth.
        ns.extend([next(n for n in range(x,x+96) if n%9==8),
                   next(b["t"] for b in births if x<=b["t"]<x+96)])
        for n in sorted(set(ns)):
            r,_,_=R.split_local(null[n-1]["reduced_g"])
            crt.extend(R.local_crt(rows,null,n,j) for j in sorted({0,1%r,r-1}))
    old=R.IM.cover(2,1,F(3,5));small=R.IM.shell(rows,64,96,1,old)
    jump=R.chart_jump(small,streams[0],old,banks[0],True)
    for b in banks+[old]:
        for k in ("certificates","outer","inner"):compact(b,k,full)
    for s in streams+[small]:compact(s,"records",full)
    for g in grids:
        for a in g["grids"]:compact(a,"cells",full)
    result=dict(scope="finite exact selected and comparison drift; no asymptotic selected estimate",
                clocks=322,births=len(births),native_carry_ledger_sha256=digest(rows),
                native_null_ledger_sha256=digest(null),native_birth_ledger_sha256=digest(births),
                banks=banks+[old],shells=streams+[small],flows=flows,
                grids=grids,crt=crt,jump=jump,capital=capital,control=R.control())
    if full:result.update(native_carry_ledger=rows,native_null_ledger=null,native_birth_ledger=births)
    return result
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");args=p.parse_args()
    print(dump(build(args.full)))

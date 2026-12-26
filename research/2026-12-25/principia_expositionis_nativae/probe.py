"""Certified rational carry/phase receipts; DFT checks explicitly numerical."""
import argparse,json,hashlib,sys
from fractions import Fraction as F
import exposure as A
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
def enc(x):
    if isinstance(x,F):return [x.numerator,x.denominator]
    raise TypeError(type(x))
def dump(x):return json.dumps(x,default=enc,sort_keys=True,separators=(",",":"))
def digest(x):return hashlib.sha256(dump(json.loads(dump(x))).encode()).hexdigest()
def shrink(x,k,full):
    x[k+"_sha256"]=digest(x[k])
    if not full:del x[k]
def build(full=False):
    rows,null,births=A.E.recover(386)
    rails=A.IO.null_rows(rows,null)
    banks=[A.IM.cover(2,2,F(3,5)),A.IM.cover(3,3,F(1,2))]
    cases=[]
    for x,N,h,j in [(64,64,1,0),(192,64,-3,0),(320,64,1,1)]:
        bank=banks[j]
        path=A.RA.source_path(rows,x,N,h,bank["q"])
        report=A.IM.shell(rows,x,N,h,bank)
        masks=[r["pre_memory"] for r in report["records"]]
        cones=A.cone_case(path,bank,masks)
        seam=A.seam_ledger(path)
        lift=A.lift_setup(rows,x,N,h)
        w=A.IM.V.crew_prior(8)["weights"];m=A.IM.V.crew_prior(3)["weights"]
        cases.append(dict(X=x,h=h,bank=j,path=path,report=report,cones=cones,horizon=A.horizon_case(path,bank),seam=seam,lift=lift,
                          ridge=A.ridge(lift,w,4,m),lock_ridge=A.ridge(lift,w,4,m,True)))
    # Nonempty seam controls are intentional, not authenticated source.
    seams=[]
    for s in (1,-1):
        t=F(1,4096);x=(1-t/32 if s>0 else t/32)/256
        xs=[x];fs=[s*t/256]*80
        for f in fs:xs.append(16*xs[-1]+f)
        p=A.RA.native_path(xs,fs,256);z=A.seam_ledger(p)
        shrink(p,"records",full);seams.append(dict(sign=s,path=p,seam=z))
    locks=[]
    for x,N,h,j in [(64,64,1,0),(320,64,1,1)]:
        b=banks[j];z=A.RA.lock_case(rows,null,x,N,h,b["q"],[b["q"]-1],b["M"],2)
        c=A.cone_case(z["path"],b,[r["mask"] for r in z["repeat"]["records"]])
        for k in ("path","repeat"):shrink(z[k],"records",full)
        shrink(c,"records",full);locks.append(dict(lock=z,cones=c))
    for c in cases:
        for k in ("path","report","cones","horizon"):shrink(c[k],"records",full)
        shrink(c,"lift",full)
    for b in banks:shrink(b,"certificates",full)
    result=dict(scope="exact rational carry/cones/lift; finite numerical ridge diagnostics, not asymptotic evidence",
      clocks=386,births=len(births),source=rows,null=null,birth_ledger=births,rail_ledger=rails,
      banks=banks,cases=cases,seam_controls=seams,lock_controls=locks)
    for k in ("source","null","birth_ledger","rail_ledger"):shrink(result,k,full)
    return result
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(dump(build(a.full)))

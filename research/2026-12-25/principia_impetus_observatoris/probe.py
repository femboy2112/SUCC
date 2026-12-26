"""Reproducible raw/full carry, signed work, certified gap and empirical Fourier receipts."""
import argparse,json,hashlib
from fractions import Fraction as F
import impetus as I
def encode(x):
    if isinstance(x,F):return [x.numerator,x.denominator]
    raise TypeError(type(x))
def dump(x):return json.dumps(x,default=encode,sort_keys=True,separators=(",",":"))
def digest(x):return hashlib.sha256(dump(json.loads(dump(x))).encode()).hexdigest()
def compact(x,k,full):
    x[k+"_sha256"]=digest(x[k])
    if not full:del x[k]
def build(full=False):
    rows,null,births=I.E.recover(512)
    bank=I.null_rows(rows,null)
    caps=[I.cap_shell(bank,x,h,cyclic=cyc) for x,h in [(16,1),(32,1),(64,1),(128,1),(256,1),(128,-3)] for cyc in (False,True)]
    for c in caps:compact(c,"potential_by_vertex",full)
    edges=[I.source_edge(bank,i,j,h,a,b) for i,j,h,a,b in [
        (64,65,1,(F(1),F()),(F(1),F())),
        (64,71,-3,(F(1),F(1,2)),(F(-2,3),F(1,4))),
        (192,255,1,(F(3,5),F(4,5)),(F(5,13),F(-12,13)))]]
    obs=[];fourier=[];reports=[]
    for x,h in [(64,1),(192,-3)]:
        b=I.IM.cover(2,1,F(3,5))
        report=I.IM.shell(rows,x,48,h,b)
        for adaptive in (False,True):
            w=I.observer_work(report,b,adaptive);f=I.fourier_bridge(rows,report,b,h,adaptive)
            w.update(X=x,h=h,adaptive=adaptive);f.update(X=x,h=h)
            compact(w,"records",full);compact(f,"bin_carry",full)
            obs.append(w);fourier.append(f)
        compact(report,"records",full);reports.append(report)
    out=dict(scope="declared two-rail instrument and exact actual empirical response, not selected forcing bound",
       clocks=512,births=len(births),native_rows=rows,native_null=null,native_births=births,lifted_rails=bank,
       shells=caps,edge_controls=edges,exact_edge=I.exact_edge_control(),observer_momentum=obs,
       Fourier=fourier,reports=reports,completed_lock=I.lock_control(bank,256,1))
    for k in ("native_rows","native_null","native_births","lifted_rails"):compact(out,k,full)
    return out
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args(); print(dump(build(a.full)))

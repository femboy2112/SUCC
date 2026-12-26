"""Deterministic exact rational receipt. --full retains all sampled comparison boxes."""
import argparse,hashlib,json
from fractions import Fraction
import exhaustion as E

def encode(x):
    if isinstance(x,Fraction):return [x.numerator,x.denominator]
    raise TypeError(type(x))
def dump(x):return json.dumps(x,default=encode,sort_keys=True,separators=(",",":"))
def build(full=False):
    rows,null,births=E.recover(344)
    shells=[E.shell(rows,births,x,24,h,m) for x,h,m in [(64,1,2),(192,-3,2),(320,1,3)]]
    fibres=[];admissions=[]
    for s in shells:
        blocks=E.blocks(s["start"],s["count"],s["M"],births)
        b=next(x for x in blocks if x["good"])
        f=E.fibre(rows,b,s["h"],s["weights"])
        boxes=f.pop("comparison_energy_boxes")
        f["full_boxes_sha256"]=hashlib.sha256(dump(boxes).encode()).hexdigest()
        if full:f["comparison_energy_boxes"]=boxes
        fibres.append(f)
        birth=b["birth"]
        for e in [birth["d"],(birth["d"]+1)%birth["p"]]:
            admissions.append(E.admission(rows,null,birth,e,b["hi"]-1))
    return dict(scope="finite source recovery and labelled comparison; not selected asymptotics",
                clocks=344,ordinary_births=len(births),
                full_birth_ledger_sha256=hashlib.sha256(dump(births).encode()).hexdigest(),
                shells=shells,fibres=fibres,admissions=admissions,
                controls=E.controls(),inherited_shadow=E.Q.shadow_admission(638,79,79))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");args=p.parse_args()
    print(dump(build(args.full)))

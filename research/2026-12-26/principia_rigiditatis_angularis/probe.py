"""Deterministic exact receipt; --ledger emits complete unabridged signed histories."""
import argparse, json, hashlib
from fractions import Fraction
import angular as A

def dumps(x):
    return json.dumps(x,default=lambda a:str(a) if isinstance(a,Fraction) else None,
                      sort_keys=True,separators=(",",":"))

def run(full=False):
    frames=[A.frame_aperture(Fraction(sign*19**2,d),2,48) for d in (7,23,29) for sign in (1,-1)]
    c,ledger=A.selected_cells(48,{p:1 for p in A.P},{p:p for p in A.P},2,2)
    x=dict(frames=[{k:v for k,v in f.items() if k!="rows"} for f in frames],
           diagnostic=dict(rows=len(c),M=2,precision=1,lag=2,
              interaction=A.interaction_energy(c,2),carry_cells=len(set(row[1] for row in c)),
              raw_ledger_sha256=hashlib.sha256(dumps(ledger).encode()).hexdigest()),
           controls=[dict(M=M,a=a,energy=A.interaction_energy(A.grid_control(M,a),M))
                     for M in (2,3,4) for a in (Fraction(0),Fraction(1,3),Fraction(1))],
           negative=[dict(r=r,zeta=A.negative_zeta(r),L8=A.negative_L8(r),
                     green=A.green(r,0),primitive=A.pole_energy(r),
                     negative_formula=A.negative_value_energy(r)) for r in range(1,9)])
    if full:x.update(frame_histories=frames,selected_history=ledger,conditional_cells=c)
    return x
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--ledger",action="store_true")
    print(json.dumps(run(p.parse_args().ledger),default=str,sort_keys=True,indent=2))

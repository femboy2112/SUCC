"""Optional numerical design only; exact checker is the proof.

Requires scipy. Rounding is followed by integer certificate verification.
The committed weight proposal, not LP reproducibility, is authoritative.
"""
import json
import numpy as np
from scipy.optimize import linprog

def propose(k,p,q,Amax):
    m=3**k;xs=[r for r in range(m) if r%3];idx={r:i for i,r in enumerate(xs)}
    rows=[]
    for r in range(3*m):
        if r%3==0:continue
        row=np.zeros(len(xs));row[idx[r%m]]=1
        for a in range(1,Amax+1):
            z=2**a*r-1
            if z%3:continue
            y=z//3%m
            if y%3:row[idx[y]]-=max(4/3,2**a/3)**(-p/q)
        rows.append(row)
    out=linprog(np.ones(len(xs)),A_ub=np.array(rows),b_ub=np.full(len(rows),-.02),
                bounds=[(1,None)]*len(xs),method="highs")
    if not out.success:raise RuntimeError(out.message)
    return dict(modulus=m,p=p,q=q,max_a=Amax,denominator=1000,
                weights={str(r):round(v*1000) for r,v in zip(xs,out.x)},
                design="numeric LP proposal only; rounded weights must pass rational row checker")

if __name__=="__main__":
    print(json.dumps([propose(3,3,5,12),propose(6,13,20,12)],sort_keys=True,indent=1))

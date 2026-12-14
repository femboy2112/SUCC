"""High-precision harmonic floor-mass interval, no secondary rounding."""
from fractions import Fraction as F
from stellar_stability_independent import T, decompose, DEPTHS
import json

H=65536
Ks=(256,16384)
A=2**80
weights=[0]+[A//n for n in range(1,H+1)]
S=sum(weights)
Q=[sum(weights[:K+1]) for K in Ks]
nodes=set(range(1,H+1));frontier=nodes.copy();edges={};rows=[]
for d in range(129):
    if d in DEPTHS:
        groups,_=decompose(nodes,edges)
        for K,R in zip(Ks,Q):
            numerator=missing=0
            for _,order,_,_ in groups:
                p=sum(weights[x] for x in order if x<=H)
                q=sum(weights[x] for x in order if x<=K)
                numerator+=max(0,p*R-q*S)
                if not q:missing+=p
            deficit=F(numerator,S*R);e=F(missing,S)
            error=F(H+K,A)
            # Each floor-normalized law differs from exact harmonic by <= cutoff/A.
            row=dict(H=H,K=K,depth=d,regions=len(groups),deficit=str(deficit),missing=str(e),
                     tv_error=str(error),deficit_percent=100*float(deficit))
            if len(groups)==1:assert deficit==e==0
            rows.append(row)
            print(json.dumps(row),flush=True)
    if d<128:
        nxt=set()
        for x in frontier:
            y=T(x);edges[x]=y
            if y not in nodes:nxt.add(y)
        nodes.update(nxt);frontier=nxt
with open('stellar_harmonic_refinement_receipt.json','w') as f:json.dump(rows,f,indent=2)

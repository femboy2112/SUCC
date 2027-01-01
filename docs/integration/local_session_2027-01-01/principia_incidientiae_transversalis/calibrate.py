#!/usr/bin/env python3
"""Field incidence calibration with two genuinely parallel mixed chords."""
import json
from pathlib import Path
from math import gcd
P=Path(__file__).resolve().parent
p=521;u=65;birth=131;D=p*(1+1000*p);M=256;K=32
def label(n):
    s=4*pow(16,n-u-1,p)%p
    a=0 if n<birth else (-s*pow(4,-1,p))%p
    return s,a
a,b=128,132
x=label(a);y=label(b)
x2=tuple(16*v for v in x);y2=tuple(16*v for v in y)
for n,z in [(a,x),(b,y),(a+1,x2),(b+1,y2)]:
    assert tuple(v%p for v in z)==label(n)
    assert z[0]*M<D and z[1]*K<D
d=tuple(v-u for u,v in zip(x,y));d2=tuple(v-u for u,v in zip(x2,y2))
assert d2==tuple(16*v for v in d) and d!=d2
assert d[0]*d2[1]-d[1]*d2[0]==0
assert d[0]*(x2[1]-x[1])-d[1]*(x2[0]-x[0])!=0 # distinct affine lines
g=gcd(*d);e=tuple(v//g for v in d);dv=e[0]+4*e[1]
assert 4*e[1]*pow(dv,-1,p)%p==pow(16,b-a,p)
# mutate lag or erase birth while asserting the same exact projective direction
assert 4*e[1]*pow(dv,-1,p)%p!=pow(16,b-a+1,p)
assert y[1]%p!=0 and label(b+2)!=tuple(v%p for v in y2)
out=dict(p=p,birth=birth,D=D,M=M,K=K,times=[a,b,a+1,b+1],points=[x,y,x2,y2],
         displacement=[d,d2],primitive=e,decoded_lag=b-a,parallel_distinct_lines=True,
         changed_lag_rejected=True,scalar_primary_erase_rejected=True,
         note='Field-label calibration only; not literal BBP forcing.')
(P/'calibration_receipt.json').write_text(json.dumps(out,indent=1))
print('mixed ray multiplicity two calibration passed')

#!/usr/bin/env python3
"""Exact cyclotomic subgroup Gram checks; no floating phases."""
from collections import Counter
from math import gcd
import json

def verify(p,a):
    Q=p**a;T=Q//p;L=Q//p;count=0;nonzero=0
    for u in range(a):
        J=p**u;R=p**max(0,a-u-2);shifts=[pow(16,-d,Q) for d in range(0,T,J)]
        for c in (1,2):
            if gcd(c,p)!=1:continue
            for delta in range(0,min(T,81)):
                A=c*(pow(16,-delta,Q)-1)%Q
                C=Counter(A*z%Q for z in shifts)
                if delta%R==0:
                    assert C=={A:len(shifts)};nonzero+=1
                else:
                    # exact zero iff all p coefficients in each cyclotomic fiber coincide
                    for r in {j%L for j in C}:
                        assert len({C[r+k*L] for k in range(p)})==1
                count+=1
    return {'p':p,'exponent':a,'checks':count,'nonzero':nonzero}
if __name__=='__main__':
    print(json.dumps({'cases':[verify(p,a) for p in (3,5) for a in range(2,6)],'scope':'Exact local subgroup autocorrelation via integer cyclotomic coefficient reduction.'},indent=2))

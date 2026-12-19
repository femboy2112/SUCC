"""Exact four-cell null-aperture/transverse-primitive diagnostics on tiny shells."""
from fractions import Fraction as F
from itertools import product
from math import lcm
from certificate import poles, tape, fresh

def run(B, width, threshold):
    P,Q=tape(2*B-1),tape(2*B-1,"Q")
    L=lcm(*(d for n in range(1,2*B) for ch in ("P","Q") for _,d in poles(n,ch)))
    ps=fresh(B,True)
    pp=1
    for p in ps: pp*=p
    rest=L//pp
    coords=[L//p * pow(L//p,-1,p) for p in ps]
    base=(L//rest)*pow(L//rest,-1,rest) if rest>1 else 0
    N=[int(L*(P[n]-Q[n]))%L for n in range(B,2*B)]
    Y=[int(L*(2*P[n]-Q[n]))%L for n in range(B,2*B)]
    cells=[[0,0],[0,0]]
    def distance(t): return min(t%L,(-t)%L)
    def flags(a):
        ns=sum(distance(a*x)**2 for x in N)
        near=ns*width.denominator**2<=B*L*L*width.numerator**2
        # Primitive q=1 tent sum, common denominator L.
        ts=sum(16*max(0,L-16*distance(a*(x-y)))-L for x in Y for y in Y)
        assert ts>=0
        bad=ts*threshold.denominator>=threshold.numerator*B*B*L
        return int(near),int(bad)
    for values in product(*(range(1,p) for p in ps)):
        a=(base+sum(v*c for v,c in zip(values,coords)))%L
        i,j=flags(a)
        cells[i][j]+=1
    n=sum(sum(row) for row in cells)
    assert n==__import__("math").prod(p-1 for p in ps)
    near=sum(cells[1])
    bad=cells[0][1]+cells[1][1]
    return {"B":B,"width":str(width),"tent_threshold":str(threshold),"primes":ps,
            "cells_rows_null_false_true_cols_bias_false_true":cells,
            "bias_unconditional":str(F(bad,n)),
            "bias_conditional":str(F(cells[1][1],near)) if near else None,
            "canonical_flags":flags(1)}

if __name__=="__main__":
    import json
    print(json.dumps({"status":"exact finite factorial control; no limiting law",
                      "cases":[run(2,F(1,32),F(8)),run(3,F(1,32),F(6)),
                               run(3,F(1,16),F(6))]},indent=2))

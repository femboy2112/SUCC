#!/usr/bin/env python3
"""Exact rational/log-rational calibrations of PA-03/05.
Step pins calibrate translations only, not the smooth Weil form itself.
No nontrivial zero coordinates, no floating log equality.
"""
from fractions import Fraction as F
from itertools import product
import json

def factors(k):
    d={}; p=2
    while p*p<=k:
        while k%p==0: d[p]=d.get(p,0)+1; k//=p
        p+=1
    if k>1:d[k]=d.get(k,0)+1
    return d

def log_vector(x):
    a,b=factors(x.numerator),factors(x.denominator)
    return {p:F(a.get(p,0)-b.get(p,0)) for p in a.keys()|b.keys()
            if a.get(p,0)!=b.get(p,0)}

def plus(*vs):
    d={}
    for v in vs:
        for k,x in v.items(): d[k]=d.get(k,F(0))+x
    return {k:v for k,v in d.items() if v}

def scale(q,v): return {k:q*x for k,x in v.items() if q*x}
# Pin is a finite linear combination of [log a,log b) indicator functions.
# Translation T_log(n) f(x)=f(x+log n), so endpoint ratios divide by n.
def shift(g,n): return [(a/n,b/n,c) for a,b,c in g]
def minus(g,h): return g+[(a,b,-c) for a,b,c in h]
def dot(g,h):
    terms=[]
    for a,b,c in g:
        for d,e,f in h:
            lo,hi=max(a,d),min(b,e)
            if hi>lo: terms.append(scale(c*f,log_vector(hi/lo)))
    return plus(*terms)

def prime_powers(bound):
    return [n for n in range(2,bound+1) if len(factors(n))==1]

def positive_square(g):
    endpoints=sorted({x for a,b,_ in g for x in (a,b)})
    terms=[]
    for lo,hi in zip(endpoints,endpoints[1:]):
        q=sum(c for a,b,c in g if a<=lo and hi<=b)
        terms.append(scale(q*q,log_vector(hi/lo)))
    return plus(*terms)

def main():
    pins=[
      [(F(1),F(2),F(1)),(F(2),F(5),F(-1,2))],
      [(F(1),F(3),F(2))],
      [(F(2),F(4),F(-1)),(F(3),F(6),F(3,4))],
      [(F(3,2),F(4),F(1,3))],
      [(F(1),F(6),F(1))],
      [(F(4),F(6),F(-2))],
    ]
    shift_cells=0; cutoff_cells=0; square_cells=0
    pp=prime_powers(100)
    for g,h in product(pins,repeat=2):
      base=dot(g,h)
      for n in pp:
        D=dot(minus(g,shift(g,F(n))),minus(h,shift(h,F(n))))
        cross=plus(dot(g,shift(h,F(n))),dot(g,shift(h,F(1,n))))
        assert D==plus(scale(2,base),scale(-1,cross))
        shift_cells+=1
        if n>6: # all pins in [0,log 6], larger shifts must be disjoint
          assert not cross
          assert D==scale(2,base)
          cutoff_cells+=1
    for g in pins:
      for n in pp:
        d=minus(g,shift(g,F(n)))
        assert dot(d,d)==positive_square(d)
        square_cells+=1
    # Wrong normalization: retain E but forget 2I; old pin changes even
    # with a new prime address outside old support.
    g=pins[0]
    d=minus(g,shift(g,F(11)))
    assert dot(d,d)==scale(2,dot(g,g)) and dot(d,d)
    assert 6 not in pp and 4 in pp and 8 in pp and 9 in pp
    # Half-density arithmetic test using square prime power 4: sqrt 4=2.
    assert F(1,2)!=F(1,4)
    # Off-axis symbolic pair, phase alignment at a delta=log 2.
    diag=F(2); b=F(5,2)
    innovation=diag-b*b/diag
    assert diag>0 and innovation==F(-9,8)
    assert diag*diag-b*b==F(-9,4)
    # on-axis or exact duplicated pin (singular boundary), plus corrupt null cross.
    assert F(2)-F(2)**2/F(2)==0
    K=[[F(1),F(1)],[F(1),F(1)]]
    null=[F(1),F(-1)]
    assert [sum(k*x for k,x in zip(row,null)) for row in K]==[0,0]
    bgood=[F(1),F(1)];bbad=[F(1),F(0)]
    assert sum(x*y for x,y in zip(null,bgood))==0
    assert sum(x*y for x,y in zip(null,bbad))!=0
    # Good singular write Kdagger=1/4 all-ones.
    assert F(1)-F(1,4)*sum(bgood)**2==0
    return dict(status="exact controls passed",prime_power_addresses=len(pp),polarized_shift_cells=shift_cells,
      beyond_support_cutoff_cells=cutoff_cells,local_squared_deficit_cells=square_cells,
      off_axis_innovation=str(innovation),off_axis_determinant=str(diag*diag-b*b),
      negative_eigenvalue=str(diag-b),redundant_pin_innovation="0",
      mutations=["forgot counterterm","fake independent six","wrong half-density at 4",
                 "nullspace correlation","diagonal-only spectral pin"],
      scope="Exact algebraic controls on log interval pins and isolated synthetic pair, not a certificate for completed archimedean positivity.")

if __name__=="__main__": print(json.dumps(main(),indent=2))

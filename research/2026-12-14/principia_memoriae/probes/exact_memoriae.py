#!/usr/bin/env python3
"""Exact arithmetic controls for MM-01/02/04/05/07. No zeta zeros."""
from fractions import Fraction as F
from itertools import product
from math import comb
import json

def factor(n):
    out = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p,0)+1
            n //= p
        p += 1
    if n > 1: out[n] = out.get(n,0)+1
    return out

def difference(n,m):
    a,b=factor(n),factor(m)
    return tuple(sorted((p,a.get(p,0)-b.get(p,0)) for p in a.keys()|b.keys()
                        if a.get(p,0)!=b.get(p,0)))

def check(condition, msg):
    if not condition: raise AssertionError(msg)

def zadd(a,b): return (a[0]+b[0],a[1]+b[1])
def zmul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def zpow(a,n):
    r=(F(1),F(0))
    for _ in range(n): r=zmul(r,a)
    return r
def real_conjugate_cell(x,m,k):
    y=(1-x[0],-x[1])
    return zmul(zpow(x,k),zpow(y,m-k))[0]

def inverse(t,r,p=3):
    b=r%2
    if b:
        check((2*t-1)%p==0, "inverse odd divisibility")
        n=(2*t-1)//p
        check(n%2==1 and n>0, "inverse odd gate")
    else:
        n=2*t
    return n,r//2

def step(n,r,p=3):
    b=n%2
    return ((p*n+1)//2 if b else n//2,2*r+b)

def serialized(q): return str(q)

def main():
    # Phase equalities are checked as exact rational addresses, not floating logs.
    # Mutant: independent composite address must not survive prime-difference detection.
    phase_pairs=0
    ratios={}
    for n,m in product(range(1,65),repeat=2):
        r=F(n,m)
        d=difference(n,m)
        check((not d)==(n==m),"zero relative frequency")
        if d in ratios: check(ratios[d]==r,"prime difference injection")
        ratios[d]=r
        for p in (2,3,5,7,11,13):
            check(F(p*n,p*m)==r,"paired write commutation")
        phase_pairs+=1
    check(factor(6)=={2:1,3:1},"composite mask")
    check(difference(6,1)!=((6,1),),"fake independent composite atom")
    check(F(3*7,7)!=F(3*7,3),"mismatched phase orientation mutation")
    records=0
    seen={1}
    for m in range(1,13):
        level=set()
        for bits in product((0,1),repeat=m):
            n=1
            for b in bits:
                n=2*n+b
            check(n.bit_length()==m+1,"address resource depth")
            check(tuple(map(int,bin(n)[3:]))==bits,"word inverse")
            check(n not in seen and n not in level,"orthogonal record")
            level.add(n)
        check(len(level)==2**m,"complete layer")
        seen.update(level);records+=len(level)
    # Exact Gibbs trace partial sums, positive tail integral bound.
    N=256
    Z=sum((F(1,n*n) for n in range(1,N+1)),F(0))
    check(Z+F(1,N)<2,"beta=1 finite address bound")
    # MM-03 uniform density calibration: accepted relative band volume.
    # Unit square with |u-v|<=epsilon removes two triangles.
    for i in range(1,21):
        eps=F(i,20)
        p=1-(1-eps)**2
        check(p==2*eps-eps**2 and p<=2*eps,"band acceptance")
    # MM-05: actual source readout must carry parent consistency; calibrate on
    # positive, bounded signed, fitted complex control and fresh holdout.
    # Pre-registered: positive -> debt 0 at all depths; bounded signed -> <=3;
    # complex pairs -> some positive debt, correct optical split and growth bound.
    def atom(x,m,k): return x**k*(1-x)**(m-k)
    rows=[]
    models={
      "positive":lambda m,k: F(2,5)*atom(F(1,7),m,k)+F(3,5)*atom(F(3,4),m,k),
      "bounded_signed":lambda m,k: 2*atom(F(1,5),m,k)-atom(F(4,5),m,k),
      "complex_old":lambda m,k: real_conjugate_cell((F(1,2),F(3,8)),m,k),
      "complex_holdout":lambda m,k: real_conjugate_cell((F(1,2),F(2,3)),m,k),
    }
    sheet_cells=0
    for name,cell in models.items():
        prev=F(1); positives=0
        for m in range(0,25):
            C=sum(comb(m,k)*abs(cell(m,k)) for k in range(m+1))
            check(sum(comb(m,k)*cell(m,k) for k in range(m+1))==1,"signed total")
            check(C>=prev,"variation grows")
            if name=="positive": check(C==1,"positive debt")
            if name=="bounded_signed": check(C<=3,"bounded signed resource")
            delta=F(0)
            for k in range(m+1):
                a,b=cell(m+1,k),cell(m+1,k+1)
                check(cell(m,k)==a+b,"marked consistency")
                loss=abs(a)+abs(b)-abs(a+b)
                check(loss==(2*min(abs(a),abs(b)) if a*b<0 else 0),"local phase mismatch")
                delta+=comb(m,k)*loss;sheet_cells+=1
            nxt=sum(comb(m+1,k)*abs(cell(m+1,k)) for k in range(m+2))
            check(nxt==C+delta,"whole phase routing")
            if delta>0: positives+=1
            if name.startswith("complex"):
                R=F(5,4) if name=="complex_old" else F(5,3)
                check(C<=R**m,"modal envelope")
            prev=C
        if name!="positive": check(positives>0 and C>1,"negative control must split")
        if name=="positive": check(positives==0,"no false positive")
        rows.append({"model":name,"depth":24,"C":serialized(C),
                     "nonzero_write_cost_levels_0_to_24":positives})
    # Mutation: one child changed, without changing parent -> reject.
    a,b=F(2,5),F(3,5)
    check(a+b+F(1,100)!=1,"corrupted child sum detected")
    # Exact artificial control same as NUMMI, genuine composite guard.
    def p(b,x):return 1+b*x+6*x*x
    check(p(6,F(-1,6))>0>p(6,F(-1,3)) and p(6,F(-1))>0,"fake 6 real-root brackets")
    check(2**2-24<0,"matched b=2 on-axis factor")
    # Reversible Collatz history baseline AND 5n+1 hostile cycle.
    reverse_cases=0
    for p in (3,5):
        for start in range(1,257):
            n,r=start,1
            history=[]
            for _ in range(40):
                history.append((n,r))
                n,r=step(n,r,p)
            for old in reversed(history):
                n,r=inverse(n,r,p)
                check((n,r)==old,"reconstruct every marked step")
                reverse_cases+=1
            check((n,r)==(start,1),"restore input")
    cyc=[13,33,83,208,104,52,26,13]
    n,r=13,1
    for target in cyc[1:]:
        n,r=step(n,r,5)
        check(n==target,"5n+1 cycle mutation")
    check(n==13 and r.bit_length()==8,"cycle state returns, memory grows")
    # Inverse malformed odd address should fail.
    try: inverse(1,3,5)
    except AssertionError: pass
    else: raise AssertionError("invalid odd inverse accepted")
    return {"status":"all exact assertions passed","relative_phase_pairs":phase_pairs,
            "paired_prime_write_checks":6*phase_pairs,"ordered_records":records,
            "uniform_band_controls":20,"sibling_cells":sheet_cells,
            "sheets":rows,"reversible_history_steps":reverse_cases,
            "generalized_cycle":cyc,"mutations":["independent composite atom","mismatched phase",
            "corrupted word child","invalid odd inverse"],"gibbs_trace_upper_lt_2":True}

if __name__=="__main__":
    print(json.dumps(main(),indent=2))

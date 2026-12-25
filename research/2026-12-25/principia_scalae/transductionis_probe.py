"""Exact binary/ternary carried-state receipts; standard library, no external digits."""
from collections import Counter
from bisect import bisect_right
from fractions import Fraction as F
import json

POLES=((7,4),(4,-2),(3,-1),(2,-1))


def r(n):
    return sum((F(c,8*n-b) for b,c in POLES),F(0))


def rational_r(n):
    return F(120*n*n-89*n+16,(2*n-1)*(4*n-1)*(8*n-7)*(8*n-3))


def vp(x,p):
    if not x: raise ValueError("zero valuation not finite")
    n=0
    while x%p==0:
        n+=1
        x//=p
    return n


def residue(x,mod):
    if mod==1:return 0
    return x.numerator*pow(x.denominator,-1,mod)%mod


def binary_clock(n,u):
    mod=2**u
    return sum((pow(16,j,mod)*residue(r(n-j),mod)
                for j in range((u+3)//4)),0)%mod


def birth(a):
    D=3**a
    return (D+7)//8 if a%2==0 else (D+1)//4


def shell_endpoints(a):
    return (1,6) if a%2==0 else (2,3)


def event_rows(a,k):
    M=3**(a-k+1); tau=3**(k-1); mod=3**k
    L,R=shell_endpoints(a)
    out=[]
    for m in range(1,R*tau):
        if vp(m,3)>=k:continue
        for b,c in POLES:
            d=M*m
            if (d+b)%8:continue
            n=(d+b)//8
            clock=b*pow(8,-1,tau)%tau if tau>1 else 0
            inc=residue(F(c*tau,m),mod)*pow(16,-clock,mod)%mod
            out.append((n,m,b,c,inc))
    return sorted(out)


def ideal_cells(a,k,events):
    L,R=shell_endpoints(a); tau=3**(k-1); mod=3**k
    knots=sorted({L*tau,R*tau}|{m for n,m,b,c,inc in events if L*tau<m<R*tau})
    vals=[]
    accum=0
    at=0
    by_m=sorted(events,key=lambda e:e[1])
    for left,right in zip(knots,knots[1:]):
        while at<len(by_m) and by_m[at][1]<=left:
            accum=(accum+by_m[at][4])%mod
            at+=1
        vals.append((left,right,accum))
    return vals


def event_states(a,u,k):
    """Direct chronological recurrence in the retained primary: no full fractions."""
    mod=3**k; D=3**a; tau=3**(k-1)
    events=event_rows(a,k)
    cells=ideal_cells(a,k,events); lefts=[c[0] for c in cells]
    clock=[binary_clock(n,u) for n in range(2**u)]
    H=0; j=0
    for n in range(birth(a),birth(a+1)):
        while j<len(events) and events[j][0]<=n:
            H=(H+events[j][4])%mod
            j+=1
        i=bisect_right(lefts,F(8*n*tau,D))-1
        yield n,i,clock[n%2**u],pow(16,n,mod)*H%mod,H,cells[i][2]


def exact_states(N):
    U=F(0)
    out=[U]
    for n in range(1,N+1):
        U=16*U+r(n)
        out.append(U)
    return out


def model_counts(a,u,k):
    tau=3**(k-1); mod=3**k; L,R=shell_endpoints(a)
    cells=ideal_cells(a,k,event_rows(a,k))
    model=Counter()
    for i,(left,right,H) in enumerate(cells):
        count=Counter(pow(16,t,mod)*H%mod for t in range(tau))
        for b in range(2**u):
            for z,num in count.items():
                model[i,b,z]=F((right-left)*num,(R-L)*tau*tau*2**u)
    return model


def joint_tv(a,u,k):
    cnt=Counter((i,b,z) for n,i,b,z,H,H0 in event_states(a,u,k))
    steps=birth(a+1)-birth(a)
    model=model_counts(a,u,k)
    assert sum(model.values())==1
    tv=sum((abs(F(cnt[key],steps)-model[key]) for key in set(cnt)|set(model)),F(0))/2
    return tv


def selected_prefix(n,U):
    """Certify the exact completed floor using rational lower/upper BBP tail."""
    t=F(0)
    for K in range(1,121):
        j=n+K
        t+=r(j)/16**K
        # PP-01 implies T_j <= (8j+1)^(-2).
        upper=t+F(1,16**K*(8*j+1)**2)
        lo=U+t; hi=U+upper
        if lo.__floor__()==hi.__floor__():
            return lo.__floor__(),K
    raise AssertionError("floor not interval-certified")


def receipt():
    states=exact_states(birth(8))
    checked=0
    for a in range(1,8):
        k=min(3,(a+2)//2)
        for n,i,b,z,H,H0 in event_states(a,4,k):
            self_u=states[n]
            assert b==residue(self_u,16)
            assert z==residue(3**a*self_u,3**k)
            checked+=1
    rows=[]
    for a,u,k in ((4,2,2),(6,2,2),(8,2,2),(10,2,2),(7,3,3),(9,3,3)):
        tv=joint_tv(a,u,k)
        rows.append({"a":a,"u":u,"k":k,"shell_ticks":birth(a+1)-birth(a),
                     "cells":len(ideal_cells(a,k,event_rows(a,k))),
                     "tv":str(tv),"tv_decimal":round(float(tv),9)})
    A_prev=0; U_prev=states[0]
    floor_crossings=0; max_tail_terms=0; digits=[]
    for n in range(1,81):
        A,K=selected_prefix(n,states[n]); max_tail_terms=max(max_tail_terms,K)
        d=A-16*A_prev; assert 0<=d<16
        digits.append(d); floor_crossings+=A!=states[n].__floor__()
        A_prev=A
    return {"scope":"exact rational checks; finite receipt is not normality evidence",
            "exact_state_matches":checked,"joint_tv":rows,
            "certified_floor_ticks":80,"floor_corrections":floor_crossings,
            "max_needed_tail_terms":max_tail_terms,
            "digit_sum":sum(digits)}


if __name__=="__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))

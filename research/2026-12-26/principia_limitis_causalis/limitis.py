"""Exact causal spectral measurements, signed wrapping, finite cycle guard.
No unrestricted stopping oracle and no claim of universal Collatz normalization.
"""
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
from dataclasses import dataclass
from itertools import product
from math import factorial, prod, floor, ceil
from functools import lru_cache
import importlib.util

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("limitis_pingpong",HERE.parent/"principia_pingpong_arithmetici/pingpong.py")
PP=importlib.util.module_from_spec(spec)
# dataclasses need the module registered, including under importlib loading
import sys
sys.modules[spec.name]=PP
spec.loader.exec_module(PP)
DB=PP.DB;GC=PP.GC

def turn(x):
    if type(x) is not int or x<=0 or not x%2:raise ValueError("positive odd seed")
    r=PP.turn((x-1)//2)
    return 2*r["end"]+1,r["a"]

def literal(x):
    z=3*x+1;a=(z&-z).bit_length()-1
    return z>>a,a

def raw_history(x,n):
    if type(n) is not int or n<0:raise ValueError("finite budget")
    if type(x) is not int or x<=0 or not x%2:raise ValueError("positive odd seed")
    xs=[x];a=[]
    for _ in range(n):
        x,v=turn(x);xs.append(x);a.append(v)
    return xs,a

def wrapping(x,n):
    xs,labels=raw_history(x,n)
    r=F(1);V=0;ks=[F(x-1)];scales=[r];raw=[]
    for i,a in enumerate(labels):
        raw.append(r/3);ks.append(r*F(4-2**a,3))
        r*=F(2**a,3);scales.append(r);V+=a
        assert sum(ks)==r*(xs[i+1]-1)
    plus=[k for k in ks if k>0];minus=[-k for k in ks if k<0]
    G=sum(plus,F());N=sum(minus,F())
    f=[k*3**j for j,k in enumerate(ks)]
    assert all(k.denominator==1 for k in f)
    D=GC.apply(1,F(3),f)
    assert GC.apply(-1,F(3),D)==f
    assert D[-1]==2**V*(xs[-1]-1) and G-N==r*(xs[-1]-1)
    return dict(x=xs,labels=labels,V=V,R=r,scales=scales,kicks=ks,
                raw_widths=raw,plus=plus,minus=minus,G=G,N=N,
                integer_lanes=f,scaled_residue=D,normalized_residue=xs[-1]-1)

def moment_history(w,p,s=1):
    if type(p) is not int or p<1:raise ValueError("positive integral moment")
    q=F(3)**p
    lanes={key:[q**j*func(k)**p for j,k in enumerate(w["kicks"])]
           for key,func in (("plus",lambda k:max(k,0)),("minus",lambda k:max(-k,0)))}
    transformed={key:GC.apply(F(s),q,v) for key,v in lanes.items()}
    for key,v in lanes.items():assert GC.apply(-F(s),q,transformed[key])==v
    # Prefix sums separately from arbitrary Gamma shapes.
    exact={key:[v/q**j for j,v in enumerate(GC.apply(1,q,raw))]
           for key,raw in lanes.items()}
    return dict(lanes=lanes,transformed=transformed,moments=exact)

def borwein_mass(widths,A):
    """Exact continuous aperture mass using the truncated-power volume law."""
    b=tuple(F(x) for x in widths);A=F(A)
    if any(x<=0 for x in b) or A<0:raise ValueError("positive widths, nonnegative aperture")
    if not b:return F(1)
    G=sum(b);m=len(b)
    if A>=G:return F(1)
    if A==0:return F(0)
    delta=G-A;num=F()
    for bits in product((0,1),repeat=m):
        z=delta-2*sum((x for x,j in zip(b,bits) if j),F())
        if z>0:num+=(-1)**sum(bits)*z**m
    v=1-2*num/(factorial(m)*prod(2*x for x in b))
    assert 0<=v<1
    return v

def heat_box_interval(z,tol=F(1,64)):
    """Rational enclosure of 1/(exp(z)-1), z>0; no floating decisions."""
    z=F(z);tol=F(tol)
    if z<=0 or tol<=0:raise ValueError("positive argument and tolerance")
    # Cheap bound for large z, via e^z >= 1+z.
    if 1/z<=tol:return F(0),tol
    # Taylor lower bound and positive geometric remainder upper bound.
    term=F(1);S=F(1);m=0
    while True:
        m+=1;term*=z/m;S+=term
        r=z/(m+2)
        if r<1:
            upper=S+(term*z/(m+1))/(1-r)
            lo,hi=1/(upper-1),1/(S-1)
            if hi-lo<=tol/2:
                grid=tol/4
                return floor(lo/grid)*grid,ceil(hi/grid)*grid

def heat_enclosure(w,aggregate_aperture=False):
    """Certified dimensionless normalized trace, independent of direct sum sign.
    epsilon = pi*t in the classical Poisson trace.
    """
    plus=w["plus"];minus=([w["N"]] if w["N"] else []) if aggregate_aperture else w["minus"]
    m=len(plus)+len(minus)
    eps=2*w["R"]/(m+1)
    p=[heat_box_interval(eps/b) for b in plus]
    n=[heat_box_interval(eps/b) for b in minus]
    lo=eps/w["R"]*(sum((a for a,b in p),F())-sum((b for a,b in n),F()))
    hi=eps/w["R"]*(sum((b for a,b in p),F())-sum((a for a,b in n),F()))
    # Analytic theorem gives root <=1, nonroot >=3 (after first accelerated step).
    eligible=bool(w["labels"]) or w["x"][0]!=3
    return dict(epsilon=eps,lo=lo,hi=hi,eligible=eligible,
                root=(hi<2 if eligible else None),nonroot=(lo>2 if eligible else None),
                plus=p,minus=n)

@lru_cache(maxsize=64)
def finite_weights(q,s,n):
    coef=GC.coefficients(s,n)
    return tuple((1-q)**s*c*q**j for j,c in enumerate(coef))

def gamma_window(states,q,s=1):
    """Exact rational normalized negative binomial observer at positive integral shape.
    Missing mass is retained, not assigned to a fictional state.
    """
    q=F(q)
    if not 0<q<1 or type(s) is not int or s<1:raise ValueError("0<q<1, integral positive shape")
    if not states:raise ValueError("nonempty prefix")
    weights=finite_weights(q,s,len(states));mass=defaultdict(F)
    for v,c in zip(states,weights):mass[v]+=c
    tail=1-sum(mass.values());E=sum((v*v for v in mass.values()),F())
    hi=E+2*tail*max(mass.values())+tail*tail
    assert 0<=tail<1 and E<=hi<=1
    root=mass.get(1,F())
    return dict(mass=dict(mass),tail=tail,energy=(E,hi),root=(root,root+tail))

def orbit_prefix(x,n):
    xs=[x];seen={x:0}
    for i in range(1,n+1):
        x,_=turn(x)
        if x in seen:return dict(prefix=xs,tau=seen[x],period=i-seen[x],repeat=x)
        seen[x]=i;xs.append(x)
    return dict(prefix=xs,tau=None,period=None,repeat=None)

def exact_periodic_mass(prefix,tau,p,q):
    """Shape one, exact full mass for authenticated periodic suffix."""
    q=F(q)
    if not 0<q<1 or not (0<=tau<len(prefix) and p>=1 and len(prefix)==tau+p):
        raise ValueError("lasso dimensions")
    if len(set(prefix))!=len(prefix):raise ValueError("not first-repeat lasso")
    return {x:(1-q)*q**j/(1-q**p if j>=tau else 1) for j,x in enumerate(prefix)}

def baseline(q):
    q=F(q)
    if not 0<q<1:raise ValueError("0<q<1")
    return (1-q)/(1+q)

def energy_lasso(tau,p,q):
    q=F(q);e=baseline(q)
    if type(tau) is not int or tau<0 or type(p) is not int or p<1:raise ValueError("lasso")
    return e*(1+2*q**(2*tau+p)/(1-q**p))

def cycle_threshold(pmin,q):
    return energy_lasso(0,pmin,q)

def period_minimum_bound(p):
    """Necessary integer cycle minimum bound from P>3^p and x_i>=m."""
    if type(p) is not int or p<1:raise ValueError("positive period")
    P=2**(3**p).bit_length()
    def possible(m):return P*m**p<=(3*m+1)**p
    lo,hi=0,1
    while possible(hi):lo,hi=hi,2*hi
    while hi-lo>1:
        m=(lo+hi)//2
        if possible(m):lo=m
        else:hi=m
    assert (lo==0 or possible(lo)) and not possible(lo+1)
    return lo

def cycle_guard(cap):
    """Exact exclusions for primitive odd periods <=cap, from finite min bank.
    No dependence on empirical density or an externally known verification bound.
    """
    bounds=[period_minimum_bound(p) for p in range(1,cap+1)]
    M=max(bounds);counts=defaultdict(int);unresolved=[];max_steps=0
    for x in range(5,M+1,2):
        if x%3==0:continue
        y=x
        for j in range(1,cap+1):
            y,_=literal(y)
            if y<=x:break
        max_steps=max(max_steps,j)
        if y<x:counts["strict_descent"]+=1
        elif y==x:counts["return"]+=1;unresolved.append((x,j))
        else:counts["no_return_at_cap"]+=1
    return dict(cap=cap,bounds=bounds,max_minimum=M,max_period=bounds.index(M)+1,
                counts=dict(counts),unresolved=unresolved,max_steps=max_steps,
                excluded=not unresolved)

def inverse_root_chain(length):
    """Known terminating arbitrarily deep family; strictly increasing inverse steps."""
    xs=[1]
    for _ in range(length):
        y=xs[-1];a=3
        while True:
            numerator=2**a*y-1
            if numerator%3==0 and numerator//3%3:
                x=numerator//3
                assert x>y and literal(x)==(y,a)
                break
            a+=1
        xs.append(x)
    return xs

def anchor_and_talisman(w,source):
    """Actual inherited TC/DB and signed same-source aperture."""
    x=w["x"][0];DB.unit(x)
    rows=PP.journal((x-1)//2,len(w["labels"]),False)
    native=PP.anchor_bridge((x-1)//2,rows)
    assert native["y1"]==w["x"][-1] and native["V"]==w["V"]
    # DB p=2^V/4^n, LC R=2^V/3^n
    n=len(w["labels"])
    assert native["Z"]*F(4,3)**n==w["G"]-w["N"]
    d=int(w["scaled_residue"][-1]);L=abs(d)
    signed=DB.masked_seam(d,L,source,81,(2*L).bit_length()+1)
    assert signed["decoded"]==d
    return native,signed

def gamma_lag_return(prefix,tau,p,q,k):
    """Exact shape-one lag-return from authenticated lasso."""
    if k<1 or p<1 or tau<0 or not 0<F(q)<1:raise ValueError("positive lag and period, nonnegative transient, 0<q<1")
    if len(prefix)!=tau+p:raise ValueError("lasso")
    return F(q)**tau if k%p==0 else F()


def cyclic_gamma(q,p,s=1):
    """Exact age-residue kernel on a p-cycle for integral Gamma shape."""
    q=F(q)
    if not 0<q<1 or type(p) is not int or p<1 or type(s) is not int or s<1:
        raise ValueError("positive p,s and 0<q<1")
    g=[(1-q)*q**j/(1-q**p) for j in range(p)]
    out=[F(1)]+[F()]*(p-1)
    for _ in range(s):
        out=[sum((out[j]*g[(i-j)%p] for j in range(p)),F()) for i in range(p)]
    assert sum(out)==1
    return out

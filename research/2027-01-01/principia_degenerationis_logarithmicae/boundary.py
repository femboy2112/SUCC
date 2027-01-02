"""Source-locked log boundary: integral torus chart, phase graph and probes."""
from fractions import Fraction as Q
from math import factorial, gcd, comb
from itertools import product

def sparse(a):
    return {k:v for k,v in a.items() if v}

def plus(a,b,c=1):
    return sparse({k:a.get(k,0)+c*b.get(k,0) for k in a.keys()|b.keys()})

def factorial_order(q,r):
    n=q-1; v=0
    while n:
        n//=r; v+=n
    return v

def chart(q,p,other,phase):
    """t_q,t_p,other primes -> X,Y,other primes, in additive log coords."""
    assert q!=p and p>q//2 and p<q and p not in other and q not in other
    assert factorial_order(q,p)==1
    u=phase.get(q,0)
    return (-u,phase.get(p,0)-q*u+sum(factorial_order(q,r)*phase.get(r,0) for r in other),
            {r:phase.get(r,0) for r in other})

def unchart(q,p,other,xy):
    x,y,a=xy
    return {q:-x,p:y-q*x-sum(factorial_order(q,r)*a.get(r,0) for r in other),**a}

def full_residue(q,p,others):
    # X=1/t_q, Y=(product t_r^v_r((q-1)!))/t_q^q; xi endpoint=Y^2.
    return {q:-1},{q:-2*q,p:2,**{r:2*factorial_order(q,r) for r in others}}

def say(v,phase):
    return sum(a*phase.get(r,0) for r,a in v.items())

def moved(edges,b):
    return {(u,v):a+b[v]-b[u] for (u,v),a in edges.items()}

def split_star(edges,vertices):
    """Root-star tree gauge; non-tree edges are signed fundamental cycle holonomy."""
    root=vertices[0]
    h={v:(0 if v==root else edges[root,v]) for v in vertices}
    c={(u,v):a-h[v]+h[u] for (u,v),a in edges.items()}
    return h,c

def rejoin(h,c):
    return {(u,v):a+h[v]-h[u] for (u,v),a in c.items()}

def cyclesum(edges,cycle):
    return sum(edges[u,v] for u,v in zip(cycle,cycle[1:]+cycle[:1]))

def red(a,m):
    a=Q(a)
    if gcd(a.denominator,m)!=1: raise ValueError("non-integral residue")
    return a.numerator*pow(a.denominator,-1,m)%m

def evalpoly(poly,x,y):
    return sum(a*x**i*y**j for (i,j),a in poly.items())

def diff(values,k,l):
    return sum((-1)**(k+l-i-j)*comb(k,i)*comb(l,j)*values[i,j]
               for i in range(k+1) for j in range(l+1))

def newton_coeff(values,d):
    return {(k,l):diff(values,k,l) for k in range(d+1) for l in range(d+1-k)}

def binpoly(k):
    # product (X-i)/k!, exact rational coefficient vector
    a=[Q(1)]
    for i in range(k):
        b=[Q(0)]*(len(a)+1)
        for j,c in enumerate(a):
            b[j]-=i*c; b[j+1]+=c
        a=b
    return [v/factorial(k) for v in a]

def invert_grid(values,d):
    result={}
    for (k,l),delta in newton_coeff(values,d).items():
        for i,a in enumerate(binpoly(k)):
            for j,b in enumerate(binpoly(l)):
                result[i,j]=result.get((i,j),0)+a*b*delta
    return sparse(result)

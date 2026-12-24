"""Exact finite ordinal source and outward-rational energy certificates.
No zero locations, floating point, network or fitted parameters.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, lcm, isqrt, prod
import json
from pathlib import Path

SCALE = 1 << 48

def floor_grid(q):
    return q.numerator * SCALE // q.denominator

def ceil_grid(q):
    return -floor_grid(-q)

@lru_cache(None)
def log_interval_ratio(a, b=1):
    """Atanh expansion after range reduction; outward rational endpoints."""
    if not (a >= b > 0):
        raise ValueError("need a>=b>0")
    k = 0
    while a >= 2*b:
        b *= 2
        k += 1
    def small(a, b):
        z = Q(a-b, a+b)
        m = 22
        total = sum((2*z**(2*j+1)/(2*j+1) for j in range(m)), Q(0))
        tail = 2*z**(2*m+1)/((2*m+1)*(1-z*z))
        return total, total+tail
    lo, hi = small(a,b)
    l2, h2 = small(2,1)
    return floor_grid(lo+k*l2), ceil_grid(hi+k*h2)

def labels(N):
    """Integer prime-power marks (p,k); no fit or zero-driven selection."""
    if N < 1:
        raise ValueError("positive endpoint")
    prime = bytearray(b'\x01')*(N+1)
    prime[:2] = b'\x00\x00'
    for p in range(2,isqrt(N)+1):
        if prime[p]:
            prime[p*p:N+1:p] = b'\x00'*((N-p*p)//p+1)
    marks = [None]*(N+1)
    for p in range(2,N+1):
        if prime[p]:
            n,k=p,1
            while n<=N:
                marks[n]=(p,k)
                n*=p; k+=1
    return marks

def marks_by_lcm(N):
    """Independent exact integer path; recover p from minimal clock ratio."""
    old=1; out=[None]
    for n in range(1,N+1):
        new=lcm(old,n); p=new//old
        if p==1:
            out.append(None)
        else:
            q=n;k=0
            while q%p==0:
                q//=p;k+=1
            if q!=1:
                raise AssertionError("clock ratio is not a prime-power label")
            out.append((p,k))
        old=new
    return out

def prefix_logs(marks, mode="full", fake_at=None):
    """Raw label list is retained; optional projected reading or fake mutation."""
    if mode not in ("full","primitive","powers"):
        raise ValueError(mode)
    out=[(0,0)];lo=hi=0
    for n, mark in enumerate(marks[1:],1):
        if mark and (mode=="full" or (mode=="primitive")== (mark[1]==1)):
            a,b=log_interval_ratio(mark[0]);lo+=a;hi+=b
        if n==fake_at:
            a,b=log_interval_ratio(n);lo+=a;hi+=b
        out.append((lo,hi))
    return out

def square(i):
    a,b=i
    return (Q(0) if a<=0<=b else min(a*a,b*b),max(a*a,b*b))

def cell_energy(lo,hi,n,c):
    """Integral (A-c*x)^2/x^2 on [n,n+1], A in [lo,hi]/SCALE."""
    a,b=Q(lo,SCALE),Q(hi,SCALE)
    u,v=log_interval_ratio(n+1,n)
    u,v=Q(u,SCALE),Q(v,SCALE)
    aa,bb=square((a,b))
    corners=[-2*c*x*y for x in (a,b) for y in (u,v)]
    w=Q(1,n*(n+1))
    return max(0,floor_grid(aa*w+min(corners)+c*c)),ceil_grid(bb*w+max(corners)+c*c)

def window_energy(logs,X,lag=False):
    """Critical sigma=1/2; exact cell integral, full zero-origin lag."""
    if not 1<=X<len(logs):
        raise ValueError("cutoff outside labels")
    low=high=0
    for n in range(1,X):
        a,b=logs[n]; c=Q(1)
        if lag and n>=2:
            u,v=logs[n//2]; a,b=a-v,b-u;c=Q(1,2)
        l,h=cell_energy(a,b,n,c);low+=l;high+=h
    return low,high

def quadrature_enclosure(logs,X,parts=32,lag=False):
    """Independent interval Riemann boxes for positive integrand."""
    lo=hi=0
    for n in range(1,X):
        a,b=logs[n];c=Q(1)
        if lag and n>=2:
            u,v=logs[n//2];a,b=a-v,b-u;c=Q(1,2)
        a,b=Q(a,SCALE),Q(b,SCALE)
        for j in range(parts):
            r,t=Q(n)+Q(j,parts),Q(n)+Q(j+1,parts)
            u,v=square((a-c*t,b-c*r))
            lo+=floor_grid(u/(t*t*parts))
            hi+=ceil_grid(v/(r*r*parts))
    return lo,hi

def intersects(a,b):
    return max(a[0],b[0])<=min(a[1],b[1])

def inverse_coefficients(N):
    """Dirichlet inverse of a(n)=(-1)^(n+1), purely finite."""
    b=[0]*(N+1); b[1]=1
    for n in range(2,N+1):
        b[n]=-sum((1 if d%2 else -1)*b[n//d]
                  for d in range(2,n+1) if n%d==0)
    return b

def factorial_receipt(N):
    marks=labels(N); clocks=[1]*(N+1)
    for n in range(1,N+1):
        clocks[n]=lcm(clocks[n-1],n)
    C=[1]+[factorial(n)//factorial(n//2)**2 for n in range(1,N+1)]
    b=inverse_coefficients(N)
    out=[]
    for n in range(1,N+1):
        window=[(p,k) for p,k in (m for m in marks[n//2+1:n+1] if m)]
        assert len({p for p,k in window})==len(window)
        ratio=clocks[n]//clocks[n//2]
        assert ratio==prod(p for p,k in window)
        parity=prod(mark[0] for d,mark in enumerate(marks) if mark and (n//d)%2)
        assert parity==C[n] and C[n]%ratio==0
        restored=Q(1)
        for d in range(1,n+1):
            restored*=Q(C[n//d])**b[d]
        assert restored==clocks[n]
        if n in (15,16,31,32,63,64,N):
            out.append(dict(n=n,window=window,ratio=str(ratio),
                            factorial_ratio=str(C[n]),lower_carry=str(C[n]//ratio)))
    return dict(rows=out,inverse=b)

def receipt():
    N=1024; marks=labels(N); assert marks==marks_by_lcm(N)
    full=prefix_logs(marks); primitive=prefix_logs(marks,"primitive")
    powers=prefix_logs(marks,"powers"); fake=prefix_logs(marks,fake_at=6)
    assert all((a+c,b+d)==e for (a,b),(c,d),e in zip(primitive,powers,full))
    rows=[]
    for X in (16,64,256,1024):
        E=window_energy(full,X); V=window_energy(full,X,True)
        # 0.70 < 1/sqrt(2) < 0.71: conservative rational bounds.
        assert Q(29,100)**2*E[1]<=V[0]
        assert V[1]<=Q(171,100)**2*E[0]
        rows.append(dict(X=X,full=E,lag=V,fake6=window_energy(fake,X),
                         primitive=window_energy(primitive,X),
                         power_marks=sum(m is not None and m[1]>1 for m in marks[:X+1])))
    assert all(a["full"][1]<b["full"][0] for a,b in zip(rows,rows[1:]))
    boxes=[]
    for lag in (False,True):
        fine=window_energy(full,24,lag)
        coarse=quadrature_enclosure(full,24,16,lag)
        assert coarse[0]<=fine[0]<=fine[1]<=coarse[1]
        boxes.append(dict(lag=lag,analytic=fine,box=coarse))
    # Matched-conductor finite reflection multiplier at hidden p=101:
    # c*d=p, c+d>2sqrt(p) checked without irrational approximation.
    p=101;c=Q(11);d=p/c
    assert c*d==p and 1<d<c<p and (c+d)**2>4*p
    hidden=[None if m is None or m[0]!=p else m for m in marks]
    assert all(m is None for m in hidden[:p])
    return dict(scale=SCALE,source_cut=N,marks=marks,rows=rows,
                independent_boxes=boxes,factorial=factorial_receipt(96),matched_reflection_control={
                    "p":p,"c":str(c),"d":str(d),"sum_squared_minus_4p":str((c+d)**2-4*p),
                    "first_changed_tick":p,"same_gamma_conductor":p*p},
                construction="integer labels and outward rational bounds; no zeros",
                RH_PROVED=False,global_bound_proved=False)

if __name__=="__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))

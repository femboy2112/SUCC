#!/usr/bin/env python3
"""Finite convolution / sampled smooth-pin approximation and genuine prime-shell readout.
No zero positions. Diagnostic only: finite N, FFT/grid quadrature, no error enclosure.
"""
import json, math
import numpy as np
import scipy
from scipy.signal import fftconvolve
from exact_cheb import primes

R=1/8
lam=1.
Xvalues=[2**j for j in range(6,19)]

def get_pin(N,grid):
    dx=R/(2**grid)
    eta=np.array([1/dx])
    half=0
    for j in range(1,N+1):
        r=2**(grid-j)
        box=np.ones(2*r+1);box[[0,-1]]=.5
        box/=dx*box.sum()
        eta=fftconvolve(eta,box)*dx
        half+=r
    x=np.arange(-half,half+1)*dx
    eta=np.maximum(eta,0)
    eta/=np.trapezoid(eta,x)
    g=np.exp(lam*x)*eta
    phi=fftconvolve(g,g[::-1])*dx
    xp=np.arange(-2*half,2*half+1)*dx
    B=float(np.trapezoid(phi*np.exp(xp/2),xp))
    exactB=math.prod(math.sinh(R*2**(-j)*(lam+t))/(R*2**(-j)*(lam+t))
                     for j in range(1,N+1) for t in (-.5,.5))
    assert abs(B-exactB)<1e-8
    return xp,np.maximum(phi,0),B,exactB

def main():
    lim=math.ceil(max(Xvalues)*math.exp(2*R))+1
    p=np.array(primes(lim),dtype=np.int64)
    nlist=[];lweights=[];ks=[]
    for q in p:
        q=int(q);n=q;k=1
        while n<=lim:
            nlist.append(n);lweights.append(math.log(q)/math.sqrt(n));ks.append(k)
            n*=q;k+=1
    n=np.asarray(nlist);w=np.asarray(lweights);k=np.asarray(ks)
    lgn=np.log(n)
    results=[]
    for N,grid in [(4,12),(6,13),(8,14)]:
        xp,phi,B,exactB=get_pin(N,grid)
        rows=[]
        for X in Xvalues:
            a=math.log(X)
            val=w*np.interp(lgn-a,xp,phi,left=0,right=0)
            first=float(val[k==1].sum())
            square=float(val[k==2].sum())
            higher=float(val[k>=3].sum())
            pole=B*(math.sqrt(X)+1/math.sqrt(X))
            u=a+xp
            gamma=float(np.trapezoid(phi*np.exp(-u/2)/(-np.expm1(-2*u)),xp))
            C=pole-first-square-higher-gamma
            R1=B*math.sqrt(X)-first
            assert abs(C-(R1-square-higher+B/math.sqrt(X)-gamma))<1e-8
            rows.append(dict(X=X,main=B*math.sqrt(X),first_prime=first,prime_squares=square,
                            higher_prime_powers=higher,first_prime_residual=R1,
                            completed_correlation=C,archimedean_tail=gamma))
        results.append(dict(finite_convolution_factors=N,grid_exponent=grid,
                        B_quadrature=B,B_finite_product=exactB,result=rows))
    # Independent assembly of the mean-square pair/counterterm ledger (CH-07)
    # on a fixed finite interval, with endpoint pulses included.
    a0,a1=math.log(32),math.log(64)
    aa=np.linspace(a0,a1,2049)
    pp=p[(p>=math.exp(a0-2*R))&(p<=math.exp(a1+2*R))]
    ww=np.log(pp)/np.sqrt(pp)
    G=np.interp(np.log(pp)[:,None]-aa[None,:],xp,phi,left=0,right=0)
    dt=aa[1]-aa[0]
    q=np.full(aa.size,dt);q[[0,-1]]*=.5
    main=B*np.exp(aa/2)
    S=ww@G
    direct=float(np.dot(q,(main-S)**2))
    main_sq=float(np.dot(q,main**2))
    J=G@(q*np.exp(aa/2))
    K=(G*q)@G.T
    cross=float(-2*B*ww@J)
    pair=float(ww@K@ww)
    diagonal=float(np.sum(ww**2*np.diag(K)))
    assert abs(direct-(main_sq+cross+pair))<1e-7
    ledger=dict(prime_count=int(len(pp)),direct=direct,main_squared=main_sq,cross=cross,
                pair=pair,diagonal_pair=diagonal,off_diagonal_pair=pair-diagonal,
                expansion_residual=abs(direct-(main_sq+cross+pair)))
    return dict(status="source diagnostic passed",scipy=scipy.__version__,R=R,tilt=lam,
                finite_pair_ledger=ledger,
      scope="Three finite convolution/grid approximations to the proved smooth pin; not an interval or asymptotic bound. No zero positions.",runs=results)
if __name__=="__main__":print(json.dumps(main(),indent=2))

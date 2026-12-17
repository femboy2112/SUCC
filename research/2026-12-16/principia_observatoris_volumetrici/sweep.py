#!/usr/bin/env python3
"""Float64 exploratory shape sweep. Not a sign certificate.
Optional numpy/scipy only; exact regression uses certificate.py.
No nontrivial zeros or fitted spectral positions.
"""
import math
import json
from functools import lru_cache
from scipy.special import beta, hyp2f1, digamma, jv, gammaln
from scipy.integrate import quad

@lru_cache(None)
def bank(n):
    s=bytearray(b'\1')*(n+1)
    s[:2]=b'\0\0'
    for p in range(2,math.isqrt(n)+1):
        if s[p]:
            s[p*p:n+1:p]=b'\0'*((n-p*p)//p+1)
    out=[]
    for p in range(2,n+1):
        if s[p]:
            pp=p
            while pp<=n:
                out.append((math.log(pp),math.log(p)/math.sqrt(pp)))
                pp*=p
    return out

def corr(m,v):
    if v==0:return 1.
    if v>=1:return 0.
    return ((1-v)**(2*m+1)*(1+v)**(2*m)*beta(.5,m+1)
            /beta(.5,2*m+1)*hyp2f1(-m,.5,m+1.5,((1-v)/(1+v))**2))

def evaluate(m,R):
    c0=digamma(.25)-math.log(math.pi)
    pole=8*R*quad(lambda v:math.cosh(R*v)*corr(m,v),0,1,epsabs=1e-11)[0]
    arch=c0+2*R*quad(lambda v:2*math.exp(-R*v)/(-math.expm1(-4*R*v))
                   *(1-corr(m,v)),0,1,epsabs=1e-10)[0]
    arch+=2*(math.atanh(math.exp(-R))+math.atan(math.exp(-R)))
    prime=2*sum(w*corr(m,u/(2*R)) for u,w in bank(int(math.exp(2*R))))
    return dict(m=m,R=R,value=float(pole+arch-prime),pole=pole,arch=float(arch),prime=float(prime))

def spectral_gamma(m,R):
    # Independent Fourier Bessel integral, same analytic source.
    # For this check only m>=2. Finite cutoff, no rigorous tail claim.
    norm=R*beta(.5,2*m+1)
    const=math.exp(.5*math.log(math.pi)+gammaln(m+1)+(m+.5)*math.log(2))
    def f(t):
        u=R*t
        amp=R*(beta(.5,m+1) if u==0 else const*jv(m+.5,u)/u**(m+.5))
        return amp**2/(math.pi*norm)*(digamma(.25+0.5j*t).real-math.log(math.pi))
    # Fixed panels avoid poorly resolved oscillatory tails.
    return sum(quad(f,l,l+20,epsabs=2e-12,limit=100)[0] for l in range(0,800,20))

def run():
    ms=[.5,1,1.5,2,2.5,3,3.5,4,5,6,8,12,16]
    apertures=[.5,.75,.9,.95,.975,1,1.025,1.1,1.25,1.5,1.75,2,2.5,3]
    grid=[evaluate(m,R) for m in ms for R in apertures]
    width=[evaluate(m,math.sqrt((4*m+3)/15)) for m in ms]
    spectral=[]
    for m,R in [(2,.75),(3,1),(4,1.25),(6,1),(3,1.75)]:
        direct=evaluate(m,R)["arch"]
        fourier=spectral_gamma(m,R)
        spectral.append(dict(m=m,R=R,space=direct,frequency=fourier,delta=fourier-direct))
    assert max(abs(x["delta"]) for x in spectral)<1e-9
    return dict(status="EXPLORATORY_FLOAT64_NO_SIGN_CERTIFICATE",grid=grid,
                fixed_L2_variance_1_over_15=width,spectral_gamma_crosscheck=spectral,
                selection="grid exploratory; certificate compares replayed points with directed error bounds")

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))

#!/usr/bin/env python3
"""Numerical diagnostic of exterior transport against the boundary explicit formula.
Uses separated box pins (strip-decaying product; not smooth pins of PA-04).
Finite cutoff, floating digamma/quad, no rigorous quadrature or tail certificate.
"""
import json, math, cmath
import scipy
from scipy.special import digamma
from scipy.integrate import quad
from exact_pinbed import prime_powers, factors
PI=math.pi

def main():
    L,b=math.log(2),math.log(3)
    # |h_box|² e^(ibt), frequency support [b-L,b+L]>0.
    def filtered(t,tau):
        a=tau+1j*t
        if abs(a)<1e-14:return L*L
        return (cmath.exp(b*a)*2*(cmath.cosh(L*a)-1)/(a*a)).real
    def ext(t,tau):
        s=tau+.5+1j*t
        c=(1/s+1/(s-1)-math.log(PI)/2+digamma(s/2)/2).real
        return c*filtered(t,tau)*2/PI
    def boundary(t):
        return (digamma(.25+.5j*t).real-math.log(PI))*filtered(t,0)/PI
    pole=16*(math.cosh(L/2)-1)*math.cosh(b/2)
    pp=prime_powers(6)
    ppterm=-sum(math.log(next(iter(factors(n))))/math.sqrt(n)
                *max(0,L-abs(math.log(n)-b)) for n in pp)
    out=[]
    for T in (64,128,256,512):
        base=quad(boundary,0,T,epsabs=1e-10,limit=2048)[0]+pole+ppterm
        cases=[]
        for tau in (.75,1.25):
            ex=quad(lambda t:ext(t,tau),0,T,epsabs=1e-10,limit=2048)[0]+ppterm
            cases.append(dict(tau=tau,exterior=ex,difference=ex-base))
        out.append(dict(cutoff=T,boundary=base,exterior=cases))
    assert max(abs(x["difference"]) for x in out[-1]["exterior"])<0.001
    return dict(status="finite numerical transport diagnostic passed",
       scipy=scipy.__version__,L=L,b=b,prime_power_addresses=pp,
       finite_prime_term=ppterm,pole_term=pole,cases=out,
       scope="Finite tail and floating arithmetic; diagnostic only; not a positivity certificate.")
if __name__=="__main__":print(json.dumps(main(),indent=2))

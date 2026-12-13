"""Independent residue and entropy smoke checks; not interval certificates."""
import json
import math
import numpy as np
from scipy.special import zeta, xlogy
import mpmath as mp


def residue(e, M):
    s = 1+e
    Z = zeta(s, 1.)
    r = np.arange(1, M+1, dtype=float)
    p = M**(-s)*zeta(s, r/M)/Z
    t = M**(-s)*zeta(s, 1+r/M)/Z
    assert abs(p.sum()-1)<2e-11
    assert np.max(np.abs(p-t-r**(-s)/Z))<2e-11
    floor = M**(-s)*(1-1/Z)
    assert t.min() >= floor-2e-14
    assert t.max() <= M**(-s)+2e-14
    beta = t.sum()
    TV = np.abs(p-1/M).sum()/2
    H = -xlogy(p,p).sum()
    alpha = 1-beta
    head = r**(-s)/Z
    D = np.sum(xlogy(t/beta, M*t/beta))
    assert -2e-12 <= D <= -math.log1p(-1/Z)+2e-12
    truncated = np.sum(head*np.log(r))+beta*math.log(M)
    lower = -1/math.e+math.log1p(-1/Z)
    upper = 2**e+math.log(Z)+math.log(2)
    assert lower-2e-10 <= H-truncated <= upper+2e-10
    a = math.exp(-e*math.log(M))
    assert abs(p.min()-M**(-s))<2e-12
    assert np.all(p>=a/M-2e-14)
    assert TV <= 1-a+2e-11
    assert abs(p[:1].sum()-p.max())<2e-12
    assert abs(np.sum(head)-alpha)<2e-11
    delta = e
    tv_bound = max((2/delta)**e-1+delta,e*math.log(2/delta),1/Z)
    assert abs(TV-(1-a))<=tv_bound+2e-11
    tail_bound=max(2**e-1,1-2**(-e)/(1+e))
    ent_bound=tail_bound+e*max(-lower,upper)
    assert abs(e*H-(1-a))<=ent_bound+2e-11
    return p, TV, H


def main():
    cases=sites=crt=0
    for e in (.4,.2,.1,.05,.025,.0125,.00625):
        for M in (1,2,3,5,13,64,243,1024,4096,16384):
            p,tv,h=residue(e,M)
            cases+=1; sites+=M
        for a,b in ((4,9),(16,27),(64,81),(128,243),(512,243)):
            p,_,h=residue(e,a*b)
            r=np.arange(1,a*b+1)
            x=np.bincount(r%a,weights=p,minlength=a)
            y=np.bincount(r%b,weights=p,minlength=b)
            px,_,hx=residue(e,a); py,_,hy=residue(e,b)
            assert np.max(np.abs(x-np.roll(px,1)))<2e-11
            assert np.max(np.abs(y-np.roll(py,1)))<2e-11
            I=np.sum(xlogy(p,p/(x[r%a]*y[r%b])))
            assert abs(I-(hx+hy-h))<2e-10 and I>=-2e-11
            crt+=1; sites+=a*b
    # Moving apertures far beyond what can be enumerated: use the exact
    # head probability expressed by the Hurwitz tail and the proven envelope.
    mp.mp.dps=60
    horizons=[]
    for e in (mp.mpf('.05'),mp.mpf('.01'),mp.mpf('.002')):
        for c in (mp.mpf('.25'),mp.mpf('1'),mp.mpf('3')):
            M=int(mp.exp(c/e)); L=max(1,int(e*M)); Z=mp.zeta(1+e)
            A=1-mp.zeta(1+e,M+1)/Z
            lo=max(mp.mpf(0),1-mp.zeta(1+e,L+1)/Z-mp.mpf(L)/M)
            hi=1-mp.power(M,-e)*(1-1/Z)
            target=1-mp.exp(-c)
            assert 0<=lo<=hi<=1 and lo<=A+mp.mpf('1e-55')
            horizons.append(dict(e=str(e),c=str(c),digits=len(str(M)),lower=mp.nstr(lo,10),upper=mp.nstr(hi,10),limit=mp.nstr(target,10)))
    print(json.dumps(dict(residue_cases=cases,crt_cases=crt,enumerated_sites=sites,horizon_envelopes=horizons),indent=2))

if __name__=='__main__': main()

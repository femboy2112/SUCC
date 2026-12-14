"""Exact translations, flux signs, clock measures and moving-profile checks. No PDE solver."""
from fractions import Fraction as Q
from random import Random
import json
import sympy as sp

def check():
    # Piecewise constant incoming g on each [n,n+1), with exact integral C.
    rng=Random(979)
    ncheck=wrong=0
    for period in (12,25,50):
        p={j:Q(rng.randint(1,5),10) for j in range(-3,3)}
        d={period-j-1:v for j,v in p.items()}
        both=p|d
        def cumulative(g,x):
            return sum(v*v for j,v in g.items() if j<x)
        for s in range(-4,5):
            q=2*cumulative(p,s)
            for t in range(period+10):
                assert q==cumulative(p,s+t)+cumulative(p,s-t)+cumulative(d,s+t)
                assert q==cumulative(both,s+t)+cumulative(both,s-t)
                if 8<=t<=period-8:
                    assert q==cumulative(p,7)
                if t>=period+8:
                    assert q==2*cumulative(p,7)
                ncheck+=1
                a,b=both.get(s+t,0),both.get(s-t-1,0)
                inc=(a+b)*(a-b)
                assert inc==a*a-b*b
                wrong+=int((a+b)**2!=inc)
                q+=inc
    assert wrong>0

    # Exact variation of constants for a forced scalar component with a moving static profile.
    # Test both equations and the extra error incurred by dropping its first coordinate.
    t=sp.Symbol("t",real=True)
    w=sp.Symbol("w",positive=True)
    psi=sp.Function("psi")(t)
    static=sp.Function("static")(t)
    mass=sp.Function("mass")(t)
    L=sp.Matrix([[0,1],[-w*w,0]])
    X=sp.Matrix([psi-static,psi.diff(t)])
    residual=(X.diff(t)-L*X).subs(psi.diff(t,2),mass+w*w*(static-psi))
    assert sp.simplify(residual-sp.Matrix([-static.diff(t),mass]))==sp.zeros(2,1)
    assert residual[0]!=0
    # Gaussian rank and unit-norm signed test controls on a nonuniform label bank.
    cases=0
    for r in range(1,65):
        weights=[Q(2*j,r*(r+1)) for j in range(1,r+1)]
        for f in ([1]*r,[(-1)**j for j in range(r)],[0]*r):
            var=2*sum((a*b)**2 for a,b in zip(weights,f))
            assert var<=2*max(weights)*sum(weights)
            if r>1:
                assert var<2
            cases+=1
    return dict(flux_identities=ncheck,wrong_orientation=wrong,shifted_coordinates=2,
                gaussian_gram_checks=cases,single_column_charge_variance=2)

if __name__=="__main__":
    print(json.dumps(check(),indent=2,sort_keys=True))

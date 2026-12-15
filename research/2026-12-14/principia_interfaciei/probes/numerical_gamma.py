#!/usr/bin/env python3
"""High precision numerical diagnostics; not certified enclosures."""
import mpmath as mp
import json, math
mp.mp.dps=45

def a(s,t):
    return mp.gamma(s+1j*t)/mp.gamma(s)

def main():
    cases=[]; errors=[]
    for sigma in ['0.2','1.3','5.1']:
        for t0 in ['0.1','1.7','8.1']:
            s,t=map(mp.mpf,(sigma,t0))
            for m in [1,2,4,6]:
                B=2**m
                v=mp.exp(1j*t*mp.log(B))*mp.fprod(a((s+k)/B,t/B) for k in range(B))
                err=abs(a(s,t)-v);assert err<mp.mpf('1e-39')
                var=mp.polygamma(1,s);alt=mp.fsum(mp.polygamma(1,(s+k)/B) for k in range(B))/(B*B)
                e2=abs(var-alt);assert e2<mp.mpf('1e-39')
                errors.extend([err,e2]);cases.append(dict(sigma=sigma,t=t0,depth=m,amplitude_error=float(err),variance_error=float(e2)))
    return dict(status="high precision numerical diagnostics passed",cases=len(cases),max_abs_discrepancy=float(max(errors)),raw=cases,working_digits=mp.mp.dps,scope="Gamma factorization and trigamma identity; no interval guarantee")
if __name__=="__main__":print(json.dumps(main(),indent=2))

#!/usr/bin/env python3
"""Finite precision diagnostic of the source-marked completed memory, NOT an interval proof."""
import json
import mpmath as mp
mp.mp.dps=40

def K_n(u,n):
    a=mp.pi*n*n*mp.exp(2*u)
    return mp.exp(u/2)*(4*a*a-6*a)*mp.exp(-a)

def Xi(z):
    s=mp.mpf('0.5')+z
    return s*(s-1)/2*mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s)

def port(n,z):
    return mp.quad(lambda u:2*K_n(u,n)*mp.cosh(z*u), [0,mp.mpf('.5'),1,2,3])

def main():
    out=[]
    for tau,t in [(0,0),(0,7),(mp.mpf('1.5'),mp.mpf('.25')),(mp.mpf('1.5'),13),(3,2)]:
        z=tau+1j*t
        den=Xi(tau)
        r=[mp.re(port(n,tau)/den) for n in range(1,7)]
        aa=[port(n,z)/den for n in range(1,7)]
        predicted=Xi(z)/den
        residual=abs(sum(aa)-predicted)
        check=max(abs(sum(r)-1),residual)
        assert check < mp.mpf('1e-30')
        assert all(x>0 for x in r)
        assert all(abs(x)<=p+mp.mpf('1e-35') for x,p in zip(aa,r))
        # integer mark log-address resource; finite truncated estimate.
        E=sum(2*mp.log(n)*p for n,p in enumerate(r,1))
        entropy=-sum(p*mp.log(p) for p in r)
        # MM-04 n-tail analytic bound: check each resolved tail term, not a rigorous integration cert.
        for n in range(2,7):
            bound=8*mp.pi**2*n**4*mp.exp(-mp.pi*n*n)/(den*(2*mp.pi*n*n-mp.mpf('4.5')-abs(tau)))
            assert r[n-1]<=bound
        out.append(dict(tau=str(tau),t=str(t),real_return=mp.nstr(mp.re(predicted),24),
            imag_return=mp.nstr(mp.im(predicted),24),
            response_residual=mp.nstr(residual,8),normalization_residual=mp.nstr(abs(sum(r)-1),8),
            label_1_probability=mp.nstr(r[0],24),
            finite_mark_log_address_cost=mp.nstr(E,24),finite_mark_entropy_nats=mp.nstr(entropy,24)))
    return {"status":"finite numerical diagnostics passed","mpmath":mp.__version__,
            "working_digits":mp.mp.dps,"n_cutoff":6,"u_cutoff":3,
            "scope":"Not rigorous quadrature or a new positivity certificate; no zeta zero positions.",
            "cases":out}
if __name__=="__main__": print(json.dumps(main(),indent=2))

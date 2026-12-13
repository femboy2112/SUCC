"""Independent high-precision smoke tests of the two-sector heat law.
Analytic proofs and truncation bounds are in TWO_SECTORS.md.
"""
from fractions import Fraction as Q
from itertools import product
from math import prod
import json
import mpmath as mp


def primes_upto(n):
    sieve = bytearray(b'\x01')*(n+1)
    sieve[:2] = b'\0\0'
    for p in range(2, int(n**.5)+1):
        if sieve[p]:
            sieve[p*p:n+1:p] = b'\0'*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if sieve[p]]


def exact_prime_controls():
    cases = labels = covariance = 0
    for ps in [(2,3),(2,5,7),(3,5,11)]:
        for sigma in (2,3,4):
            for depth in (2,4,6):
                exps=list(product(range(depth+1),repeat=len(ps)))
                weights=[Q(1,prod(p**(sigma*k) for p,k in zip(ps,e))) for e in exps]
                mass=sum(weights); law=[v/mass for v in weights]
                separate=[[Q(1,p**(sigma*k))/sum(Q(1,p**(sigma*j)) for j in range(depth+1)) for k in range(depth+1)] for p in ps]
                for e,v in zip(exps,law):
                    assert v==prod(separate[i][k] for i,k in enumerate(e)); labels+=1
                for i in range(len(ps)):
                    for j in range(i):
                        assert sum(v*e[i]*e[j] for e,v in zip(exps,law))==sum(v*e[i] for e,v in zip(exps,law))*sum(v*e[j] for e,v in zip(exps,law)); covariance+=1
                cases+=1
    return dict(finite_prime_models=cases,exact_label_checks=labels,exact_cross_covariances=covariance)


def main():
    mp.mp.dps=45
    K,M=2000,5000
    powers=[]
    for p in primes_upto(M):
        v=p; m=1
        while v<=M:
            powers.append((v,m,mp.log(v))); v*=p; m+=1
    records=[]
    for sigma in (mp.mpf(2),mp.mpf(3),mp.mpf(5)):
        a=sigma/2
        mean_p=mp.diff(mp.zeta,sigma)/mp.zeta(sigma)
        var_p=mp.diff(lambda s:mp.log(mp.zeta(s)),sigma,2)
        var_g=mp.polygamma(1,a)/4
        # An independent Laplace-domain integration of the continuous jump variance.
        cont=mp.quad(lambda x:x*mp.exp(-sigma*x)/(-mp.expm1(-2*x)),[0,1,mp.inf])
        assert abs(cont-var_g)<mp.mpf('1e-40')
        for tau in (mp.mpf('.3'),mp.mpf('1.5'),mp.mpf(6)):
            G=mp.fsum(1j*tau/(sigma+2*k)-mp.log1p(1j*tau/(sigma+2*k)) for k in range(K))
            P=mp.fsum(mp.mpf(v)**(-sigma)/m*(mp.expm1(-1j*tau*x)+1j*tau*x) for v,m,x in powers)
            ref_g=mp.loggamma(a+1j*tau/2)-mp.loggamma(a)-1j*tau*mp.digamma(a)/2
            ref_p=mp.log(mp.zeta(sigma+1j*tau))-mp.log(mp.zeta(sigma))-1j*tau*mean_p
            g_bound=tau*tau/2*(1/(sigma+2*K)**2+1/(2*(sigma+2*K)))
            d=sigma-1; L=mp.log(M)
            p_bound=tau*tau/2*mp.mpf(M)**(-d)*(L*L/d+2*L/d**2+2/d**3)
            assert abs(G-ref_g)<=g_bound and abs(P-ref_p)<=p_bound
            assert abs(mp.exp(G+P)-mp.exp(ref_g+ref_p))<=g_bound+p_bound
            records.append(dict(sigma=str(sigma),tau=str(tau),gamma_error=mp.nstr(abs(G-ref_g),9),prime_error=mp.nstr(abs(P-ref_p),9)))
        # A direct raw heat-clock integral, in original t rather than u,
        # over a small finite source ensemble, testing the coordinate shear.
        ns=(1,2,3,5,7)
        masses=[]; joint=[]
        for n in ns:
            E=mp.pi*n*n
            def dens(x): return mp.exp(a*x-E*mp.exp(x))
            # Truncate log time: at these bounds tails are negligible for the smoke tolerance.
            A=mp.quad(dens,[-120,-10,-3,0,4])
            B=mp.quad(lambda x:x*dens(x),[-120,-10,-3,0,4])
            masses.append(A); joint.append(B)
            assert abs(B/A-(mp.digamma(a)-mp.log(E)))<mp.mpf('1e-36')
        Z=sum(masses); pn=[v/Z for v in masses]
        mN=sum(v*mp.log(n) for v,n in zip(pn,ns)); mT=sum(joint)/Z
        cov=sum(v*mp.log(n) for v,n in zip(joint,ns))/Z-mN*mT
        V=sum(v*(mp.log(n)-mN)**2 for v,n in zip(pn,ns))
        assert abs(cov+2*V)<mp.mpf('1e-36')
        assert var_g>0 and var_p>0
    print(json.dumps(dict(**exact_prime_controls(),jump_comparisons=len(records),raw_heat_modes=15,continuous_variance_integrals=3,records=records),indent=2))

if __name__=='__main__': main()

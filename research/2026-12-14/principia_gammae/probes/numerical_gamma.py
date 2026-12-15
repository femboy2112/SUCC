#!/usr/bin/env python3
"""High-precision numerical controls, not certified roundoff enclosures."""
import mpmath as m
m.mp.dps=55
worst={}
def check(name,err,tol=m.mpf("1e-40")):
    err=abs(err);worst[name]=max(worst.get(name,0),err)
    assert err<tol,(name,err)
for w in map(m.mpf,["-8.2","-1.1","-0.25","0","0.033","0.5","2.7","11"]):
    nu=m.mpf(".5")+1j*w
    a=m.exp(1j*m.pi*nu/2);b=m.exp(-1j*m.pi*nu/2)
    A=m.gamma(nu)/m.sqrt(2*m.pi)*m.matrix([[a,b],[b,a]])
    check("signed_Mellin_unitarity",m.norm(A.H*A-m.eye(2)))
    check("logistic_weight",abs(A[0,0])**2-1/(1+m.exp(2*m.pi*w)))
    check("half_gamma_reflection",abs(m.gamma(nu))**2-m.pi/m.cosh(m.pi*w))
    if w:
        check("KG_gamma_reflection",abs(m.gamma(1j*w))**2-m.pi/(w*m.sinh(m.pi*w)))
# independent direct Abel-regulated Fourier integral, finite epsilon
for w, p, e, s in [("0.0",".5","1",1),("0.3","1.2",".8",-1),("-.4",".9","1.4",1),("1.0",".7","1.3",-1)]:
    nu=m.mpf(".5")+1j*m.mpf(w);p=m.mpf(p);e=m.mpf(e)
    # x=y^2 removes endpoint 1/sqrt(x) singular magnitude
    actual=m.quad(lambda y:2*y**(2*nu-1)*m.exp(-(e-1j*s*p)*y*y),[0,1,m.inf])
    predicted=m.gamma(nu)*(e-1j*s*p)**(-nu)
    check("regulated_integral",actual-predicted,m.mpf("1e-40"))
    if w!="0.0":
        assert abs(actual-(abs(m.gamma(nu))*(e-1j*s*p)**(-nu)))>m.mpf(".001")
for p in (2,3,5,7,11):
    A=[m.mpf(r+1)/p for r in range(p)]
    check("Gauss_constant",sum(m.loggamma(a) for a in A)-((p-1)*m.log(2*m.pi)-m.log(p))/2)
    check("tangent_factorial",sum(m.log(a)-m.digamma(a) for a in A)-p*m.euler-m.loggamma(p+1))
    for N in (1,5,50):
        L=[N*m.log(p)+m.loggamma(N+a)-m.loggamma(a) for a in A]
        check("total_log_energy",sum(L)-m.loggamma(p*N+1))
        for r in range(p):
            check("port_log_energy",L[r]-sum(m.log(p*k+r+1) for k in range(N)))
# Verify adjacent flag overlap through Abel-regulated cosine difference,
# analytic regularized integral for each eps and convergence (not numerical certification).
for eps in map(m.mpf,[".5",".1",".01",".001"]):
    # int exp(-eps p) [cos p-cos(2p)] dp/p is half log ratio
    exact=m.log((eps**2+4)/(eps**2+1))/2
    if eps>=m.mpf(".1"):
        # Prior naive infinite quadrature at eps=.1 missed by 3.93e-12.
        # Segment finite interval; analytic tail <=2 exp(-eps L)/(eps L).
        L=50/eps
        segments=[m.mpf(0),m.mpf(1)]+[m.mpf(k) for k in range(10,int(L),10)]+[L]
        integral=m.quad(lambda p:(m.cos(p)-m.cos(2*p))*m.exp(-eps*p)/p,segments)
        check("Abel_cosine_integral",integral-exact,m.mpf("1e-18"))
    assert exact<m.log(2)
# An independent finite two-mode coherent-state control of the bilocal quadratic coefficient.
# Orthogonal one-particle probes f,g, P diagonal e1,e2 (toy, not continuum).
for a,b,e1,e2 in [(m.mpf(".4"),m.mpf(".9"),m.mpf("1.4"),m.mpf("2.2")),(m.mpf("1.1"),m.mpf(".2"),m.mpf("3"),m.mpf("1"))]:
    coeff=0
    for s in (-1,1):
      for t in (-1,1):
       for u in (-1,1):
        for v in (-1,1):
         coeff+=s*t*u*v*(s*u*e1*a+t*v*e2*b)*m.exp(-(a+b)+s*u*a+t*v*b)/16
    # E sin² X=(1-e^-2a)/2; one-mode energy of sin X vacuum=e1*a*(1+e^-2a)/2
    alt=(e1*a*(1+m.exp(-2*a))*(1-m.exp(-2*b))+e2*b*(1+m.exp(-2*b))*(1-m.exp(-2*a)))/4
    check("bilocal_coherent_toy",coeff-alt)
    assert coeff>0
for n,v in sorted(worst.items()):print(n,m.nstr(v,8))
print("OM decimal (not enclosure):",m.nstr((m.sqrt(5)-1)/2-m.euler,40))

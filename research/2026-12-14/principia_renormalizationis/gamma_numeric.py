"""Numerical smoke checks only; analytic proofs and tail bounds in manuscript."""
import json, hashlib
from pathlib import Path
import mpmath as m
m.mp.dps=65
A=m.mpf(1)/96; B=m.mpf(5)/537
F=lambda a:m.loggamma(a)-a*m.log(a)+a
f=lambda t:m.log((t+B)/(t+A))
C=m.loggamma(A)-m.loggamma(B); O=F(A)-F(B)
G=lambda a,b:m.polygamma(1,a) if a==b else (m.digamma(b)-m.digamma(a))/(b-a)
E=G(A,A)+G(B,B)-2*G(A,B)
rows=[]
for N in (16,64,256,1024):
    partial=sum(f(j) for j in range(N)); integ=m.quad(f,[0,1,N]); direct=partial-integ
    e=sum((1/(j+A)-1/(j+B))**2 for j in range(N))
    # Monotone decreasing absolute log integrand, explicit bound on tail.
    assert abs(direct-O)<=abs(f(N))
    # For tail j>=N, each difference <= |A-B|/(j+min(A,B))^2.
    lo=min(A,B); bound=(A-B)**2/(3*(N-1+lo)**3)
    assert e<=E<=e+bound
    rows.append([N,m.nstr(direct,16),m.nstr(abs(f(N)),8),m.nstr(e,16),m.nstr(bound,8)])
# Exact geometric-clock law, high-precision evaluation only. E H_{N-1}+log p = 1.
clocks=[]
for p in [m.mpf(1)/2,m.mpf(1)/8,m.mpf(1)/32,m.mpf(1)/128]:
    q=1-p;Nmax=int(70/p);H=m.mpf(0);mass=elog=eh=exp= m.mpf(0)
    for N in range(2,Nmax+1):
        H+=m.mpf(1)/(N-1);w=(N-1)*p*p*q**(N-2)
        mass+=w;elog+=w*m.log(p*N);eh+=w*H
        # Strict threshold integer comparison, avoid 3**N in large loops using adjustment.
        r=int(m.floor(N*m.log(2)/m.log(3)))
        assert 3**r<2**N<3**(r+1)
        exp+=w*m.mpf(N-1-r)/(N-1)
    clocks.append([m.nstr(p,8),m.nstr(elog,15),m.nstr(eh+m.log(p),15),m.nstr(exp,15)])
assert abs((clocks and eh+m.log(p))-1)<m.mpf('1e-24')
raw=Path(__file__).read_bytes(); blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
print(json.dumps(dict(blob=blob,mpmath=m.__version__,scope='numerical smoke; not interval-certified',gamma_finite_part=m.nstr(C,30),oily_defect=m.nstr(O,30),green_energy=m.nstr(E,30),rows=rows,clock_rows=clocks,target_log=m.nstr(1-m.euler,25),target_expanding=m.nstr(1-m.log(2)/m.log(3),25)),indent=2))

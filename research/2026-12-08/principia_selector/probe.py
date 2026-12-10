#!/usr/bin/env python3
"""Exact finite checks for frozen-primary and rational-product lemmas."""
from fractions import Fraction as F
from math import gcd, lcm, isqrt, log1p
import json
b=16
C=F(85,512)
def r(n): return 15*(F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2))
def K(t):
    t=t%1; return t*t-t+F(1,6)
def Kp(t): return K(t)-K(b*t)/b**2
def primes(n):
    s=bytearray(b'\1')*(n+1);s[:2]=b'\0\0'
    for p in range(2,isqrt(n)+1):
        if s[p]:s[p*p::p]=b'\0'*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if s[p]]
def source(B):
    g=[F(0)]+[r(n) for n in range(1,2*B)]
    D=lcm(*(v.denominator for v in g));x=[0]
    for v in g[1:]:x.append((b*x[-1]+v.numerator*(D//v.denominator))%D)
    return D,x

def unit_checks():
    count=0
    for a in range(17):
        for d in range(1,5):
            for c in (F(0),F(2,7),F(-3,11)):
                y=F(a,17)
                assert sum(Kp((b**d-1)*(y+j)/b+c) for j in range(b))==0
                count+=1
    return count

def run(B):
    D,x=source(B);ps=[p for p in primes(8*B-7) if 4*B<p<=8*B-7 and p%4==1]
    P=1;checks=0
    for p in ps:
        assert D%p==0 and D%(p*p)!=0;P*=p
        n0=(p+(7 if p%8==1 else 3))//8;u=60 if p%8==1 else -15
        for n in range(B,2*B):
            assert x[n]*pow(D//p,-1,p)%p==u*pow(b,n-n0,p)%p;checks+=1
    Q=D//P;assert gcd(P,Q)==1
    L=max(2,B//2);s=B;R=[x[n] for n in range(s,s+L)]
    # Every frozen component is a single radix orbit, with exact CRT reconstruction.
    a=(R[0]*pow(Q,-1,P))%P if P>1 else 0
    for i,A in enumerate(R):
        c=(A*pow(P,-1,Q))%Q if Q>1 else 0
        assert (c*P+pow(b,i,P)*a*Q-A)%D==0
    Lam=(b*b-1)*D;den=2*L*Lam*Lam;idc=vpchecks=bad=0
    sumsq=F(0);logs=0.0;numprod=1;factors=0
    for d in range(1,L):
        us=[];pol=0
        for i in range(L-d):
            A=(R[i+d]-R[i])%D;j=b*A//D;k=2*j+1-b
            u=Lam+6*(b*k*A-j*(j+1)*D)
            assert abs(u)<=Lam and F(u,Lam)==Kp(F(A,D))/C
            us.append(u);pol+=k*b**i;idc+=1
        assert pol%2==1
        S=sum(us);sumsq+=F(S*S,4*L*Lam*Lam)
        for p in ps:
            if pow(b,d,p)==1 or pol%p==0:continue
            assert S%p!=0
            for u in us:
                assert u%p!=0 and (den+S*u)%p!=0;vpchecks+=1
        for u in us:
            t=F(S*u,den);assert -F(1,2)<=t<=F(1,2)
            assert den+S*u>0
            logs+=log1p(float(t));factors+=1
            if L<=16:numprod*=den+S*u
    if L<=16:assert numprod>=den**factors
    # Float diagnostics only; bounds proved analytically in dossier.
    assert float(sumsq)-1e-10<=logs<=2*float(sumsq)+1e-10
    return dict(B=B,L=L,packet_primes=len(ps),packet_bits=P.bit_length(),source_primary_checks=checks,crt_checks=L,kernel_checks=idc,negative_prime_factor_checks=vpchecks,product_factors=factors,log_product_diagnostic=logs,lower_diagnostic=float(sumsq))
if __name__=='__main__':
    out={'reverse_preimage_identities':unit_checks(),'shells':[run(B) for B in (16,32,64,128,256)],'scope':'Exact rational/modular identities. log1p and displayed log bounds are floating diagnostics; no selected asymptotic assertion.'}
    print(json.dumps(out,indent=2))

#!/usr/bin/env python3
"""Exact source/Green checks and explicitly floating-point scale diagnostics."""
from fractions import Fraction as F
from math import comb, exp, gamma, log, pi, fsum
from array import array
import cmath

Z = [F(j,8) for j in (1,4,5,6)]
W = [4,-2,-1,-1]

def denominator(k,z):
    v,s=F(1),F(1)
    for l in range(1,k+1):
        v*=15*(z+l-1)/l
        s+=comb(k,l)*v
    return s

def direct_p(k):
    if not k: return F(0)
    out=F(0)
    for z,w in zip(Z,W):
        d=denominator(k,z)
        a=[(1-sum(comb(k,l)*(-15)**l*comb(x,l) for l in range(min(x,k)+1))/d)/(x+z) for x in range(k)]
        v=F(0)
        for l in range(k):
            v+=a[0]/15**l
            a=[b-a for a,b in zip(a,a[1:])]
        out+=w*v/120
    return out

def innovations(n,exact):
    one=F(1) if exact else 1.0
    d=[]
    for zz in Z:
        z=zz if exact else float(zz)
        a,b=one,(one+15*z)/16
        seq=[a,b]
        for k in range(1,n+1):
            a,b=b,((17*k+1+15*z)*b-k*a)/(16*(k+1))
            seq.append(b)
        d.append(seq)
    return [sum(w/(a[k]*a[k+1]) for w,a in zip(W,d))/(8*(k+1)) for k in range(n+1)]

def energy(xs):
    xs=sorted(x%1 for x in xs); n=len(xs)
    u=[x-F(j,n) for j,x in enumerate(xs)]
    return F(1,6*n*n)+2*(sum(x*x for x in u)/n-(sum(u)/n)**2)

def pairs(xs):
    return sum((a-b)%1*((a-b)%1-1)+F(1,6) for a in xs for b in xs)/len(xs)**2

def exact_checks():
    I=innovations(39,True); P=F(0); X=[]
    for k,i in enumerate(I):
        nxt=P+i/16**(k+1)
        if k<9: assert nxt==direct_p(k+1)
        X.append(15*16**k*P+i)
        P=nxt
    n=0
    for B in (4,8,12):
        for j in range(B):
            xs=[X[k]+10*I[k+j] for k in range(B,2*B)]
            assert energy(xs)==pairs(xs); n+=1
    print('exact moment checks=9; exact delayed Green checks=',n,sep='')

def scale_checks():
    p=15/16; C=gamma(1/8)**2*p**(7/4)/30
    D=-13*C/192-gamma(5/8)**2*p**(3/4)/120
    E=-gamma(3/4)**2*p**(1/2)/120
    A=15*C; b=-15*pi/64; f=15*D-3*C/4; g=15*E
    Bs=(256,1024,4096,16384,65536)
    I=innovations(4*max(Bs),False)
    print('FLOAT diagnostics: B, max |I-F|*B, critical first/second/third difference max error')
    for B in Bs:
        err=max(abs(I[k]-(A*k**.75+b+f*k**(-.25)+g*k**(-.5))) for k in range(B,2*B))*B
        errors=[]
        for r in (1,2,3):
            H=round(B**(1-3/(4*r)))
            coef=A
            for j in range(r): coef*=.75-j
            errors.append(max(abs(fsum((-1)**(r-j)*comb(r,j)*I[k+j*H] for j in range(r+1))-coef*(H/B**(1-3/(4*r)))**r*(k/B)**(.75-r)) for k in range(B,2*B)))
        print(B,format(err,'.6g'),*[format(x,'.6g') for x in errors])
    print('FLOAT delayed-character average at h=1: B, short lock, whole-shell lock, constant X')
    for B in (256,1024,4096):
        phases=[cmath.exp(2j*pi*10*(v%1)) for v in I[B:3*B]]
        sums=[sum(phases[j+k]*phases[k].conjugate() for k in range(B))/B for j in range(B)]
        # A fixed locked hostile test X=-10 I and a constant-X control.
        short=max(1,int(B**.125))
        avg=lambda a:sum(abs(v)**2 for v in a)/len(a)
        const=[sum(phases[j:j+B])/B for j in range(B)]
        print(B,format(avg(sums[:short]),'.6g'),format(avg(sums),'.6g'),format(avg(const),'.6g'))

def heat_checks():
    maxp=100000; end=20*maxp
    s=bytearray(b'\1')*(end+1); s[:2]=b'\0\0'
    for p in range(2,int(end**.5)+1):
        if s[p]: s[p*p::p]=b'\0'*((end-p*p)//p+1)
    primes=[i for i in range(2,end+1) if s[i]]
    print('FLOAT critical heat moment surplus, r=1, c=0 (limit 0.5): P, surplus')
    for P in (100,1000,10000,100000):
        t=(2*log(P)-2*log(log(P)))/P
        assert 20*P<P*P
        v=fsum(p*exp(-t*p) for p in primes if P<p<=20*P)
        q=exp(-t); N=20*P+1
        tail=exp(-t*N)*(N/(1-q)+q/(1-q)**2)
        print(P,format(v,'.6g'),'omitted_integer_tail<=',format(tail,'.3g'))

if __name__=='__main__':
    exact_checks(); scale_checks(); heat_checks()

from fractions import Fraction as F
from math import floor
import json

P=(4,0,0,-2,-1,-1,0)
Z=(8,-8,-4,-8,-2,-2,1)
b=16; d=16; B=67; N=2*B+d+8

def force(w,n):
    return sum((F(a,8*(n-1)+i+1) for i,a in enumerate(w)),F(0))

def run(w):
    arr=[F(0)]
    for n in range(1,N+1): arr.append(b*arr[-1]+force(w,n))
    return arr

def frac(x): return x-floor(x)
def D(a,n): return a[n+d]-a[n]
U,V=run(P),run(Z)
counts=dict(connection=0, frozen=0, delayed=0, global_replay=0, lock=0, true_return=0, omission=0)
for ell in (0,1,4):
    Q=b**ell
    # Each clock chooses its own exact phase-dependent lock chart, including
    # comparison clocks beyond the initial shell. This is not a fixed new source.
    mu=[F(0)]*(2*B+ell+d+1)
    for n in range(B-1,2*B+ell+1):
        j=-frac(Q*D(U,n))/(F(B*B,d)*D(V,n))
        mu[n]=j*F(B*B,d*Q)
        assert frac(Q*(D(U,n)+mu[n]*D(V,n)))==0
        counts['lock']+=1
    S=[U[n]+mu[n]*V[n] for n in range(len(mu))]
    for n in range(B,2*B):
        c=b*(mu[n+1]-mu[n])*V[n]
        naive=b*S[n]+force(P,n+1)+mu[n+1]*force(Z,n+1)
        assert naive+c==S[n+1];counts['connection']+=1
        if c:
            assert naive!=S[n+1];counts['omission']+=1
        Y=lambda k:D(U,k)+mu[k]*D(V,k)
        f=lambda w,k:force(w,k+d)-force(w,k)
        assert Y(n+1)==b*Y(n)+f(P,n+1)+mu[n+1]*f(Z,n+1)+b*(mu[n+1]-mu[n])*D(V,n);counts['frozen']+=1
        assert S[n+d]-S[n]==Y(n)+(mu[n+d]-mu[n])*V[n+d];counts['true_return']+=1
        kp=sum((b**(ell-a)*f(P,n+a) for a in range(1,ell+1)),F(0))
        kz=sum((b**(ell-a)*f(Z,n+a) for a in range(1,ell+1)),F(0))
        assert Y(n+ell)==Q*Y(n)+kp+mu[n]*kz+(mu[n+ell]-mu[n])*D(V,n+ell);counts['delayed']+=1
        assert frac(Q*Y(n)-Q*mu[n]*D(V,n)+kp)==frac(D(U,n+ell));counts['global_replay']+=1
print(json.dumps(counts,sort_keys=True))

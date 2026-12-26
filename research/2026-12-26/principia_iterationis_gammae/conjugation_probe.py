from itertools import product
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'principia_convolutionis_causalis'))
import convolution as c

def skeleton(w):
    p=1; B=1
    for a in w:p*=2**a; B+=p
    return B

def peel(b):
    w=[]
    while b!=1:
        a=c.valuation(b-1); b=(b-1)//2**a;w.append(a)
    return tuple(w)

def E_q(w,q):
    e=0;p=1
    for a in w:e=q*e+p*(4-2**a);p*=2**a
    return e

num=0
for n in range(7):
    for w in product(range(1,5),repeat=n):
        B=skeleton(w)
        assert peel(B)==w
        l,A,C,P,cs=c.mark(w)
        assert B==sum(P)
        C2=sum(3**(n-1-j)*P[j] for j in range(n))
        assert C2==C
        assert E_q(w,1)==3*B+1-4*2**A
        assert E_q(w,3)==C+3**n-2**A
        if w: assert B==1+2**w[0]*skeleton(w[1:])
        num+=1
print('finite word round trips',num)

def parity(x,m):
    b=0
    for j in range(m):
        bit=x%2; b+=bit<<j; x=(3*x+1)//2 if bit else x//2
    return b
def via_runs(x,m):
    j=0;b=0
    while j<m:
        b+=1<<j
        x,a=c.step(x);j+=a
    return b
def inverse(b,m):
    M=2**m
    d=0;x=0
    for j in range(m):
        if b>>j&1:
            d+=1;x-=pow(pow(3,d,M),-1,M)*(1<<j)
    return x%M
cnt=0;shift=0;series=0;m=96;M=2**m
for x in list(range(1,2048,2))+[6171,837799,1048575]:
    b=parity(x,m)
    assert b==via_runs(x,m) and inverse(b,m)==x%M
    y,a=c.step(x)
    assert (b-1)//2**a==parity(y,m-a)
    D=(-3*b-1)%M
    assert ((D+4-2**a)//2**a)%(2**(m-a))==(-3*parity(y,m-a)-1)%(2**(m-a))
    cnt+=1;shift+=1
    # Evaluate G(t) modulo 2^m, t=1 and t=1/3 and extra odd unit t.
    for t in [1,pow(3,-1,M),5]:
        def ev(x):
            j=0;k=0;z=0
            while j<m:
                z=(z+(1<<j)*pow(t,k,M))%M
                x,a=c.step(x);j+=a;k+=1
            return z
        G=ev(x);H=ev(y)
        assert G==(1+(1<<a)*t*H)%M
        F0=((1-4*t)*G-1)%M
        F1=((1-4*t)*H-1)%M
        assert F0==(2**a*t*F1+(2**a-4)*t)%M
        if t==1:assert F0==D
        if t==pow(3,-1,M):assert F0==(x-1)%M
        series+=1
print('parity+inverse',cnt,'shift identities',shift,'series pairs',series)
# Direct operator calibration on point masses; finite geometric cancellation.
# Tests coefficient identity (I-rZ)sum_{j=0}^{K-1}(rZ)^j=I-(rZ)^K.
r=F(2,3)
for K in range(1,11):
    for x in [1,3,7,27]:
        A={x*2**j:r**j for j in range(K)}
        D=A.copy()
        for z,c0 in A.items():D[2*z]=D.get(2*z,F())-r*c0
        assert {z:c0 for z,c0 in D.items() if c0}=={x:F(1),x*2**K:-r**K}
        L={2*z+1:r*c0 for z,c0 in A.items()}
        assert L=={1+x*2**a:r**a for a in range(1,K+1)}
print('operator checks 40')

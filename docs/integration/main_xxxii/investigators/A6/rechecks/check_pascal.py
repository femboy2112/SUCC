from fractions import Fraction as F
from math import comb
def r(n): n=F(n); return F(4)/(8*n-7)-F(2)/(8*n-4)-F(1)/(8*n-3)-F(1)/(8*n-2)
def v2(x):
    x=F(x); 
    if x==0: return None
    a,b=x.numerator,x.denominator; v=0
    while a%2==0: a//=2; v+=1
    while b%2==0: b//=2; v-=1
    return v
def vf(k):
    s=0;m=k
    while m: m//=2; s+=m
    return s
U=[F(0)]
for n in range(1,200): U.append(16*U[-1]+r(n))
bad=0
for k in range(1,14):
    for t in range(-20,60):
        d=sum((-1)**(k-j)*comb(k,j)*r(t+j) for j in range(k+1))
        if v2(d)!=k-1+vf(k): bad+=1
print("Pascal-Mahler v2(Delta^k r(t))=k-1+v2(k!) mismatches over k<=13, t in[-20,60):",bad)
bad2=0
for m in range(1,10):
    for t in range(0,200-2*m):
        d=sum((-1)**(m-j)*comb(m,j)*U[t+2*j] for j in range(m+1))
        if v2(d)!=2*m-1+vf(m): bad2+=1
print("TF signature v2(Delta_2^m U_t)=2m-1+v2(m!) mismatches (m<=9):",bad2)
# Basic: 4-2t^3-t^4-t^5 factorization
import itertools
def polymul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c
print("Q coeffs (const..t^5):",polymul(polymul([1,-1],[2,0,1]),[2,2,1]))

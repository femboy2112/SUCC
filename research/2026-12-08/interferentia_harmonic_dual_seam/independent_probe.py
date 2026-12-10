from fractions import Fraction as F
from math import comb, factorial, lcm

def r(n):return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
def v2(a):
 def v(n): n=abs(n); return (n&-n).bit_length()-1
 assert a
 return v(a.numerator)-v(a.denominator)
def residue(x,m):return x.numerator*pow(x.denominator,-1,m)%m
U=[F(0)]; H=[1]; A=[F(0)]; K=[0]
for n in range(1,101):
 U.append(16*U[-1]+r(n));H.append(lcm(H[-1],3,2*n-1))
 x=U[-1]%1; k=(x*H[n]).__floor__();K.append(k);A.append(x-F(k,H[n]))
def df(a,n,s,k):return sum((-1)**(k-j)*comb(k,j)*a(n+s*j) for j in range(k+1))
checks=joint=0
for n in [0,1,7,19,48]:
 for s in [1,2,3,5]:
  q=16**s-1
  f=lambda t:sum(16**(s-i)*r(t+i) for i in range(1,s+1))
  for k in range(1,9):
   c=df(U.__getitem__,n,s,k)/q**k
   p=sum(df(f,n,s,j)/q**(j+1) for j in range(k))
   assert U[n]+p==c
   assert v2(c)==k-1+v2(F(factorial(k)))+k*v2(F(s))
   checks+=2
   if s==2:
    for h in [2,4,10]:
     l=n+h; p1=sum(df(f,l,s,j)/q**(j+1) for j in range(k))
     V=2*k+v2(F(factorial(k+1)))+v2(F(h));m=2**(V+1)
     W=U[l].__floor__()-U[n].__floor__()
     z=H[l]*W+K[l]-(H[l]//H[n])*K[n]+H[l]*(A[l]-A[n]+p1-p)
     assert residue(z,m)==2**V
     assert z==H[l]*(df(U.__getitem__,l,s,k)-df(U.__getitem__,n,s,k))/q**k
     joint+=2
print('Repeated steps 1,2,3,5:',checks,'exact identities and valuations')
print('Full winding and CRT mixed congruence:',joint,'exact comparisons')

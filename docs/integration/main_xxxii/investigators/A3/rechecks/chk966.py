from fractions import Fraction as F
from math import gcd, comb
def lcm(a,b): return a*b//gcd(a,b)
L=1
for n in range(1,200):
    L=lcm(L,n); m=1
    for j in range(n): m=lcm(m,comb(n-1,j))
    assert L==n*m
print('Pascal lcm ok n<200')
def r(n): return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
def v3(x):
    a=0;n,d=x.numerator,x.denominator
    while n%3==0:n//=3;a+=1
    while d%3==0:d//=3;a-=1
    return a
NM=821
U=[F(0)]
for N in range(1,NM+5): U.append(16*U[-1]+r(N))
def dT(x):
    x=x%1; return min(x,1-x)
D=(1,2,3,4,6,7)
def P(z): return 4-2*sum(dT(j*z) for j in D)
def TP(u):
    d=-v3(u); q=3**max(0,d-1)
    return 1+sum((F(1,2)-2*dT((q//gcd(q,j))*j*u))/F(q//gcd(q,j))**2 for j in D)
def TPavg(u):
    d=-v3(u); q=3**max(0,d-1)
    return sum(P(u+F(t,q)) for t in range(q))/q
for N in range(1,60): assert TP(U[N])==TPavg(U[N])
worst=0
for N in range(1,NM):
    e=abs(TP(U[N])-1); assert e<=F(891,N*N); worst=max(worst,float(e*N*N))
print('T_E P formula ok N<60; M1 ok N<',NM,'max N^2|TP-1|',worst)
def h_(N):
    t=3*(2*N-1)+1;h=0
    while t%2==0:t//=2;h+=1
    return h,(t+1)//2
cnt=0
for N in range(1,NM):
    h,M=h_(N)
    if h>=6:
        cnt+=1; assert -v3(U[M])<-v3(U[N]),N
print('M0 ok on',cnt,'long-gap N')

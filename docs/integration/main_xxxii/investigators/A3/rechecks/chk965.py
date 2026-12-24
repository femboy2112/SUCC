from fractions import Fraction as F
from math import floor, gcd
def r(n): return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
NMAX=150; L=60
U=[F(0)];H=[1]
for N in range(1,NMAX+L+3): U.append(16*U[-1]+r(N))
def lcmodd(N):
    h=3
    for k in range(1,2*N,2): h=h*k//gcd(h,k)
    return h
def dT(a,b):
    x=(a-b)%1; return min(x,1-x)
worst=0
for N in range(1,NMAX):
    tail=sum(F(1,16**j)*r(N+j) for j in range(1,L))  # x_N - U_N, truncation err < r(N+L)/(15*16^(L-1))
    x=U[N]+tail; Hn=lcmodd(N+1); C=F(floor(Hn*U[N+1]),Hn); z=C/16
    d1=dT(x,z); d2=dT(U[N],z); err=F(1,16**(L-2))
    assert d1+err<F(1,40*N*N) and d2<F(1,40*N*N), N
    worst=max(worst,float(max(d1,d2)*40*N*N))
print('R1 ok N<',NMAX,'max ratio to bound',worst)

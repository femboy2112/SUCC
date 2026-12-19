from fractions import Fraction as F
import math, random
def r(n): n=F(n); return F(4)/(8*n-7)-F(2)/(8*n-4)-F(1)/(8*n-3)-F(1)/(8*n-2)
# pole split
for u in [2,3,5,17,100,F(7,3)]:
    u=F(u); s=8*u-7
    assert r(u)==F(6)/(s*(8*u-4))+F(4)/(s*(8*u-3))+F(5)/(s*(8*u-2)), u
    assert r(u)==6/(s*(s+3))+4/(s*(s+4))+5/(s*(s+5))
print("r(1)=",r(1))
# asymptotic n^2 r(n)
for n in [10**3,10**5]: print(n, float(r(n)*n*n), 15/64)
# pi to high precision via Machin, integer
def arctan_inv(x,prec):
    s=0; t=prec//x; k=1; sign=1; x2=x*x
    while t:
        s+=sign*(t//k); t//=x2; k+=2; sign=-sign
    return s
D=10**400; PI=F(16*arctan_inv(5,D)-4*arctan_inv(239,D),D)
U=F(0); ok=True
for n in range(1,60):
    U=16*U+r(n)
    T=16**n*PI/16-U
    if not (0<T<r(n+1)/15 and r(n+1)/15<=F(1,(8*n+1)**2)): ok=False; print("fail",n,float(T))
print("BBP completion and tail bounds n<60:",ok)
# SP3 constant
print("12-16log2=",12-16*math.log(2))
# Fubini check of inner integrals
import itertools
N=4000; h=1/N; s1=s2=0
for i in range(N):
    u=1+(i+.5)*h
    s1+=(2/u**2-2/u+.5)*h; s2+=(3-2*u)/u**2*h
print(s1,s2,1.5-2*math.log(2))
# MR-04 mixed identity on random data (Gaussian integers)
random.seed(1)
def U_(C,r,q,B):  # C[i][beta] atoms per time index i with q-level bins from finest level Q
    pass
Q=4; Tlen=40
atoms=[[complex(random.randint(-3,3),random.randint(-3,3)) for b in range(2**Q)] for i in range(Tlen)]
def Cwin(a,r,q,beta):
    s=0
    for i in range(a,a+r):
        if 0<=i<Tlen:
            for b in range(2**Q):
                if b%(2**q)==beta: s+=atoms[i][b]
    return s
def Ufun(r,q):
    return sum(abs(Cwin(a,r,q,beta))**2 for a in range(-2*r,Tlen+1) for beta in range(2**q))/r
for r_ in [1,2,3,5]:
  for q in range(Q):
    M=Ufun(2*r_,q)-Ufun(r_,q)-Ufun(2*r_,q+1)+Ufun(r_,q+1)
    rhs=sum((Cwin(a,r_,q+1,b)*Cwin(a+r_,r_,q+1,b+2**q).conjugate()+Cwin(a,r_,q+1,b+2**q)*Cwin(a+r_,r_,q+1,b).conjugate()).real for a in range(-2*r_,Tlen+1) for b in range(2**q))/r_
    assert abs(M-rhs)<1e-6,(r_,q,M,rhs)
print("MR-04 rectangle identity verified on random integer data (all-a sliding windows, zero padding)")

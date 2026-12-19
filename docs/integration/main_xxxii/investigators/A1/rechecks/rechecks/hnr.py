from fractions import Fraction as F
from math import gcd
def lcm(a,b): return a*b//gcd(a,b)
rP=lambda n:F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
rQ=lambda n:F(2,4*n-3)+F(2,8*n-5)+F(1,2*(2*n-1))-F(1,2*(8*n-1))
NMAX=130
UP=[F(0)];UQ=[F(0)]
for n in range(1,NMAX+1): UP.append(16*UP[-1]+rP(n)); UQ.append(16*UQ[-1]+rQ(n))
D=[UP[n]-UQ[n] for n in range(NMAX+1)]
den=lambda x:(x-int(x//1)).denominator if x!=0 else 1
def E(n):
    e=1
    for j in range(1,8*n,2): e=lcm(e,j)
    return e
print('U1',UP[1],UQ[1],'Delta1',D[1])
ok=True;bad=[]
for B in range(1,(NMAX+1)//2):
    N=2*B-1; d=1; l=1
    for n in range(B,2*B):
        d=lcm(d,den(D[n])); l=lcm(l,lcm(den(UP[n]),den(UQ[n])))
    if not (d==l==E(N)): bad.append(B)
print('HNR-02 shell theorem D_B=L_B=E_{2B-1} for B=1..%d failures:'%((NMAX+1)//2-1),bad)
print('B=1,2,3 D_B:',[E(2*B-1) for B in (1,2,3)])
print('den(Delta_20)*13==E(20):',den(D[20])*13==E(20))
def v(p,x):
    x=F(x); k=0; num,de=x.numerator,x.denominator
    while num%p==0 and num: num//=p;k+=1
    while de%p==0: de//=p;k-=1
    return k
print('v13 Delta_18..22',[v(13,D[n]) for n in range(18,23)])
# K_B exact debt
def F_B(B):
    f=1
    for n in range(B+1,2*B):
        fn=D[n]-16*D[n-1]; f=lcm(f,fn.denominator)
    return f
def isprime(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
badK=[]
for B in range(4,(NMAX+1)//2):
    K=E(2*B-1)//F_B(B)
    pred=1
    for q in (8*B-3,8*B-1):
        # is q a maximal prime power <=16B-9? q itself a prime power p^k
        for p in range(3,q+1,2):
            if isprime(p) and q%p==0:
                t=q
                while t%p==0: t//=p
                if t==1 and p**(len(str(0)))>0:
                    # maximal power at 16B-9?
                    if q*p>16*B-9: pred*=p
                break
    if K!=pred: badK.append((B,K,pred))
print('HNR-02 K_B exact-debt failures B=4..:',badK[:5])

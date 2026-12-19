# B2: (a) SX fires at u=8 for every n>2, n!=4 that reaches 1 (so pure-SX universal firing <=> Collatz, trivially)
# (b) RP-06 IT-02 seam identity and Delta J formula, exact; (c) RP-06 period-five residue claims;
# (d) float sanity (NOT a certificate) of K_q Fourier coefficients.
from fractions import Fraction as F
import math, random
def T(n): return n//2 if n%2==0 else (3*n+1)//2
miss=0
for n in range(3,100001):
    if n==4: continue
    x=n; seen8=False
    while x>2:
        if x==8: seen8=True
        x=T(x)
    if not seen8: miss+=1
print('(a) n in 3..1e5, n!=4, orbit misses 8:',miss,'; at u=8: r=v2(4)=2,k=1, T^2(8)=',T(T(8)))
def frac(x): return x-math.floor(x)
def Gf(q): q=frac(q); return q*q-q+F(1,6)
def k(q): q=frac(q); return 2*q-1+(1 if q==0 else 0)
def Lf(u,d): return abs(d) if u==0 else 2*max(F(0),-u-d,u+d-1)
random.seed(5); ok1=True; ok2=True
for _ in range(2000):
    u=frac(F(random.randint(0,40),random.randint(1,40))); d=F(random.randint(-39,39),40)
    ok1&=(Gf(u+d)-Gf(u)==k(u)*d+d*d-Lf(u,d))
for _ in range(300):
    n=random.randint(2,6); a=[F(random.randint(-5,5)) for _ in range(n-1)]; a.append(-sum(a))
    q=[F(random.randint(0,30),31) for _ in range(n)]; f=[F(random.randint(-14,14),30) for _ in range(n)]
    J=lambda qq: sum(a[i]*a[j]*Gf(qq[j]-qq[i]) for i in range(n) for j in range(n))
    qn=[q[i]+f[i] for i in range(n)]
    rho=[F(1,2)*sum(a[i]*k(q[j]-q[i]) for i in range(n)) for j in range(n)]
    rhs=4*sum(a[j]*f[j]*rho[j] for j in range(n))-2*sum(a[j]*f[j] for j in range(n))**2-sum(a[i]*a[j]*Lf(frac(q[j]-q[i]),f[j]-f[i]) for i in range(n) for j in range(n))
    ok2&=(J(qn)-J(q)==rhs)
print('(b) IT-02 seam identity:',ok1,' DeltaJ formula (sum a=0, spread<1):',ok2)
Ns=[23+32*i for i in range(50)]
print('(c) A,C mod5:',32%5,12%5,' M-N≡1 mod5 on cohort:',all(((3*(N+1)//8)-N)%5==1 for N in Ns if 3*(N+1)%8==0))
def Fm(m,t):
    if m==1: return 1.0
    d=abs(t-round(t)); return m*max(0.0,1-m*d)
def coef(fn,h,n=20000):
    return sum(fn((j+0.5)/n)*math.cos(2*math.pi*h*(j+0.5)/n) for j in range(n))/n
b=16; q=2; worst=0
for h in range(0,70):
    K=lambda t: Fm(b*q,t)-Fm(q,(b*t)%1)
    c=coef(K,h); pred=0.0 if h%b==0 else (math.sin(math.pi*h/(b*q))/(math.pi*h/(b*q)))**2
    worst=max(worst,abs(c-pred))
print('(d) float sanity K_q Fourier coeffs (q=2,h<70) max abs err:',round(worst,6))

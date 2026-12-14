import random, math, sys
from mpmath import mp, psi
mp.dps=20
def zeta2(u): return float(psi(1,1+u))
rng=random.Random(12345)
def gap():  # q_2(a)=3*4^-a : P(a>=k)=4^{-(k-1)}
    a=1
    while rng.random()<0.25: a+=1
    return a
def sample(j):
    K=0; C=0
    for i in range(j):
        C=3*C+(1<<K); a=gap(); K+=a
    M=1<<(K+1)
    r=(((1<<K)-C)*pow(3,-j,M))%M
    y=(3**j*r+C)>>K
    return r,M,y,K
for j in [10,14,20,30,50,80]:
    n=int(sys.argv[1]) if len(sys.argv)>1 else 20000
    s=s2=0.0; odd3=0; f1=0j
    for _ in range(n):
        r,M,y,K=sample(j)
        u=r/M
        v=zeta2(u); s+=v; s2+=v*v
        odd3+= (y%4==3)
        f1+=complex(math.cos(2*math.pi*u),math.sin(2*math.pi*u))
    m=s/n; se=math.sqrt((s2/n-m*m)/n)
    print(j, f"E={m:.5f}+-{se:.5f}  P(y=3mod4)={odd3/n:.4f}  |E e(u)|={abs(f1)/n:.4f}",flush=True)

# scan |nuhat_n(2^k)| over k in [n, 2.2n] by Monte Carlo; report max
import sys, numpy as np, math
n=int(sys.argv[1]); N=int(sys.argv[2]); rng=np.random.default_rng(n*13+5)
m=3**n; inv2=pow(2,-1,m)
ks=list(range(n, int(2.2*n)+2, max(1,n//25)))
gaps=rng.geometric(0.75,size=(N,n))
Zs=[]
for s in range(N):
    Z=0; pw=1; p3=1
    for i in range(n):
        pw=pw*pow(inv2,int(gaps[s,i]),m)%m
        Z=(Z+p3*pw)%m; p3*=3
    Zs.append(Z)
res={}
for k in ks:
    t=pow(2,k,m)
    ph=np.array([((t*Z)%m)/m for Z in Zs],dtype=float)
    res[k]=abs(np.exp(2j*np.pi*ph).mean())
kb=max(res,key=res.get)
print(f"n={n} N={N} noise~{1/math.sqrt(N):.4f} max_k |nuhat(2^k)| = {res[kb]:.4f} at k={kb} (k/n={kb/n:.2f}); profile:",{k:round(v,3) for k,v in res.items()},flush=True)

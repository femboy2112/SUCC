# Monte Carlo of |nuhat_n(2^k)| (the observed maximizing unit family) far beyond n=15.
import sys, numpy as np, cmath, math
n=int(sys.argv[1]); N=int(sys.argv[2]); rng=np.random.default_rng(n*7+1)
m=3**n; inv2=pow(2,-1,m)
ks=list(range(n-2,n+5))
acc={k:0j for k in ks}; acc_half=0j
gaps=rng.geometric(0.75,size=(N,n))
two_k={k:pow(2,k,m) for k in ks}; b=inv2
for s in range(N):
    Z=0; pw=1; p3=1
    for i in range(n):
        pw=pw*pow(inv2,int(gaps[s,i]),m)%m
        Z=(Z+p3*pw)%m; p3*=3
    for k in ks: acc[k]+=cmath.exp(2j*math.pi*((two_k[k]*Z)%m)/m)
    acc_half+=cmath.exp(2j*math.pi*((b*Z)%m)/m)
print(f"n={n} N={N} noise~{1/math.sqrt(N):.4f} |nuhat(2^k)|:",{k:round(abs(v)/N,4) for k,v in acc.items()}," |nuhat(2^-1)|:",round(abs(acc_half)/N,4),flush=True)

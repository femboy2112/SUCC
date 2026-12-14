# Independent Monte Carlo of E_{pi_j}[zeta(2,1+u_w)], u_w = r_w/2^{K+1}, closed-form r_w.
import sys, numpy as np
from scipy.special import polygamma
rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 777)
def A(y):
    t=3*y+1; a=(t & -t).bit_length()-1; return t>>a, a
def rw(word):
    j=len(word); K=0; C=0
    for a in word:   # C_w = sum_{i<j} 3^{j-1-i} 2^{K_i}
        C = 3*C + (1<<K); K += a
    mod = 1<<(K+1)
    r = ((1<<K) - C) * pow(3, -j, mod) % mod
    return r, K, C
def check(word):
    r,K,C = rw(word)
    y=r
    for a in word:
        y,b = A(y); assert b==a
    assert ((1<<K)*y == 3**len(word)*r + C)
    return True
j=int(sys.argv[1]); N=int(sys.argv[2])
gaps = rng.geometric(0.75, size=(N,j))
for i in range(50): check(list(map(int,gaps[i])))
us=np.empty(N); lowbit=np.empty(N)
for n in range(N):
    w=list(map(int,gaps[n])); r,K,C=rw(w)
    sh=K+1-60
    us[n]= (r>>sh)/2.0**60 if sh>0 else r/2.0**(K+1)
    y=((3**j)*r+C)>>K
    lowbit[n]= (y&3)==3
g=polygamma(1,1+us)
m=g.mean(); se=g.std(ddof=1)/np.sqrt(N)
f=[np.mean(np.exp(2j*np.pi*h*us)) for h in (1,2,3,4)]
from scipy.stats import kstest
print(f"j={j} N={N} E[g]={m:.6f} se={se:.6f} z(vs1)={(m-1)/se:+.2f} P(y=3mod4)={lowbit.mean():.4f} "
      f"|Fhat1..4|={[round(abs(x),4) for x in f]} KS_p={kstest(us,'uniform').pvalue:.3g}")

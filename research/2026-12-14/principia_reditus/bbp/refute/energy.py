import numpy as np
from fractions import Fraction
d=open('mp_digits.txt').read()
def z(n,prec=13):  # z_n = 0.d_{n+1}...
    return int(d[n:n+prec],16)/16**prec
def J(xs):
    x=np.sort(np.array(xs,dtype=np.float64)); N=len(x)
    # sum_{i<j} (x_j-x_i)^2 - (x_j-x_i) + 1/6
    idx=np.arange(N)
    S1=np.cumsum(x); S2=np.cumsum(x*x)
    tot=0.0
    # sum_j sum_{i<j} (xj^2 -2xj xi + xi^2) - (xj - xi)
    pre1=np.concatenate([[0],S1[:-1]]); pre2=np.concatenate([[0],S2[:-1]])
    sq = np.sum(idx*x*x - 2*x*pre1 + pre2)
    lin = np.sum(idx*x - pre1)
    pairs = N*(N-1)/2
    tot = sq - lin + pairs/6
    return (N/6 + 2*tot)/N**2
def tent(xs,q):
    t=np.zeros(q)
    for v in xs:
        for k in range(q):
            dd=abs(v-k/q); dd=min(dd,1-dd)
            t[k]+=max(0,1-q*dd)
    return t/len(xs)
for B in [1024,4096,16384]:
    xs=[z(n) for n in range(B,2*B)]
    t16=tent(xs,16); t4=tent(xs,4)
    print(B, "J=%.10e"%J(xs), "t16(0)=%.4f"%t16[0], "L1_16=%.4f"%np.abs(t16-1/16).sum(), "L1_4=%.4f"%np.abs(t4-1/4).sum())
# beyond window: largest shells available: B up to 16547
B=16547
xs=[z(n) for n in range(B,2*B)]
print(B,"J=%.4e"%J(xs))

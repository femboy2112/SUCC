import math, random
from fractions import Fraction as F
random.seed(1)
cnt=0
for trial in range(60):
    H=random.choice([3,5,9,15,21,35]); d=random.choice([1,3,5,7])
    K=d*H; g=random.choice([x for x in [3,5,7,9,15,21,35,45,63] if K%x==0] or [1]); lam=K//g
    if d>1 and math.gcd(lam,d)!=1: continue
    R=random.choice([1,16]); c=random.randrange(K*16)
    N=16*R*K; outs=set()
    for x in range(R*H):
        for j in range(d):
            for l in range(16):
                outs.add((16*d*x+c+lam*j+K*l)%N)
    assert len(outs)==N; cnt+=1
print("VA-SEW bijective in",cnt,"random admissible cases")
# VA-PRICE minimiser and Cauchy bound
for d in [3,5,7,11,13]:
    for a in [F(1,20),F(1,5),F(2,5),F(9,20)]:
        E=lambda j: j*j+2*a*j
        reps=list(range(-(d-1)//2,(d-1)//2+1))
        for j in reps:
            for k in range(-3,4):
                if k: assert E(j+k*d)>E(j)
        assert sum(E(j) for j in reps)/d==F(d*d-1,12)
print("VA-PRICE ok")

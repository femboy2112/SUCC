"""Independent high-precision diagnostic of the completed anchor and exact finite moment controls.
No nontrivial zero coordinates. mpmath values are NOT rigorous interval certificates.
"""
import json
from fractions import Fraction as Q
from math import comb
import mpmath as mp

mp.mp.dps=90
a=mp.mpf(3)/2
A=a*a

def Xi(s):
    return s*(s-1)*mp.power(mp.pi,-s/2)*mp.gamma(s/2)*mp.zeta(s)/2

# Compute the log of the complete xi directly rather than its quotient jets.
# t=0 corresponds to s=2. Differentiate along the centered squared coordinate.
L=mp.taylor(lambda v:mp.log(Xi(mp.mpf('0.5')+a*mp.sqrt(1-v))/Xi(2)),0,7)
h=[-(j+1)*L[j+1]/A for j in range(7)]
assert abs(Xi(-1)-Xi(2))<mp.mpf('1e-85')
assert abs(Xi(2)-mp.pi/6)<mp.mpf('1e-85')
assert all(sum((-1)**j*comb(k,j)*h[n+j] for j in range(k+1))>0 for n in range(7) for k in range(7-n))

# Independently test Bernstein probability transport using exact rational finite measures.
# Not a claim that these toy masses are the actual zeta measure.
checks=0
for r in range(1,8):
    atoms=[(Q(j,r+1),Q(2*j,r*(r+1))) for j in range(1,r+1)]
    moments=[sum(w*x**k for x,w in atoms) for k in range(17)]
    old=None
    for m in range(17):
        W=[comb(m,k)*sum((-1)**j*comb(m-k,j)*moments[k+j] for j in range(m-k+1)) for k in range(m+1)]
        direct=[comb(m,k)*sum(w*x**k*(1-x)**(m-k) for x,w in atoms) for k in range(m+1)]
        assert W==direct and sum(W)==1 and min(W)>=0
        if old is not None:
            assert old==[Q(m-k,m)*W[k]+Q(k+1,m)*W[k+1] for k in range(m)]
        old=W
        checks+=1

# Explicit exact polynomial mutant P(v)=1+v^(2m), with matching anchor
# and first 2m-2 response coefficients. Verify truncated identity P*R=-P'/A.
mutants=0
for m in range(1,33):
    K=8*m; p=2*m
    R=[Q(0)]*(K+1)
    for j in range(p-1,K+1,p):R[j]=Q(-4*p,9)*(-1)**((j+1-p)//p)
    assert all(R[j]==0 for j in range(p-1)) and R[p-1]<0
    assert [R[j]+(R[j-p] if j>=p else 0) for j in range(K+1)]==[Q(-4*p,9) if j==p-1 else Q(0) for j in range(K+1)]
    mutants+=1
print(json.dumps(dict(dps=mp.mp.dps, moments=[mp.nstr(x,70) for x in h], bernstein_cases=checks, polynomial_mutants=mutants),indent=2))

from fractions import Fraction as F
from itertools import combinations
from math import prod, gcd
# CP-05 backward coverage lemma
bad=0
for n in range(1,200001):
    if n%3==0: continue
    ks=[k for k in range(1,7) if (pow(2,k)*n)%9==1]
    if not ks: bad+=1; continue
    k=ks[0]; m=(2**k*n-1)//3
    if not(m>0 and m%2==1 and m%3==0 and 3*m+1==2**k*n): bad+=1
print('CP-05 coverage lemma bad',bad)
# FD-01 CRT correction iff, brute force small
def unique_ok(mods,W,t,e):
    k=len(mods)
    # min Hamming distance among codewords q in [0,W)
    d=min(sum(1 for m in mods if a%m!=b%m) for a in range(W) for b in range(a+1,W)) if W>1 else 99
    return d>2*t+e
def formula(mods,W,t,e):
    k=len(mods); r=k-2*t-e
    if r<=0: return False
    return prod(sorted(mods)[:r])>=W
mism=0;tot=0
moduli_sets=[(3,5,7),(2,3,5,7),(3,4,5),(5,7,9,11),(2,3,5,7,11)]
for mods in moduli_sets:
    for W in range(2,60):
        for t in range(0,3):
            for e in range(0,3):
                tot+=1
                if unique_ok(mods,W,t,e)!=formula(mods,W,t,e): mism+=1
print('FD-01 iff checks',tot,'mismatch',mism)
# SO-02: ||(QP)^k - R0|| = c^(2k-1), 2D lines, R0=0
def proj(v):
    a,b=map(F,v); n=a*a+b*b
    return [[a*a/n,a*b/n],[a*b/n,b*b/n]]
def mul(A,B): return [[sum(A[i][l]*B[l][j] for l in range(2)) for j in range(2)] for i in range(2)]
ok=True
for u,v in [((1,0),(1,1)),((1,2),(3,1)),((2,5),(7,3))]:
    P=proj(u);Q=proj(v)
    c2=F((u[0]*v[0]+u[1]*v[1])**2,(u[0]**2+u[1]**2)*(v[0]**2+v[1]**2))
    M=[[1,0],[0,1]]
    for k in range(1,6):
        M=mul(M,mul(Q,P))
        fro=sum(x*x for r in M for x in r)  # rank one => op norm^2
        ok&= fro==c2**(2*k-1)
print('SO-02 alternating projections exact',ok)

from itertools import product
from fractions import Fraction as Fr
def cw(w): return sum(2**j*3**sum(1 for i in range(j+1,len(w)) if w[i]==1) for j in range(len(w)) if w[j]==1)
def v2(x):
    x=abs(x); k=0
    while x%2==0: x//=2; k+=1
    return k
words=[w for n in range(1,6) for w in product((0,1),repeat=n)]
bad=0; tot=0
for w in words:
    for v in words:
        n,m=len(w),len(v); k,l=sum(w),sum(v)
        D=2**n-3**k; E=2**m-3**l
        if D==0 or E==0: continue
        Xi=cw(w)*E-cw(v)*D
        ww=[w[i%n] for i in range(n+m)]; vv=[v[i%m] for i in range(n+m)]
        j=next((i for i in range(n+m) if ww[i]!=vv[i]),None)
        tot+=1
        if j is None:
            if Xi!=0: bad+=1
        else:
            if Xi==0 or v2(Xi)!=j: bad+=1
print('HP-04 v2(Xi)=first mismatch, pairs',tot,'failures',bad)
# commutator translation check
import random
w=(1,0,1,1,0); v=(0,1,1)
def T(word,x):
    for b in word: x=(3**b*x+b)/Fr(2)
    return x
x=Fr(7,3); n,m=len(w),len(v)
print('commutator intercept', T(w,T(v,x))-T(v,T(w,x)), Fr(cw(w)*(2**m-3**sum(v))-cw(v)*(2**n-3**sum(w)),2**(n+m)))

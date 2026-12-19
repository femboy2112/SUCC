from fractions import Fraction as F
from itertools import product
import random
def E(word,b,j):
    B=len(word); cnt={}
    for s in range(B):
        w=tuple(word[(s+t)%B] for t in range(j)); cnt[w]=cnt.get(w,0)+1
    # f=b^j p ; E=sum_x b^-j (f-1)^2 = b^j sum p^2 -1
    return F(b**j)*sum(F(c,B)**2 for c in cnt.values())-1
def dens(word,b,j):
    B=len(word); d={}
    for s in range(B):
        w=tuple(word[(s+t)%B] for t in range(j)); d[w]=d.get(w,0)+F(b**j,B)
    return d
def interaction(word,b,k):
    # ||I_k||^2 via explicit double centering on (k+1)-words
    f=dens(word,b,k+1); fp=dens(word,b,k); fm=dens(word,b,k-1) if k>1 else {():F(1)}
    tot=F(0)
    for x in product(range(b),repeat=k+1):
        v=f.get(x,0)-fp.get(x[:-1],0)-fp.get(x[1:],0)+fm.get(x[1:-1],0)
        tot+=v*v
    return tot/F(b**(k+1))
ok=True
# Gollum
g=list(range(16))*3
print('Gollum E1,E2',E(g,16,1),E(g,16,2),'I1',interaction(g,16,1))
random.seed(1)
for trial in range(40):
    b=random.choice([2,3]); B=random.randint(3,9); w=[random.randrange(b) for _ in range(B)]
    Es=[F(0)]+[E(w,b,j) for j in range(1,6)]
    for k in range(1,5):
        if interaction(w,b,k)!=Es[k+1]-2*Es[k]+Es[k-1]: ok=False;print('CVX fail',w,k)
    for m in range(1,6):
        rhs=m*Es[1]+sum((m-k)*(Es[k+1]-2*Es[k]+Es[k-1]) for k in range(1,m))
        if rhs!=Es[m]: ok=False
print('TD-CVX/AMP ok',ok)

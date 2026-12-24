import mflux as mf
# minimal check of parallelogram on synthetic atoms
import random,cmath
random.seed(0)
D=10;B=5
atoms=[(0,random.randrange(D),random.choice([1,-1]),cmath.exp(2j*cmath.pi*random.random()),random.randrange(8)) for _ in range(12)]
def C(a,rr,q):
    cells={}
    for (gi,b,s,ph,lab) in atoms:
        if a<=b<a+rr: cells[(gi,lab%2**q)]=cells.get((gi,lab%2**q),0)+s*ph
    return cells
def Uf(rr,q):
    return sum(sum(abs(z)**2 for z in C(a,rr,q).values()) for a in range(1-rr,D))/(rr*B*B)
for rr in [1,2,4,8,16]:
    q=0
    lhs=Uf(2*rr,q)-Uf(rr,q)
    rhs=sum(sum((z*C(a+rr,rr,q).get(k,0).conjugate()).real for k,z in C(a,rr,q).items()) for a in range(1-2*rr,D))/(rr*B*B)
    print(rr,lhs,rhs)

from fractions import Fraction as F
import random, math, cmath
random.seed(3)
def fr(x): return x-math.floor(x)
def B2(x): x=fr(x); return x*x-x+F(1,6)
def J(pts):  # equal weights list
    n=len(pts); return sum(B2(x-y) for x in pts for y in pts)/(n*n)
badK=0; maxerr=0
for trial in range(60):
    N=random.randint(1,9)
    ws=[random.randrange(16) for _ in range(N)]; ys=[F(random.randrange(0,500),500) for _ in range(N)]
    zs=[(w+y)/16 for w,y in zip(ws,ys)]
    beta=J(zs)-J(ys)/256
    # PA1 float
    tot=0.0
    brk=sorted(set([float(y) for y in ys]+[0.0,1.0]))
    for r in range(1,16):
        xi=cmath.exp(2j*math.pi*r/16); c=xi/(1-xi)
        for a,b in zip(brk,brk[1:]):
            t=(a+b)/2
            C=sum(xi**w*((1 if float(y)<=t else 0)+c) for w,y in zip(ws,ys))/N
            tot+=abs(C)**2*(b-a)
    maxerr=max(maxerr,abs(tot/128-float(beta)))
    # PA3 exact
    G=lambda t,u: F(1,4)-abs(t-u)/2
    gs=[]
    for w,y in zip(ws,ys):
        gs.append([((-1)**((w>>i)&1), (F(w%(2**i))+y)/2**i) for i in range(4)])
    S=sum(s1*s2*G(t1,t2) for g in gs for h in gs for s1,t1 in g for s2,t2 in h)
    K=S/(32*N*N)
    nu=[]
    for z in zs:
        nu+= [fr(z*2**i) for i in range(4)]
    Dnu=[fr(2*x) for x in nu]
    if K!=J(nu)-J(Dnu)/4: badK+=1
    # binom bit
    for w in range(16):
        for i in range(4): assert math.comb(w,2**i)%2==((w>>i)&1)
print("PA1 max abs float err",maxerr,"PA3 exact mismatches",badK)

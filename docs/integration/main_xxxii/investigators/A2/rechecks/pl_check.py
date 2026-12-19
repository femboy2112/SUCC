from fractions import Fraction as F
import math, itertools, random
def fr(x): return x-math.floor(x)
def L(t): t=fr(t); return F(1,4)-min(t,1-t)
def B2(x): x=fr(x); return x*x-x+F(1,6)
# L = 2[G(t)-G(2t)/4]
assert all(L(F(k,997))==2*(B2(F(k,997))-B2(F(2*k,997))/4) for k in range(997))
# step-function inner product identity
for _ in range(200):
    b,d=random.randint(0,1),random.randint(0,1); y,w=F(random.randrange(100),100),F(random.randrange(100),100)
    assert (-1)**(b+d)*(F(1,4)-abs(y-w)/2)==L((b+y)/2-(d+w)/2)
# r(u) star split and kappa
r=lambda u: F(4,8*u-7)-F(2,8*u-4)-F(1,8*u-3)-F(1,8*u-2)
rs=lambda u: F(6,(8*u-7)*(8*u-4))+F(4,(8*u-7)*(8*u-3))+F(5,(8*u-7)*(8*u-2))
assert all(r(u)==rs(u) for u in range(1,200))
print("u^2 r(u) at u=10^6:", float(r(10**6)*10**12), "kappa=15/64=",15/64)
# PL-PROJ quadrature: theta with p-primary parts at primes S0
random.seed(5)
for trial in range(40):
    S0=random.sample([3,5,7,11,13],random.randint(1,3))
    other=random.choice([1,4,9,16])
    # theta = sum_p a_p/p + c/other
    alpha={p:random.randrange(1,p) for p in S0}
    c=F(random.randrange(other),other)
    theta=c+sum(F(a,p) for p,a in alpha.items())
    # direct average over units
    tot=F(0);cnt=0
    for us in itertools.product(*[range(1,p) for p in S0]):
        th=theta+sum((u-1)*F(alpha[p],p) for u,p in zip(us,S0))
        tot+=L(th);cnt+=1
    direct=tot/cnt
    # formula
    num=F(0)
    for k in range(len(S0)+1):
        for S in itertools.combinations(S0,k):
            MS=math.prod(S); R=[p for p in S0 if p not in S]
            thR=theta-sum(F(alpha[p],p) for p in R)
            num+=(-1)**(len(S0)-len(S))*L(MS*thR)/MS
    form=num/math.prod(p-1 for p in S0)
    assert direct==form,(S0,direct,form)
    bound=F(1,4)*math.prod(F(p+2,p*p) for p in S0)
    assert abs(direct)<=bound
print("PL quadrature formula and PL-PROJ bound: OK on 40 random banks")

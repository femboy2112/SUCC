from fractions import Fraction as Fr
import random, math
random.seed(1)
fr=lambda t:t-math.floor(t)
K=lambda t:fr(t)**2-fr(t)+Fr(1,6)
def k(t): return 2*fr(t)-1+(1 if fr(t)==0 else 0)
def L(u,d):
    if u==0: return abs(d)
    return 2*max(0,-u-d,u+d-1)
ok=True
for _ in range(3000):
    u=Fr(random.randint(0,39),40); d=Fr(random.randint(-39,39),40)
    ok&= K(u+d)-K(u)==k(u)*d+d*d-L(u,d)
print('IT-02 (3) identity on 3000 rational grid cases:',ok)
# IT-01 (1),(2) on random clouds with ties
ok=True
for _ in range(300):
    N=random.randint(1,9); t=[Fr(random.randint(0,11),12) for _ in range(N)]
    J=sum(K(b-a) for a in t for b in t)/N**2
    tb=sum(t)/N
    R=[sum(1 for y in t if y<x)+Fr(sum(1 for y in t if y==x),2) for x in t]
    rho=[x-tb+Fr(1,2)-r/N for x,r in zip(t,R)]
    from collections import Counter
    Fl=sum(c**3 for c in Counter(t).values())/Fr(6*N**3)
    ok&= J==2*sum(r*r for r in rho)/N+Fl and sum(rho)==0
    ok&= all(r==sum(k(x-y) for y in t)/(2*N) for x,r in zip(t,rho))
print('IT-01 (2) J=2E rho^2+F, E rho=0, rho_j=(2N)^-1 sum k: ',ok)
# IT-04 split
ok=all(Fr(4,8*n-7)-Fr(2,8*n-4)-Fr(1,8*n-3)-Fr(1,8*n-2)==Fr(6,(8*n-7)*(8*n-4))+Fr(4,(8*n-7)*(8*n-3))+Fr(5,(8*n-7)*(8*n-2)) for n in range(1,200))
print('IT-04 split',ok)
# (13) integral
I=sum(1/((1+ (i+.5)/200000)**3*(2+(i+.5)/200000)**3) for i in range(200000))/200000
print('int_1^2 da/(a^3(a+1)^3) =',I,' claimed',math.log(4096/729)-61/36)

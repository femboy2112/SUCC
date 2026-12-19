from fractions import Fraction as F
import math, random
random.seed(2)
def fr(x): return x-math.floor(x)
def B2(x): x=fr(x); return x*x-x+F(1,6)
def L(t): t=fr(t); return F(1,4)-min(t,1-t)
bad=0
for _ in range(200):
    M=random.choice([5*7,5*7*11,3*5*7*13,11*13]); k=random.randint(0,5); n=random.randint(0,3)
    th_n=F(random.randrange(1000),1000); th_m=F(random.randrange(1000),1000)
    s=random.choice([1,2,4,8]); t=random.choice([1,2,4,8])
    # theta_n(y)=th_n+16^n y/M, theta_m(y)=th_m+16^(n+k) y/M
    g=math.gcd(M,16**k-1)
    lhs=sum(B2(th_n+F(16**n*y,M)-th_m-F(16**(n+k)*y,M)) for y in range(M))/M
    if lhs!=F(g,M)**2*B2(F(M,g)*(th_n-th_m)): bad+=1
    gg=math.gcd(M,abs(s-t*16**k))
    lhs2=sum(L(s*(th_n+F(16**n*y,M))-t*(th_m+F(16**(n+k)*y,M))) for y in range(M))/M
    rhs2=F(gg,M)**2*L(F(M,gg)*(s*th_n-t*th_m)) if gg!=M else L(s*th_n-t*th_m)
    if lhs2!=rhs2: bad+=1
print("AR-GREEN/AR-FOLD mismatches:",bad)

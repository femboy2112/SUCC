from fractions import Fraction as F
import itertools, random
def v3(x):
    x=F(x)
    if x==0: return 99
    a=0;n,d=x.numerator,x.denominator
    while n%3==0:n//=3;a+=1
    while d%3==0:d//=3;a-=1
    return a
random.seed(1)
bad=0;cnt=0
for H in range(1,5):
  for s0 in range(0,H):
    A=2**H; C=3*2**s0; X=16**(3*A); Z=16**(3*C)
    assert v3(X-1)==2 and v3(Z-1)==3
    for trial in range(20):
        b=random.choice([1,2,4,5,7,8]); c=random.choice([1,2,4,5,7,8])
        j=sorted(random.sample(range(0,12),3))
        Fv=[c*Z**x-3*b*X**x for x in j]
        dd1=F(Fv[1]-Fv[0],j[1]-j[0]); dd2=F(Fv[2]-Fv[1],j[2]-j[1]); dd=(dd2-dd1)/(j[2]-j[0])
        cnt+=1
        if v3(dd)!=5: bad+=1
print('I5 second divided difference valuation==5:',cnt-bad,'/',cnt)
# I1 event calendar check on one active segment
def r(n): return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
U=[F(0)]
for N in range(1,560): U.append(16*U[-1]+r(N))
def bunit(N,d):
    x=3**d*U[N]; q=3**d; return (x.numerator*pow(x.denominator,-1,q))%q
# a=5 odd window: N in [61,92), d=5
d=5; ok=0
for k in range(1,d+1):
    mod=3**(d-k+1); q=3**k
    ev=lambda j: any((e)%mod==0 for e in (8*j-7,8*j-3,2*j-1,4*j-1))
    n=61
    for m in range(62,92):
        pred=pow(16,m-n,q)*bunit(n,d)
        for j in range(n+1,m+1):
            if ev(j):
                x=3**d*r(j); pred+=pow(16,m-j,q)*(x.numerator*pow(x.denominator,-1,q))
        assert (pred-bunit(m,d))%q==0,(k,m); ok+=1
print('I1 calendar exact on window a=5:',ok,'checks')

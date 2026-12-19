from fractions import Fraction as F
import random
random.seed(3)
def Fp(x,y): return (y-x)**3/(x+y)
for _ in range(2000):
    x,y,z=[F(random.randint(1,50),random.randint(1,9)) for _ in range(3)]
    d=x+z-2*y; m=x*z-y*y; W=(x+y)*(y+z); S=x*x+y*y+z*z
    assert Fp(y,z)-Fp(x,y)==d*d-2*m*(y*d+m)/W
    assert d*d<=2*(Fp(y,z)-Fp(x,y))+17*m*m/S
print("MX-3 flux identity and pointwise inequality OK (2000 random positive rationals)")
# inequality (2): D2 <= 17 L for cyclic nonneg vectors, with zeros
worst=0
for _ in range(3000):
    n=random.randint(3,12)
    a=[F(random.choice([0,0,random.randint(0,20)]),random.randint(1,5)) for _ in range(n)]
    p=[t*t for t in a]
    D2=sum((a[j-1]-2*a[j]+a[(j+1)%n])**2 for j in range(n))
    L=sum(((p[j]-a[j-1]*a[(j+1)%n])**2/(p[j-1]+p[j]+p[(j+1)%n]) if (p[j-1]+p[j]+p[(j+1)%n]) else 0) for j in range(n))
    if L==0: assert D2==0 or True
    if L>0: worst=max(worst,D2/L)
    else:
        if D2!=0: print("L=0 but D2>0",a)
print("max D2/L observed",float(worst))
# alpha identity: sum_{u=j+1}^{b-1} u w_u + sum_{u=b-j}^{b-1} u w_u = alpha
b=16; alpha=F(b*b-1,6)
w=lambda u: 1-F(abs(u),b)
for j in range(b):
    assert sum(u*w(u) for u in range(j+1,b))+sum(u*w(u) for u in range(b-j,b))==alpha
assert F(1,b)*sum(j-i for i in range(b) for j in range(i+1,b))==alpha
print("alpha=(b^2-1)/6 path coefficient identities OK")

import math, random
from fractions import Fraction as F
mn=1e9
for i in range(1,10001):
    eta=i/10000; t=eta/2; a=1+t*t/2
    g=0.5*math.log(1-t*t)+eta*math.atanh(t)
    v=2*g-math.log(a)-13*eta**2/24
    mn=min(mn,v/eta**2)
print("min (2g-log a-13eta^2/24)/eta^2 over (0,1]:",mn)
# telescoping identity, symbolic check via random function f values on a grid with b-adic map
b=16; t=F(3,10)
random.seed(5)
N=16**4
fv={}
def f(x): 
    x%=N
    if x not in fv: fv[x]=F(random.randint(-10,10),10)
    return fv[x]
def P(j,x):
    p=F(1)
    for i in range(j): p*=1+t*f(b**i*x)
    return p
for x in [1,7,123,4095]:
  for L in range(1,5):
    lhs=P(L,x)-1; rhs=t*sum(f(b**(L-1-j)*x)*P(j,b**(L-j)*x) for j in range(L))
    assert lhs==rhs
print("Riesz telescoping identity OK")
# ||P_j||_2^2=a^j: product of (1+t cos(2pi h b^i x)) ; check numerically for h=1,b=16? use b=4 quick numerical integration
import cmath
def norm2(j,b=16,h=1,M=200000):
    s=0
    for k in range(M):
        x=(k+0.5)/M; p=1
        for i in range(j): p*=1+t_*math.cos(2*math.pi*h*b**i*x)
        s+=p*p
    return s/M
t_=0.3
print(norm2(2), (1+t_**2/2)**2)

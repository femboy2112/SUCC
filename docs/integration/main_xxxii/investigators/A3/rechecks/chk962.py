from fractions import Fraction as F
from decimal import Decimal as D, getcontext
import math
getcontext().prec=50
S=sum(F(16)**(1-N)*(F(4,8*N-7)-F(1,8*N-3)) for N in range(1,40))
print('CR-PI lhs-rhs', math.pi+math.log(5)-2*math.atan(0.5)-float(S))
r1=F(47,15); print('752/225',F(16,15)*r1==F(752,225), float(F(752,225))>math.pi, float(r1+F(4,9)/15)>math.pi)
# CR-3 free semigroup / cylinders small check
def f(x,h):return (3*x+1)/F(2**h)
def v2(n):
    c=0
    while n%2==0:n//=2;c+=1
    return c
import itertools
for m in range(1,4):
    for w in itertools.product(range(1,4),repeat=m):
        H=sum(w);Hs=[sum(w[:i]) for i in range(m)];B=sum(3**(m-1-i)*2**Hs[i] for i in range(m))
        k=((2**H-B)*pow(3**m,-1,2**(H+1)))%2**(H+1)
        if k%2==0: k+=2**(H+1)  # should be odd already
        x=k;ok=True
        for h in w:
            if v2(3*x+1)!=h: ok=False;break
            x=(3*x+1)//2**h
        assert ok and k%2==1,(w,k)
        assert (x - B*pow(2**H,-1,3**m))%3**m==0
print('cylinders ok')

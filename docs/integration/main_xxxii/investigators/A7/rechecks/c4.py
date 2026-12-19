import math
from fractions import Fraction as F
from math import comb
S=0.0
for L in range(1,700):
    Nm=sum(comb(L,s) for s in range(L+1) if 3**s>2**L) if L<300 else None
    if Nm is None:
        # use log-space approx
        lo=math.ceil(L*math.log(2)/math.log(3)+1e-12)
        Nm=sum(comb(L,s) for s in range(lo,L+1))
    S+=Nm/2**L/L
print("C+ =",1/(2*math.exp(S)))
# 97/100 bound check
for L in range(1,120):
    Nm=sum(comb(L,s) for s in range(L+1) if 3**s>2**L)
    assert F(Nm,2**L)<=F(97,100)**L, L
print("97/100 ok to 200")
def T5(x): return x//2 if x%2==0 else 5*x+1
def T3(x): return x//2 if x%2==0 else 3*x+1
def cyc(f,x):
    seen=[x];y=f(x)
    while y!=x: seen.append(y); y=f(y)
        
    return sorted(z for z in seen if z%2)
print(cyc(T5,1),cyc(T5,13),cyc(T5,17),cyc(T3,-1),cyc(T3,-5),cyc(T3,-17))
print((4/3)*math.log(4)-math.log(3), math.log(3))

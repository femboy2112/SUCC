from fractions import Fraction as F
from math import floor
def r(n): return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
U=F(0);m=0;f=F(0);bad=0;etas=[]
for n in range(1,200):
    assert F(2,8*n-4)+F(1,8*n-2)==F(3*n-1,(2*n-1)*(4*n-1))
    c=floor(16*f+r(n)); U=16*U+r(n); mn=floor(U); assert mn==16*m+c, (n,mn,m,c); m=mn; f=U-m
    assert U.denominator%2==1
    for h in range(1,6):
        x=(h*U)%2; order=(2*x.denominator)//__import__('math').gcd(x.numerator,2*x.denominator) if x!=0 else 1
        if order%4==0: bad+=1
    etas.append((-1)**m)
print('U1',F(47,15)==r(1),'bad order4',bad,'eta1,eta2',etas[:6])

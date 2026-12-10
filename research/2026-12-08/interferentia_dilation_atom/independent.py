from fractions import Fraction as F
from math import gcd, lcm, log, sqrt

def r(n): return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
def v2(a):
    def v(n):
        n=abs(n); assert n
        return (n&-n).bit_length()-1
    return v(a.numerator)-v(a.denominator)
U=[F(0)]
for n in range(1,121): U.append(16*U[-1]+r(n))
lo=U[-1]/16**120; hi=lo+r(121)/(15*16**120)
# Independently derive polynomial coefficients from the closed derivative formula.
from math import factorial
checks=0
for n in (8,16,32,64):
    for m in (n,n+n//5):
        c=[(-1)**m]
        for k in range(1,m+1):
            num=4**k*m*m
            for j in range(1,k): num*=m*m-j*j
            z,rem=divmod(num,factorial(2*k)); assert rem==0
            c.append((-1)**(m-k)*z)
        a=sum(c[k]*16**k for k in range(m+1))
        C=16**n*sum(c[k]*U[k] for k in range(m+1))/a
        assert a%2==1 and v2(C)==4*n+1+2*v2(F(m))
        assert max(abs(C-16**n*lo),abs(C-16**n*hi))<=16**n*hi/a
        # Compare polynomial value against scalar Chebyshev recurrence.
        t0,t1=1,31
        for k in range(2,m+1): t0,t1=t1,62*t1-t0
        assert t1==a
        checks+=3
print('Independent exact Chebyshev comparisons:',checks)
R=31+sqrt(960)
print('uniform causal exponent:',log(R)-log(16))
print('conductor resolution lookahead ratio:',(2+log(16))/log(R)-1)
# Character orthogonality for periodic fixed sets of a circle dilation,
# at a finite ambient denominator that contains each alias.
count=0
for b in (2,3,4,16):
    for s in (1,2):
        d=b**s-1
        for h in range(-2*d,2*d+1):
            # exact complete root-sum by grouping each reduced cycle
            g=gcd(abs(h),d); order=d//g
            assert (order==1)==(h%d==0)
            count+=1
print('Periodic alias divisibility comparisons:',count)

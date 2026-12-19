from fractions import Fraction as F
def r(n): return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
def mod2(x,b):
    M=2**b; return (x.numerator*pow(x.denominator,-1,M))%M
b=400
S=F(0)
# accumulate mod 2^b directly
s=0
for j in range(0,b//4+3):
    s=(s+pow(16,j,2**b)*mod2(r(-j),b))%2**b
print('F_2(0) mod 2^400 == 0 :',s==0)
# F_2(-1) = -r(0)/16 claim
print('r(0)',r(0), ' -r(0)/16=',-r(0)/16)
# U_N == F_2(N) mod 2^b check for small N
def F2(x,b):
    s=0
    for j in range(0,b//4+3): s=(s+pow(16,j,2**b)*mod2(r(x-j),b))%2**b
    return s
U=F(0)
for N in range(1,40):
    U=16*U+r(N); assert mod2(U,120)==F2(N,120)
print('U_N==F2(N) mod 2^120 N<40 ok')
# mutated source control r+c
c=1; s=0
for j in range(0,b//4+3): s=(s+pow(16,j,2**b)*mod2(r(-j)+c,b))%2**b
print('mutated origin == -c/15:', s==mod2(F(-c,15),b))

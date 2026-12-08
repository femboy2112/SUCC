from fractions import Fraction as F
from math import gcd,lcm
bad=[]
for n in range(1,4097):
 p=4*F(1,8*n-7)-2*F(1,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
 q=4*F(1,8*n-6)+2*F(1,8*n-5)+2*F(1,8*n-4)-F(1,2*(8*n-1))
 g=lcm(3,2*n-1)
 assert gcd(p.denominator,q.denominator)==g//(3 if n%9==8 else 1),(n,g,gcd(p.denominator,q.denominator))
 if n%9==8: bad.append(n)
print('4096 exact reduced common conductor checks; 3-loss at',len(bad),'clocks; first',bad[:8])

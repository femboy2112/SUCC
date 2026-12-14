# K2: the LITERAL orbit has a full delta-lock (delta=1/256 < 1/17) of aspect 43 > 42 to a purely periodic target.
from fractions import Fraction as F
import mpmath as m
d=open('mp_digits.txt').read()
B=100; P=43*B+2
A=int(d[:P],16)                      # block = first P hex digits of alpha
xi=F(A,16**P-1)                      # purely periodic, period P
m.mp.prec=4*(P+400)
alpha=m.pi/16
diff=alpha-m.mpf(xi.numerator)/xi.denominator
worst=max(abs(m.mpf(16)**k*diff - m.nint(m.mpf(16)**k*diff)) for k in range(B,43*B))
print("window [%d,%d) aspect %.2f, target period P=%d, max ||16^m(alpha-xi)|| = %s, < 1/17: %s"%(B,43*B,43,P,m.nstr(worst,5),worst<m.mpf(1)/17))
# XB-03(b) bound with d=16^P-1 is not violated (bound is height-dependent):
import math
L=42*B; n=B; bound=41*n+42*math.log(16**P-1,16)-40+math.log(1/256,16)
print("L=",L," XB-03(b) height-dependent bound =",round(bound,1)," L<bound:",L<bound)
# K1: positivity of registers is an inequality 'built from r(n) and the recurrence' true at c=0, false at c=-alpha
r1=F(4,1)-F(2,4)-F(1,5)-F(1,6)
m.mp.dps=30
print("U_1(0)=r(1)=",r1,"=",float(r1),"  U_1(-alpha)=r(1)-pi=",m.mpf(r1.numerator)/r1.denominator-m.pi)

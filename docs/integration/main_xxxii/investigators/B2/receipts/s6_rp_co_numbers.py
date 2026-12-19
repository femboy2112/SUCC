# B2: RP-01 bank uniqueness/Parseval support; CO-C4 hostile constants; RP-01 exponent algebra. Exact.
from fractions import Fraction as F
import itertools, math
out={}
for (A,C) in [(32,12),(2,6),(4,12)]:
    RA,RC=16**A,16**C
    for L in range(1,5):
        S=set()
        for digs in itertools.product([(0,0),(1,0),(-1,0),(0,1),(0,-1)],repeat=L-1):
            S.add((sum(d[0]*RA**(j+1) for j,d in enumerate(digs)),sum(d[1]*RC**(j+1) for j,d in enumerate(digs))))
        out[(A,C,L)]=(len(S)==5**(L-1))
print('RP01 |Gamma_L|=5^(L-1):',all(out.values()))
# Parseval support: frequencies of prod_{k=1}^{j} (1+t f(T^k z)) all distinct -> ||P_j||^2=(1+t^2/4)^j
A,C,v=32,12,1; RA,RC=16**A,16**C
fr=[(0,v),(v,0),(0,-v),(-v,0)]
okP=True
for j in range(1,4):
    seen=set()
    for choice in itertools.product([None]+fr,repeat=j):
        key=(sum(c[0]*RA**(k+1) for k,c in enumerate(choice) if c),sum(c[1]*RC**(k+1) for k,c in enumerate(choice) if c))
        if key in seen: okP=False
        seen.add(key)
print('RP01 product frequencies distinct (Parseval exact) j<=3:',okP)
# RP-01 exponent algebra: for t=eta/2<=1/2: 2*eta*t-(4/3+1/4)t^2 = 29 eta^2/48 >= eta^2/2
eta=F(1,3); t=eta/2
print('RP01 2eta t-(19/12)t^2 == 29eta^2/48:',2*eta*t-(F(4,3)+F(1,4))*t*t==F(29,48)*eta*eta, ' 1/(1-t^2)<=4/3 for t<=1/2:',1/(1-F(1,4))==F(4,3))
# CO-C4 constants
a=F(8*16**7,16**8-1)
def dist(x): x=x-math.floor(x); return min(x,1-x)
def P(x): return 4-2*sum(dist(j*x) for j in (1,2,3,4,6,7))
print('C4: 1/2<a<1/2+1e-8:',F(1,2)<a<F(1,2)+F(1,10**8))
others=[a/16**k for k in range(1,8)]
print('C4: max other phase a/16 < 1/31:',max(others)<F(1,31))
print('C4: P(1/2)=1,P(0)=4:',P(F(1,2))==1,P(F(0))==4, ' P(a)=',float(P(a)))
gap=min(P(x) for x in others)-P(a)
print('C4: min_other P - P(a) > 3/2 :',gap>F(3,2), float(gap))
print('C4: bound 4-46/31-(1+46e-8) > 3/2:',4-F(46,31)-(1+F(46,10**8))>F(3,2))
print('C4: floor(B/2)/B>=7/16 for 8<=B<=10^4:',all(F(B//2,B)>=F(7,16) for B in range(8,10001)))
print('C4: (3/2)(7/16)-92/1000>1/2:',F(3,2)*F(7,16)-F(92,1000)>F(1,2),'  (1.96/2)(7/16)-7/1000>2/5:',F(196,200)*F(7,16)-F(7,1000)>F(2,5))
# cos lower bound at other residues: cos(2 pi x)>=1-(2pi x)^2/2 >= 1-(7/31)^2/2 > 0.97
print('C4: 1-(7/31)^2/2 > 0.97:',1-F(7,31)**2/2>F(97,100), '; cos(2pi a)<-0.99999 (float):',math.cos(2*math.pi*float(a)))
# LR-06 comparator: phases constant on cohort N≡23 mod 32 -> N≡3 mod4, M≡1 mod4 and T-fixed
x=lambda n: F(16**(n-1)%(16**4-1),16**4-1)
Ns=[23+32*i for i in range(6)]
print('LR06 x_N const=256/65535:',all(x(N)==F(256,65535) for N in Ns),' M=3(N+1)/8 ≡1 mod4 phases const 1/65535:',all(x(3*(N+1)//8)==F(1,65535) for N in Ns if (3*(N+1))%8==0), [3*(N+1)//8 for N in Ns])

from fractions import Fraction as F
from math import comb, factorial
from itertools import combinations

def r(n):return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
def mul(a,b):
 c=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c
def add(a,b):return [ (a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]
u=[F(0),F(1),-F(1,2)];v=[F(0),F(0),F(1,2)]
up=vp=[F(1)]; # lists of powers separately
us=[[F(1)]];vs=[[F(1)]]
for _ in range(8):us.append(mul(us[-1],u));vs.append(mul(vs[-1],v))
packets=[]
for j in range(8):
 p=[F(0)]
 for k in range(j+1):p=add(p,mul(us[k],vs[j-k]))
 packets.append(mul([F(1,4),-F(1,4)],p))
U=[F(0)]
for n in range(1,181):U.append(16*U[-1]+r(n))
xlo=U[180]/16**180;xhi=xlo+r(181)/(15*16**180)
def corners(steps):
 return [(sum(a),(-1)**len(a)) for k in range(len(steps)+1) for a in combinations(steps,k)]
def moment(poly,n,steps):
 return sum(c*w/F(8*(n+d)+i+1) for i,c in enumerate(poly) for d,w in corners(steps))
checks=0; examples=[]
for n in (0,7,31,67):
 for steps in ((),(1,),(2,),(8,),(31,),(2,2),(2,8)):
  C=sum(w*U[n+d] for d,w in corners(steps));scale=sum(w*16**(n+d) for d,w in corners(steps))
  J0=scale*xlo-C;J1=scale*xhi-C;lo,hi=sorted((J0,J1));assert lo>0
  part=F(0)
  for M,p in enumerate(packets,1):
   val=moment(p,n,steps);assert val>0;part+=val
   rho=F(M+2,2**(M+1));assert part<lo and part>=(1-rho)*hi
   checks+=2
   if n==31 and M==4 and steps in ((),(2,),(2,2)):examples.append((steps,part.denominator.bit_length(),float((hi-part)/hi)))
print('Oily mixed moment signed and relative remainder checks:',checks)
print('n=31, M=4 (steps, denominator bits, relative upper error):',examples)

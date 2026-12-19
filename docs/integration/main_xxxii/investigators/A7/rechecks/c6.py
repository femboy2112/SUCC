from fractions import Fraction as F
def S(x):
    x=F(x)
    return x/2 if x.numerator%2==0 else (3*x+1)/2
x=31;n=0;k=0;surp=[]
while x!=1:
    if x%2: k+=1
    x=int(S(x)); n+=1; surp.append(2*k-n)
print(n,k,min(surp),surp[-1])
assert S(6)==3 and S(3)==5 and F(5,6)==F(5,6)
x=F(5,7); orb=[x]
for _ in range(4): x=S(x); orb.append(x)
print(orb)
x=F(19,5); orb=[x]
for _ in range(5): x=S(x); orb.append(x)
print(orb)
# word 110000
c=1*3+2*1; D=64-9; print(c,D,F(c,D))
# OR-01 universal check
import math
for x0 in range(3,3000):
    x=x0;k=0
    for nn in range(1,200):
        if x%2: k+=1
        x=int(S(x))
        if nn==2*k: assert 6*x<=5*x0,(x0,nn)
print("OR-01 ok")

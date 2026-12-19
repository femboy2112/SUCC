from itertools import product
from fractions import Fraction
def C(x): b=x%2; return (3**b*x+b)//2
def word(x,m):
    w=[];
    for _ in range(m): w.append(x%2); x=C(x)
    return w,x
def cw(w):
    m=len(w); return sum(b*2**j*3**sum(w[j+1:]) for j,b in enumerate(w))
bad=0;tot=0
for m in range(1,11):
    for w in product([0,1],repeat=m):
        A=2**m;s=sum(w);B=3**s;c=cw(list(w))
        for x in range(1,3000):
            ok=(B*x+c)%A==0
            aw,y=word(x,m)
            actual=(list(w)==aw)
            tot+=1
            if ok!=actual or (ok and (B*x+c)//A!=y): bad+=1
print('GA-38 forward-integrality <=> actual word, endpoint formula: checks',tot,'bad',bad)
# FUCC: B | Ay - c  iff y has a positive predecessor x with word w (x=(Ay-c)/B >0)
bad=0
for m in range(1,9):
    for w in product([0,1],repeat=m):
        A=2**m;s=sum(w);B=3**s;c=cw(list(w))
        for y in range(1,2000):
            num=A*y-c
            if num%B==0 and num>0:
                x=num//B
                if word(x,m)!=(list(w),y): bad+=1
print('FUCC reverse consistency bad',bad)
# one-step norm: max preimage count of C
from collections import Counter
cnt=Counter(C(x) for x in range(1,200000))
print('max preimages (y<50000)',max(v for k,v in cnt.items() if k<50000))
print('C(3),C(10)',C(3),C(10)); print('x=7 word',word(7,8))

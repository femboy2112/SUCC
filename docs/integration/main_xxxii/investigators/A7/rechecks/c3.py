from fractions import Fraction as F
import random, math
def T(x): return x//2 if x%2==0 else (3*x+1)//2
def word(x,m):
    w=[]
    for _ in range(m): w.append(x%2); x=T(x)
    return w,x
def B(w,h=3):
    p=len(w); return sum(w[i]*2**i*h**sum(w[i+1:]) for i in range(p))
def ws(s): return [int(c) for c in s]
# affine signal
for x in range(-500,500):
    for m in range(1,12):
        w,y=word(x,m); s=sum(w)
        assert 2**m*y==3**s*x+B(w)
# residue bijection
for m in range(1,10):
    res=set()
    for i in range(2**m):
        w=[(i>>j)&1 for j in range(m)]; s=sum(w)
        r=(-B(w)*pow(3,-s,2**m))%2**m
        assert word(r,m)[0]==w; res.add(r)
    assert len(res)==2**m
print("affine/bijection ok")
def Dl(w): return 2**len(w)-3**sum(w)
for s,d,b in [("00010011101",1805,5320),("00011110111",-139,18904),("00001111111",-139,32944)]:
    w=ws(s); assert Dl(w)==d and B(w)==b,(s,Dl(w),B(w))
assert F(B(ws("00011110111")),-139)==-136
assert [F(B(ws(s)),Dl(ws(s))) for s in ("0000011","0000101")]==[F(160,119),F(16,17)]
# 95/361 closure
w=ws("00010011101"); d,b=1805,5320
assert math.gcd(d,95)==95 and b%95==0 and b%361!=0 and F(b,d)==F(56,19)
# rotation identity
for _ in range(3000):
    p=random.randint(2,14); w=[random.randint(0,1) for _ in range(p)]
    s=sum(w)
    if s in(0,p): continue
    k=random.randint(1,p-1); u,v=w[:k],w[k:]; t=sum(u)
    assert 2**k*B(v+u)-3**t*B(u+v)==Dl(w)*B(u)
w=ws("00111"); assert Dl(w)==5 and B(w)==76 and B(w[3:]+w[:3])==31
w=ws("00101111"); assert Dl(w)==13 and B(w)==1364
# shifted clock example
w=ws("00011110"); assert Dl(w)==175 and B(w)==520 and 175//math.gcd(175,520)==35
q=35
def R(i,L):
    k=sum(w[(i+j)%8] for j in range(L)); return q//math.gcd(q,2**L-3**k)
assert (R(0,3),R(1,3))==(5,7)
# X=8,Y=3 words
for s,sig in [("010100",14),("001100",20)]:
    assert B(ws(s))==sig and Dl(ws(s))==55
# 101000 vs 000011 r=2
U=ws("101000");V=ws("000011")
X,Y=2**6,3**2; C=(X**2-Y**2)//(X-Y)
assert B(V)-B(U)==C or B(U)-B(V)==C, (B(V)-B(U),C)
Z=B(V+U); g=math.gcd(C,B(V)-B(U))
qq=(C//g)*(abs(X-Y)//math.gcd(X-Y,Z//g))
assert qq==55,(qq)
# x=7 counterexample
w,y=word(7,8); assert w==ws("11101001") and B(w)==347 and y==8
# 100 closes at 1/5
w=ws("100"); assert F(B(w),Dl(w))==F(1,5)
x=F(1,5)
for b in w:
    assert (x.numerator%2)==b; x= x/2 if b==0 else (3*x+1)/2
assert x==F(1,5)
w5,y5=word(5,3); assert w5==ws("100") and y5!=5
print("words ok")
# F(s)
import math
Fs=lambda s:3**(s-1)/(2**s-1)
al=math.log2(3); ss=math.log2(al/(al-1))
print("F(1),F(2)",Fs(1),Fs(2),"s*",ss,Fs(ss))
assert F(3**0,2**1-1)==1 and F(3,3)==1

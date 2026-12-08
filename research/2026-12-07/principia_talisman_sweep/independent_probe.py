from fractions import Fraction as F
from math import lcm,isqrt

def prime(p):return p>1 and all(p%d for d in range(2,isqrt(p)+1))
U=F(0); H=1; xs={}; cs={}
for n in range(1,134):
    r=F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
    U=16*U+r; H=lcm(H,3,2*n-1)
    x=U%1; v=F((x*H).__floor__(),H)
    assert 0<=x-v<F(1,H)
    xs[n]=x;cs[n]=v

def Fm(x,m):
    if m==1:return F(1)
    x=x%1;d=min(x,1-x)
    return m*max(F(0),1-m*d)
def Kq(x,q):return Fm(x,16*q)-Fm(16*x,q)
def display(x):return int(x*10**9)
expected={(31,1):(436693097,515694849,-79001751,436693097),
(31,16):(7248756251,7827360542,-578604290,7248756251),
(31,256):(123477485886,123573118126,-95632239,123477485886),
(67,1):(151507206,207629332,-56122125,151507206),
(67,16):(3663707173,3754041054,-90333880,3663707173),
(67,256):(58053703798,58020293617,33410180,58053703798)}
checks=pairs=0
for B in (31,67):
    blocks={};j=0;k=0
    while (k+1)**5<=B:k+=1
    for n in range(B,2*B):
        if n>B and prime(2*n-1):j+=1
        blocks[n]=j
    for q in (1,16,256):
        vals=[]
        for arr in (xs,cs):
            total=near=F(0)
            for n in range(B,2*B):
                for m in range(B,2*B):
                    z=Kq(arr[n]-arr[m],q);total+=z;pairs+=1
                    if abs(blocks[n]-blocks[m])<=k:near+=z
            assert total>=0
            vals.append((total/B**2,near/B**2,(total-near)/B**2))
        observed=tuple(display(v) for v in (*vals[1],vals[0][0]))
        assert observed==expected[B,q],(B,q,observed)
        checks+=len(observed)
        print(B,q,*observed)
print('PASS',pairs,'exact ordered pair evaluations;',checks,'cross-runtime displayed-value comparisons')

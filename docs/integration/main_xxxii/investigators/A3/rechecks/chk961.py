import math
def mul(x,y,m): a,b=x;c,d=y; return ((a*c+17*b*d)%m,(a*d+b*c)%m)
def pw(x,e,m):
    r=(1,0)
    while e:
        if e&1:r=mul(r,x,m)
        x=mul(x,x,m);e>>=1
    return r
lam=(4,1)
assert pw(lam,4,10**12)==(2177,528) and pw(lam,8,10**12)==(9478657,2298912)
for a in range(1,8):
    q=3**a
    # order of lam mod q
    o=next(j for j in range(1,8*3**a+1) if pw(lam,j,q)==(1,0)); assert o==8*3**(a-1),(a,o)
    eta=pw(lam,8,q); oe=next(j for j in range(1,3**a+1) if pw(eta,j,q)==(1,0)); assert oe==3**(a-1)
    o16=next(j for j in range(1,3**a+1) if pow(16,j,q)==1); assert o16==oe
    # G_a size: z=1 mod3 (i.e. z congruent 1 mod 3 as element of O/3), norm 1
    G=[(x,y) for x in range(q) for y in range(q) if x%3==1 and y%3==0 and (x*x-17*y*y)%q==1]
    assert len(G)==3**(a-1)
# binary: sqrt(17) in Z2, s=1 mod 8
B=40; s=1
for k in range(3,B+3):
    if (s*s-17)%2**(k+2)!=0: s+=2**k
assert (s*s-17)%2**(B+2)==0 and s%8==1
l2=4+s
def v2(x):
    c=0
    while x%2==0:x//=2;c+=1
    return c
M=2**(B+2)
for j in range(1,60): assert v2((pow(l2,j,M)-1)%M)==2+v2(j) if 2+v2(j)<B else True
# AQ-03 numeric diagnostic (float, not certificate)
g=1.0;Einf=4-math.sqrt(17); r=(math.sqrt(17)-1)/4
for Mm in [3,9,27,81]:
    lo,hi=-10.0,-1e-15
    f=lambda E: g/Mm*sum(1/(4-4*math.cos(2*math.pi*l/Mm)-E) for l in range(Mm))-1
    for _ in range(200):
        mid=(lo+hi)/2
        if f(mid)>0: hi=mid
        else: lo=mid
    EM=(lo+hi)/2; print(Mm,EM,Einf-EM,2*g*r**Mm/(1-r**Mm))
print('ok')

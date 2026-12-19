from fractions import Fraction as F
def v(p,n):
    k=0
    while n%p==0: n//=p;k+=1
    return k
def C(x):
    y=3*x+1
    while y%2==0:y//=2
    return y
# CP-05 reduction
assert pow(2,6,9)==1 and all(pow(2,k,9)!=1 for k in range(1,6))
for n in range(1,3000):
    if n%3==0: continue
    k=next(k for k in range(1,7) if (2**k*n)%9==1)
    m=(2**k*n-1)//3
    assert (2**k*n-1)%3==0 and m%2==1 and m%3==0 and m>0
    x=3*m+1
    for _ in range(k): assert x%2==0; x//=2
    assert x==n
# FO: G(x)=4x+1, C(G(x))=C(x), v3(G^r-G^s)=v3(r-s)
for x in range(1,2000,2):
    assert C(4*x+1)==C(x)
    g=[x]
    for _ in range(30): g.append(4*g[-1]+1)
    for r in range(30):
        for s in range(r):
            assert v(3,g[r]-g[s])==v(3,r-s), (x,r,s)
    r=[i for i in range(9) if g[i]%9==5]
    assert len(r)==1
    z=(2*g[r[0]]-1)//3
    assert z%12==3 and C(C(z))==C(x)
print("CP05 FO ok")
# record seeds
def tau(n):
    t=0
    while n!=1: n=C(n);t+=1
    return t
for K in [2,4,6,8]:
    e=3**(K-1); assert (2**e+1)%3**K==0
    q=(2**e+1)//3**K; n=2**K*q-1
    assert q%2==1 and q%3==1 and n%12==3
    assert tau(n)==K,(K,tau(n))
print("records ok")
# fixed budget defeat
for R in range(1,5):
    for H in range(1,5):
        K=R+1;M=3**(K+H)
        e=next(i for i in range(1,2*M//3+1,2) if (pow(2,i,M)+1)*2**K%M==3**K%M)
        q=(2**e+1)//3**K; n=2**K*q-1
        assert n%12==3 and n%3**H==0
print("budget ok")

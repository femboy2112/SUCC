def T(x): return x//2 if x%2==0 else (3*x+1)//2
def Tn(x,n):
    for _ in range(n): x=T(x)
    return x
def v2(n):
    k=0
    while n%2==0: n//=2;k+=1
    return k
def C(x):
    y=3*x+1
    while y%2==0:y//=2
    return y
def Bblk(n):
    r=v2(n+1); q=(n+1)>>r; s=v2(3**r*q-1); return r,q,s,(3**r*q-1)>>s
# RN-03 block equals C^r
for n in range(1,20001,2):
    r,q,s,m=Bblk(n); x=n
    for _ in range(r): x=C(x)
    assert x==m
    assert Tn(n,r+s)==m
assert Bblk(31)[3]==121 and Bblk(63)==(6,1,3,91) and Bblk(11)==(2,3,1,13) and Bblk(7)==(3,1,1,13)
# RN-70 transport
cnt=0
for u in range(1,200000):
    if u==4: continue
    if u%2==0: r=v2(u-4); k=(u-4)>>r; t=Tn(4,r); e=(r-1)//2
    else: r=v2(3*u-1); k=(3*u-1)>>r; t=Tn(1,0); 
    if u%2==1:
        # reference 1/3: T(1/3)=1 then cycle 1->2->1
        t= 1 if r%2==1 else 2; e=r//2
    else:
        t=Tn(4,r)
    assert Tn(u,r)==t+3**e*k,(u,r)
    if r>=7: assert Tn(u,r)<u
    if u%2==0 and r>=2: assert Tn(u,r)<u
assert v2(3*107-1)==6 and Tn(107,6)==137
print("RN-70 ok")
# 27/31 -> 2308
for n,j in [(27,46),(31,43)]:
    u=Tn(n,j); assert u==2308 and v2(u-4)==8 and Tn(u,8)==244,(n,u)
# gate (6) sufficiency check over a range
viol=0
for n in range(3,3000):
    u=n
    for j in range(400):
        if u==4: break
        r=v2(u-4) if u%2==0 else v2(3*u-1)
        if r>=2 and (n-2)**2*4**r>9*u*u*3**r:
            assert Tn(u,r)<n,(n,j)
        u=T(u)
print("gate6 ok")
# RN-06 Mersenne
for r in range(3,40,2):
    n=2**r-1; assert Bblk(n)[2]==1 and Bblk(n)[3]>n
# q=1 even r: s=2+v2(r)
for r in range(2,40,2): assert Bblk(2**r-1)[2]==2+v2(r)
print("RN-03/06 ok")

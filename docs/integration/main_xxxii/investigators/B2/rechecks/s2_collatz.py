# B2: Collatz A.1 / SX-01 closed form / CP-05 / FO-01 / DE-03 record family. Exact integers.
import sys
def T(n): return n//2 if n%2==0 else (3*n+1)//2
def v2(x):
    c=0
    while x%2==0: x//=2; c+=1
    return c
def v3(x):
    c=0
    while x%3==0: x//=3; c+=1
    return c
out={}
# SX-01 closed form
bad=0
for u in range(5,20001):
    if u==4: continue
    if u%2==0:
        r=v2(u-4); k=(u-4)>>r; t=2 if r%2 else 1; pred=t+3**((r-1)//2)*k
    else:
        r=v2(3*u-1); k=(3*u-1)>>r; t=1 if r%2 else 2; pred=t+3**(r//2)*k
    x=u
    for _ in range(r): x=T(x)
    if x!=pred: bad+=1
out['SX01_closed_form_mismatches_u5..20000']=bad
# A.1 <=> Collatz: every T-orbit from n>2 that reaches 1 passes through 4 (first entry to {1,2} is 4->2)
N=int(sys.argv[1]) if len(sys.argv)>1 else 200000
miss=0
for n in range(3,N+1):
    x=n; hit4=False
    while x>2:
        if x==4: hit4=True
        x=T(x)
    if not hit4: miss+=1
out['orbits_n3..%d_reaching_{1,2}_without_4'%N]=miss
# SX descent where SX fires (sanity: T^(j+r)(n) < n) on small sample of first firing
# CP-05: for 3∤n, exists 1<=k<=6, 2^k n ≡1 mod 9, m=(2^k n -1)/3 positive odd multiple of 3, and T-path m -> n
okcp=True
for n in range(1,30000):
    if n%3==0: continue
    ks=[k for k in range(1,7) if (2**k*n)%9==1]
    if len(ks)!=1: okcp=False; continue
    k=ks[0]; m=(2**k*n-1)//3
    if not (m>0 and m%2==1 and m%3==0): okcp=False
    # ordinary map: 3m+1 = 2^k n, then k halvings
    if 3*m+1!=2**k*n: okcp=False
out['CP05_reduction_n<30000']=okcp
# FO-01: G(x)=4x+1, C(G(x))=C(x) for odd x; v3(G^r(x)-G^s(x))=v3(r-s); z=(2G^r(x)-1)/3 in L, C^2(z)=C(x)
def C(x):
    y=3*x+1
    while y%2==0: y//=2
    return y
okfo=True
for x in range(1,4000,2):
    if C(4*x+1)!=C(x): okfo=False
    Gs=[x]
    for r in range(1,12): Gs.append(4*Gs[-1]+1)
    for r in range(12):
        for s in range(r):
            if v3(Gs[r]-Gs[s])!=v3(r-s): okfo=False
    rs=[r for r in range(9) if Gs[r]%9==5]
    if len(rs)!=1: okfo=False; continue
    z=(2*Gs[rs[0]]-1)//3
    if not ((2*Gs[rs[0]]-1)%3==0 and z%12==3 and C(C(z))==C(x)): okfo=False
out['FO01_G_identity_v3_lane_x<4000']=okfo
# DE-03 record family: K even, e=3^(K-1), q=(2^e+1)/3^K, n=2^K q -1; q odd, q≡1 mod3, n in L, tau(n)=K
def tau(n):
    t=0
    while n!=1: n=C(n); t+=1
    return t
okde=[]
for K in [2,4]:
    e=3**(K-1); num=2**e+1
    assert num%3**K==0
    q=num//3**K; n=2**K*q-1
    okde.append((K,q%2==1,q%3==1,n%12==3,tau(n)==K))
out['DE03_family(K,q odd,q=1mod3,n in L,tau=K)']=okde
for k,v in out.items(): print(k,v)

def mul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]+=x*y
    return r
def cheb(n):
    T=[[1],[0,1]]
    for k in range(2,n+1):
        a=[0]+[2*c for c in T[-1]]; b=T[-2]+[0]*(len(a)-len(T[-2]))
        T.append([x-y for x,y in zip(a,b)])
    return T
def chebU(n):
    U=[[1],[0,2]]
    for k in range(2,n+1):
        a=[0]+[2*c for c in U[-1]]; b=U[-2]+[0]*(len(a)-len(U[-2]))
        U.append([x-y for x,y in zip(a,b)])
    return U
def ev(p,x): return sum(c*x**i for i,c in enumerate(p))
def der1(p): return sum(i*c for i,c in enumerate(p))
for n in range(1,6):
    Tn=cheb(2**n); Un=chebU(2**n)
    P=[1]
    for j in range(n): P=mul(P,Tn[2**j])
    assert [2**n*c for c in P]==Un[2**n-1]+[0]*(len(P)-len(Un[2**n-1])) or [2**n*c for c in P][:len(Un[2**n-1])]==Un[2**n-1]
    assert ev(P,1)==1 and der1(P)==(4**n-1)//3
    G=[1]
    for j in range(n):
        for _ in range(3**(n-1-j)): G=mul(G,Tn[2**j])
    while G[-1]==0: G.pop()
    assert len(G)-1==3**n-2**n and ev(G,1)==1 and der1(G)==4**n-3**n
print("GA-31/32 Chebyshev ok")

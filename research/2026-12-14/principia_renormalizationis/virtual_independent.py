"""Independent exact Fraction oracle; standard library only."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json, hashlib


def B(n, a=3):
    r = s = 0
    while n % 2:
        n = (a*n+1)//2
        r += 1
    while n % 2 == 0:
        n //= 2
        s += 1
    return n, r, s


def capacity(edges, x, y):
    # Solve boundary Laplacian by dense rational Gaussian elimination,
    # independently of the JS star-mesh/Kron implementation.
    seen = {x, y}
    while True:
        new = seen | {v for a,b,w in edges if w and (a in seen or b in seen) for v in (a,b)}
        if new == seen: break
        seen = new
    inner = sorted(seen-{x,y}); ix = {v:i for i,v in enumerate(inner)}
    m = len(inner); A = [[F(0) for _ in range(m+1)] for _ in inner]
    for a,b,w in edges:
        if a == b or a not in seen or not w: continue
        for v,u in ((a,b),(b,a)):
            if v not in ix: continue
            i = ix[v]; A[i][i] += w
            if u in ix: A[i][ix[u]] -= w
            elif u == x: A[i][-1] += w
    for j in range(m):
        pivot = A[j][j]; assert pivot > 0
        A[j] = [v/pivot for v in A[j]]
        for i in range(m):
            if i == j: continue
            k = A[i][j]
            if k: A[i] = [u-k*v for u,v in zip(A[i],A[j])]
    f = {x:F(1),y:F(0)} | {v:A[i][-1] for v,i in ix.items()}
    E = sum(w*(f.get(a,F(0))-f.get(b,F(0)))**2 for a,b,w in edges)
    return E


def run():
    split=0; products=0
    for a,b in [(F(7,19),F(11,23)),(F(1,96),F(5,537)),(F(19,3),F(1,8))]:
        for m in (5,7,10,15):
            for n in (2,4,9):
                full = sum((1/(i+a)-1/(i+b))**2 for i in range(m*n))
                bank = sum((1/(F(j+a,m)+i)-1/(F(j+b,m)+i))**2/F(m*m) for j in range(m) for i in range(n))
                assert full == bank; split += 1
                # Exact finite products without special function evaluations.
                p = F(1); q = F(1)
                for i in range(m*n): p *= (i+b)/(i+a)
                for j in range(m):
                    for i in range(n): q *= (i+F(j+b,m))/(i+F(j+a,m))
                assert p == q; products += 1
    cases=0; connected=0; disconnected=0
    for N in (6,10,14,18,22,26,30,34):
        edges=[(n,B(n)[0],F(1,factorial(n)**2)) for n in range(1,N+1,2)]
        M=max([N]+[y for _,y,_ in edges])+1
        tail=[(n%M,B(n)[0]%M,F(1,factorial(n)**2)) for n in range(N+1,N+7) if n%2]
        epsilon=F(2,factorial(N+1)**2)/(1-F(1,(N+2)**2))
        floor=F(1,sum(factorial(i)**2 for i in range(1,N+1)))
        for x in range(3,N+1,2):
            z=x
            while z!=1 and z<=N:
                z=B(z)[0]
            yes=z==1
            a=capacity(edges,x,1); b=capacity(edges+tail,x,1)
            assert (a>=floor)==yes and (b>epsilon)==yes
            assert a<=b<=a+epsilon
            cases+=1; connected+=yes; disconnected+=not yes
    paths={}
    for x in (27,31,1407,2151):
        p=[x]
        while p[-1]!=1:
            p.append(B(p[-1])[0]);assert len(p)<10000
        paths[str(x)]=[max(p[:-1]),len(p)-1]
    return dict(ray_splits=split,product_splits=products,capacity_cases=cases,connected=connected,disconnected=disconnected,paths=paths)

if __name__=='__main__':
    data=Path(__file__).read_bytes()
    print(json.dumps(dict(blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest(),**run()),indent=2))

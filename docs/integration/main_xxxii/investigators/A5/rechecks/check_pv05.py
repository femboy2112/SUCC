# Independent float recheck of PV-05 Gram (digamma formula AND direct quadrature of trigamma integral) and d_N^2 for small N
import math, json, sys
from math import gcd, log, pi
EG=0.5772156649015329
def digamma(x):
    r=0.0
    while x<20: r-=1/x; x+=1
    x2=1/(x*x)
    return r+math.log(x)-0.5/x-x2*(1/12-x2*(1/120-x2*(1/252-x2*(1/240-x2/132))))
def trigamma(x):
    r=0.0
    while x<20: r+=1/(x*x); x+=1
    x2=1/(x*x)
    return r+1/x+0.5*x2+(1/x**3)*(1/6-x2*(1/30-x2*(1/42-x2/30)))
def G_formula(m,n):
    L=m*n//gcd(m,n);h=L//m;k=L//n
    s=(h+k)*log(2*pi)/2-EG+(k*log(h)+h*log(k))/2
    s+=sum(((k*i)%h)/h*digamma(i/h) for i in range(1,h))
    s+=sum(((h*j)%k)/k*digamma(j/k) for j in range(1,k))
    return s/L
def G_quad(m,n,M=200000):
    L=m*n//gcd(m,n);h=L//m;k=L//n
    # integrate {hu}{ku} psi1(u) on (0,1) with breakpoints; midpoint rule on fine grid
    tot=0.0
    for i in range(M):
        u=(i+0.5)/M
        tot+=((h*u)%1)*((k*u)%1)*trigamma(u)
    return tot/M/L
out={}
for (m,n) in [(1,1),(1,2),(2,3),(4,6),(3,5),(2,2)]:
    out[f"{m},{n}"]=(G_formula(m,n),G_quad(m,n))
def dN(N):
    G=[[G_formula(i,j) for j in range(1,N+1)] for i in range(1,N+1)]
    b=[(log(n)+1-EG)/n for n in range(1,N+1)]
    # solve G x=b by Gaussian elimination
    A=[row[:]+[b[i]] for i,row in enumerate(G)]
    for c in range(N):
        p=max(range(c,N),key=lambda r:abs(A[r][c])); A[c],A[p]=A[p],A[c]
        for r in range(N):
            if r!=c:
                f=A[r][c]/A[c][c]
                for k in range(c,N+1): A[r][k]-=f*A[c][k]
    x=[A[i][N]/A[i][i] for i in range(N)]
    return 1-sum(bi*xi for bi,xi in zip(b,x))
cert=json.load(open(sys.argv[1]))['distances']
out['dN']={N:(dN(N),cert[N-1]['d_squared_lower']) for N in (1,2,3,5,10,20)}
print(json.dumps(out,indent=1))

from fractions import Fraction as F
def charpoly(M):
    n=len(M); M=[[F(x) for x in r] for r in M]
    # Faddeev-LeVerrier: returns coeffs c[0..n] of det(xI-M)= sum c_k x^(n-k)
    I=[[F(int(i==j)) for j in range(n)] for i in range(n)]
    c=[F(1)]; Mk=[[F(0)]*n for _ in range(n)]
    for k in range(1,n+1):
        AM=[[sum(M[i][t]*Mk[t][j] for t in range(n)) for j in range(n)] for i in range(n)]
        Mk=[[AM[i][j]+c[-1]*I[i][j] for j in range(n)] for i in range(n)]
        AM=[[sum(M[i][t]*Mk[t][j] for t in range(n)) for j in range(n)] for i in range(n)]
        ck=-sum(AM[i][i] for i in range(n))/k
        c.append(ck)
    return c
def inertia(M):
    c=charpoly(M); n=len(M)
    # p(x)=sum c[k] x^(n-k); zero mult = number of trailing zeros
    z=0
    while z<n and c[n-z]==0: z+=1
    coeffs=c[:n+1-z]  # leading-> constant
    def sc(seq):
        s=[x for x in seq if x!=0]; return sum(1 for a,b in zip(s,s[1:]) if (a>0)!=(b>0))
    pos=sc(coeffs)
    m=len(coeffs)-1
    neg=sc([coeffs[k]*(-1)**(m-k) for k in range(len(coeffs))])
    return (pos,neg,z)
def det(M):
    M=[[F(x) for x in r] for r in M]; n=len(M); d=F(1)
    for i in range(n):
        p=next((r for r in range(i,n) if M[r][i]!=0),None)
        if p is None: return F(0)
        if p!=i: M[i],M[p]=M[p],M[i]; d=-d
        d*=M[i][i]
        for r in range(i+1,n):
            f=M[r][i]/M[i][i]
            for k in range(i,n): M[r][k]-=f*M[i][k]
    return d
def matmul(A,B): return [[sum(A[i][t]*B[t][j] for t in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def T(A): return [list(r) for r in zip(*A)]

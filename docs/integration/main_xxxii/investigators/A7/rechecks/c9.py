import random, cmath
random.seed(5)
def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def ad(A): return [[A[j][i].conjugate() for j in range(len(A))] for i in range(len(A[0]))]
def gs(M):
    n=len(M); cols=[[M[i][j] for i in range(n)] for j in range(n)]; Q=[]
    for c in cols:
        for q in Q:
            p=sum(q[i].conjugate()*c[i] for i in range(n)); c=[c[i]-p*q[i] for i in range(n)]
        nr=sum(abs(x)**2 for x in c)**0.5; Q.append([x/nr for x in c])
    return [[Q[j][i] for j in range(n)] for i in range(n)]
for (v,r) in [(1,3),(2,3),(1,4)]:
    n=v+r
    U=gs([[complex(random.gauss(0,1),random.gauss(0,1)) for _ in range(n)] for _ in range(n)])
    A=[row[:v] for row in U[:v]]; B=[row[v:] for row in U[:v]]; C=[row[:v] for row in U[v:]]; D=[row[v:] for row in U[v:]]
    S=[[0j]*v for _ in range(v)]; mom=0; Dj=[[1+0j if i==j else 0j for j in range(r)] for i in range(r)]
    for j in range(400):
        K=mm(mm(B,Dj),C); KK=mm(ad(K),K)
        S=[[S[a][b]+KK[a][b] for b in range(v)] for a in range(v)]
        mom+=(j+1)*sum(abs(x)**2 for row in K for x in row)
        Dj=mm(Dj,D)
    I_AA=[[(1 if a==b else 0)-mm(ad(A),A)[a][b] for b in range(v)] for a in range(v)]
    err=max(abs(S[a][b]-I_AA[a][b]) for a in range(v) for b in range(v))
    print(v,r,"sumrule err",round(err,12),"moment",round(mom,9))

# B2: PA-05 Schur/range criterion and reflected-pair control. Exact Fractions.
from fractions import Fraction as F
import itertools, random
# reflected pair: a*delta=log2 -> cosh=5/4
ch=(F(2)+F(1,2))/2
K=[[F(2),2*ch],[2*ch,F(2)]]
det=K[0][0]*K[1][1]-K[0][1]**2
tr=K[0][0]+K[1][1]
# eigenvalues 2±5/2
print('offdiag',K[0][1],'det',det,'eigs',(tr/2+K[0][1],tr/2-K[0][1]),'innovation',K[1][1]-K[0][1]**2/K[0][0])
# range condition necessary: K1=[0], b=1, c=0 -> Delta=0 via pseudoinverse but [[0,1],[1,0]] indefinite
print('range-violation control: Delta=0 yet det', 0*0-1*1)
# random check: for PSD-by-construction Gram matrices, incremental (range & Delta>=0) agrees with PSD; for random symmetric too
def is_psd_bruteforce(M):
    # all principal minors >=0 (exact criterion for PSD)
    n=len(M)
    for k in range(1,n+1):
        for S in itertools.combinations(range(n),k):
            sub=[[M[i][j] for j in S] for i in S]
            if detf(sub)<0: return False
    return True
def detf(M):
    M=[r[:] for r in M]; n=len(M); d=F(1)
    for i in range(n):
        p=next((r for r in range(i,n) if M[r][i]!=0),None)
        if p is None: return F(0)
        if p!=i: M[i],M[p]=M[p],M[i]; d=-d
        d*=M[i][i]
        for r in range(i+1,n):
            f=M[r][i]/M[i][i]
            for c in range(i,n): M[r][c]-=f*M[i][c]
    return d
def schur_incremental(M):
    # incremental test with exact pseudo-inverse via solving K y = b on range
    n=len(M)
    if M[0][0]<0: return False
    for m in range(1,n):
        Km=[row[:m] for row in M[:m]]; bvec=[M[i][m] for i in range(m)]; c=M[m][m]
        y=solve_range(Km,bvec)
        if y is None: return False
        if c-sum(bvec[i]*y[i] for i in range(m))<0: return False
    return True
def solve_range(A,bv):
    # find any y with A y = b (A symmetric); return None if inconsistent. b* y equals b* A^+ b for any solution.
    n=len(A); M=[A[i][:]+[bv[i]] for i in range(n)]; piv=[]; r=0
    for c in range(n):
        p=next((i for i in range(r,n) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(n):
            if i!=r and M[i][c]!=0:
                f=M[i][c]/M[r][c]; M[i]=[M[i][j]-f*M[r][j] for j in range(n+1)]
        piv.append((r,c)); r+=1
    for i in range(r,n):
        if M[i][n]!=0: return None
    y=[F(0)]*n
    for (i,c) in piv: y[c]=M[i][n]/M[i][c]
    return y
random.seed(2); agree=0; tot=0
for trial in range(400):
    n=random.randint(1,4)
    if trial%2==0:
        V=[[F(random.randint(-2,2)) for _ in range(random.randint(1,3))] for _ in range(n)]
        M=[[sum(a*b for a,b in zip(V[i],V[j])) for j in range(n)] for i in range(n)]
    else:
        M=[[F(0)]*n for _ in range(n)]
        for i in range(n):
            for j in range(i,n): M[i][j]=M[j][i]=F(random.randint(-2,3))
    tot+=1; agree+= (is_psd_bruteforce(M)==schur_incremental(M))
print('incremental Schur+range test agrees with principal-minor PSD test:',agree,'/',tot)

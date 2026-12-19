import math
EG=0.5772156649015329
c0=-EG-math.pi/2-3*math.log(2)-math.log(math.pi)
def build(N,K,m):
    tau=math.log(2)/m; w2=math.log(2)/math.sqrt(2)
    a=[2*n+0.5 for n in range(K)]
    beta=c0+sum(2/x for x in a)
    q=[]
    for r in range(N):
        g=0.0
        for x in a:
            z=x*tau
            if r==0: g+=2*(z-1+math.exp(-z))/(x*x*tau)
            else: g+=math.exp(-(r-1)*z)*(1-math.exp(-z))**2/(x*x*tau)
        pole=2*tau*(math.sinh(tau/4)/(tau/4))**2*math.cosh(r*tau/2)
        v=-g+pole+(beta if r==0 else 0)-(w2 if r==m else 0)
        q.append(v)
    return q
def chol_ok(Mfun,n,shift):
    L=[[0.0]*n for _ in range(n)]; mind=1e9
    for i in range(n):
        for j in range(i+1):
            s=Mfun(i,j)-(shift if i==j else 0)-sum(L[i][k]*L[j][k] for k in range(j))
            if i==j:
                if s<=0: return False,i,s
                L[i][i]=math.sqrt(s); mind=min(mind,s)
            else: L[i][j]=s/L[j][j]
    return True,mind,None
q=build(520,64,512)
print('CV-06 R* N=520: chol(PQP-0.00044I)',chol_ok(lambda i,j:q[abs(i-j)],520,0.00044)[:2])
print('   and with shift 0.00046 (should fail-ish if g~0.000445):',chol_ok(lambda i,j:q[abs(i-j)],520,0.00046)[:2])
lo,hi=0.0,1.0
for _ in range(30):
    mid=(lo+hi)/2
    if chol_ok(lambda i,j:q[abs(i-j)],520,mid)[0]: lo=mid
    else: hi=mid
print('lambda_min(PQ_KP) approx',lo)

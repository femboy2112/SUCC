import math, cmath, sys
EG=0.5772156649015329
def digamma(z):
    s=0
    while abs(z)<30: s-=1/z; z+=1
    zi=1/z; z2=zi*zi
    return s+cmath.log(z)-zi/2-z2*(1/12-z2*(1/120-z2*(1/252-z2*(1/240-z2/132))))
gam=lambda t:(digamma(0.25+0.5j*t)).real-math.log(math.pi)
print('c0 check',gam(0),-EG-math.pi/2-3*math.log(2)-math.log(math.pi))
def chol_min(M):
    n=len(M); L=[[0.0]*n for _ in range(n)]
    for i in range(n):
        Li=L[i]
        for j in range(i+1):
            Lj=L[j]; s=M[i][j]-sum(Li[k]*Lj[k] for k in range(j))
            if i==j:
                if s<=0: return False
                Li[i]=math.sqrt(s)
            else: Li[j]=s/Lj[j]
    return True
def run(L,P,alpha,N,marks,eta=1e-11,eps=1e-9):
    R=L/2; a=0.5
    W=sum(w for _,w in marks)
    t=lambda n:2*math.pi*n/P
    Dn=[gam(t(n))-2*sum(w*math.cos(t(n)*ell) for ell,w in marks) for n in range(N)]
    print('gamma(t_N)-2W',gam(t(N))-2*W)
    defi=[(n,alpha-Dn[n]) for n in range(N) if alpha-Dn[n]>0]
    print('positive-deficit n count',len(defi), 'max n',defi[-1][0])
    A=alpha-eta-eps; cP=1/(1-math.exp(-P/2))
    B=lambda n:(1/math.sqrt(P)) if n==0 else math.sqrt(2/P)
    F=lambda x:R if x==0 else math.sin(x*R)/x
    sh,ch=math.sinh(a*R),math.cosh(a*R)
    u2=2*(math.sinh(R)+R); v2=2*(math.sinh(R)-R)
    # even
    E=[n for n,d in defi]; dd=[d for n,d in defi]
    ze=[2*math.sqrt(2)*B(n)*(a*sh*math.cos(t(n)*R)+t(n)*ch*math.sin(t(n)*R))/(a*a+t(n)**2) for n in E]
    k=cP/(A+cP*u2)
    Se=[[ (1.0 if i==j else 0.0) - (1/A)*math.sqrt(dd[i]*dd[j])*(B(E[i])*B(E[j])*(F(t(E[i])-t(E[j]))+F(t(E[i])+t(E[j])))-k*ze[i]*ze[j]) for j in range(len(E))] for i in range(len(E))]
    # odd: sines n>=1 plus v with weight cP
    O=[(n,d) for n,d in defi if n>=1]
    zo=[2*math.sqrt(2)*B(n)*(a*ch*math.sin(t(n)*R)-t(n)*sh*math.cos(t(n)*R))/(a*a+t(n)**2) for n,_ in O]
    m=len(O)
    G=[[B(O[i][0])*B(O[j][0])*(F(t(O[i][0])-t(O[j][0]))-F(t(O[i][0])+t(O[j][0]))) for j in range(m)]+[zo[i]] for i in range(m)]
    G.append(zo+[v2])
    w=[d for _,d in O]+[cP]
    So=[[ (1.0 if i==j else 0.0)-(1/A)*math.sqrt(w[i]*w[j])*G[i][j] for j in range(m+1)] for i in range(m+1)]
    for name,S in (('even',Se),('odd',So)):
        lo,hi=-1.0,1.0
        for _ in range(26):
            mid=(lo+hi)/2
            Ms=[[S[i][j]-(mid if i==j else 0) for j in range(len(S))] for i in range(len(S))]
            if chol_min(Ms): lo=mid
            else: hi=mid
        print(name,'dim',len(S),'lambda_min(S)~',lo)
if __name__=='__main__':
    l2,l3=math.log(2),math.log(3)
    run(1.11,12,3,2500,[(l2,l2/math.sqrt(2)),(l3,l3/math.sqrt(3))])

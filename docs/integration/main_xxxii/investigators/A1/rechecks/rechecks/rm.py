import math, sys, itertools
sys.path.insert(0,'/home/claude/scratch/A1/rechecks')
from am5 import gam, chol_min
from fractions import Fraction as Fr
def sym_min(S,lo=-1e-3,hi=1e-3,it=34):
    for _ in range(it):
        mid=(lo+hi)/2
        if chol_min([[S[i][j]-(mid if i==j else 0) for j in range(len(S))] for i in range(len(S))]): lo=mid
        else: hi=mid
    return lo
def inv(M):
    n=len(M); A=[r[:]+[1.0 if i==j else 0.0 for j in range(n)] for i,r in enumerate(M)]
    for i in range(n):
        p=A[i][i]
        A[i]=[x/p for x in A[i]]
        for k in range(n):
            if k!=i:
                f=A[k][i]; A[k]=[a-f*b for a,b in zip(A[k],A[i])]
    return [r[n:] for r in A]
def run(L,P,alpha,N,marks,J,eps,eta_odd):
    R=L/2; W=sum(w for _,w in marks); t=lambda n:2*math.pi*n/P
    Dn=[gam(t(n))-2*sum(w*math.cos(t(n)*l) for l,w in marks) for n in range(N)]
    print('gamma(t_N)-2W',gam(t(N))-2*W)
    defi=[(n,alpha-Dn[n]) for n in range(N) if alpha-Dn[n]>0]; print('deficit count',len(defi))
    B=lambda n:(1/math.sqrt(P)) if n==0 else math.sqrt(2/P)
    F=lambda x:R if x==0 else math.sin(x*R)/x
    H=lambda x:R if x==0 else math.sinh(x*R)/x
    aj=[2*j+0.5 for j in range(J)]
    cj=[1/(1-math.exp(-P/2))]+[math.exp(-a*P)/(1-math.exp(-a*P)) for a in aj[1:]]
    ze=lambda n,a:2*math.sqrt(2)*B(n)*(a*math.sinh(a*R)*math.cos(t(n)*R)+t(n)*math.cosh(a*R)*math.sin(t(n)*R))/(a*a+t(n)**2)
    zo=lambda n,a:2*math.sqrt(2)*B(n)*(a*math.cosh(a*R)*math.sin(t(n)*R)-t(n)*math.sinh(a*R)*math.cos(t(n)*R))/(a*a+t(n)**2)
    # even
    A=alpha-eps
    E=defi; m=len(E)
    Gpp=[[2*math.sqrt(cj[i]*cj[k])*(H(aj[i]+aj[k])+H(aj[i]-aj[k])) for k in range(J)] for i in range(J)]
    K=inv([[ (A if i==k else 0)+Gpp[i][k] for k in range(J)] for i in range(J)])
    Gmp=[[math.sqrt(E[i][1]*cj[k])*ze(E[i][0],aj[k]) for k in range(J)] for i in range(m)]
    GK=[[sum(Gmp[i][a]*K[a][b] for a in range(J)) for b in range(J)] for i in range(m)]
    Se=[[ (1.0 if i==j else 0.0)-(1/A)*(math.sqrt(E[i][1]*E[j][1])*B(E[i][0])*B(E[j][0])*(F(t(E[i][0])-t(E[j][0]))+F(t(E[i][0])+t(E[j][0])))
          -sum(GK[i][b]*Gmp[j][b] for b in range(J))) for j in range(m)] for i in range(m)]
    print('even dim',m,'lambda_min(S_e)~',sym_min(Se))
    # odd
    Ao=alpha-eta_odd-eps
    O=[(n,d) for n,d in defi if n>=1]; mo=len(O)
    vec=[('s',n,d) for n,d in O]+[('v',j,cj[j]) for j in range(J)]
    def g(x,y):
        if x[0]=='s' and y[0]=='s':
            return B(x[1])*B(y[1])*(F(t(x[1])-t(y[1]))-F(t(x[1])+t(y[1])))
        if x[0]=='s': return zo(x[1],aj[y[1]])
        if y[0]=='s': return zo(y[1],aj[x[1]])
        a,b=aj[x[1]],aj[y[1]]; return 2*(H(a+b)-H(a-b))
    So=[[ (1.0 if i==j else 0.0)-(1/Ao)*math.sqrt(vec[i][2]*vec[j][2])*g(vec[i],vec[j]) for j in range(len(vec))] for i in range(len(vec))]
    print('odd dim',len(vec),'lambda_min(S_o)~',sym_min(So))
if __name__=='__main__':
    l2,l3=math.log(2),math.log(3)
    run(1.39,6,3.25,3300,[(l2,l2/math.sqrt(2)),(l3,l3/math.sqrt(3)),(2*l2,l2/2)],4,1e-14,1e-16)
    # RM-03 traces
    edges={'2':[(0,6),(6,12),(2,8),(4,10)],'3':[(0,10),(12,2)],'4':[(0,12)]}
    V=[0,2,4,6,8,10,12]; idx={v:i for i,v in enumerate(V)}
    def tr5(mask,k=5):
        A=[[0]*7 for _ in range(7)]
        for typ in mask:
            for a,b in edges[typ]: A[idx[a]][idx[b]]=A[idx[b]][idx[a]]=1
        M=[r[:] for r in A]
        for _ in range(k-1): M=[[sum(M[i][x]*A[x][j] for x in range(7)) for j in range(7)] for i in range(7)]
        return sum(M[i][i] for i in range(7))
    masks=['','4','3','34','2','24','23','234']
    print('RM-03 unit fifth traces lexicographic (2,3,4 bits):',[tr5(m) for m in masks])
    print('incl-excl', sum((-1)**(3-len(m))*tr5(m) for m in masks), 'tr^3 full', tr5('234',3))
    # RM-06 Collatz
    def run_word(w,x):
        for b in w:
            if (x%2)!=int(b): return None
            x = x//2 if b=='0' else (3*x+1)//2
        return x
    def cw(w): return sum(2**j*3**sum(1 for i in range(j+1,len(w)) if w[i]=='1') for j in range(len(w)) if w[j]=='1')
    for w,x in [('01101101',6390),('01011101',18)]:
        print(w,'c=',cw(w),'end',run_word(w,x),'affine',Fr(3**w.count('1')*x+cw(w),2**len(w)))
    print('Delta c',cw('01101101')-cw('01011101'))
    print('residues', 6390%108,18%108, 6068%108,20%108, 638%108,746%108)

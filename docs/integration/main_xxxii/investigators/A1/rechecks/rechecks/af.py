import sys; sys.path.insert(0,'/home/claude/scratch/A1')
from lib import *
import itertools, random
out={}
# AF-04
q=16; S=[2, q+1-7]
B=[[2,10],[10,32]]; out['AF04_det']=det(B); out['AF04_N']=all(1+16**r-2**r-8**r==16**r+1-(2**r+8**r) for r in range(1,30))
# AF-05
out['AF05']=det([[2,10],[10,512]])
# elliptic F5 brute force y^2 = x^3+ax+b ... check claimed A_g relation
B=[[2,-2],[-2,10]]; A=[[0,-5],[1,-2]]
out['AF03_shift']= matmul(matmul(T(A),B),A)==[[5*x for x in r] for r in B]
# AF-03 inertia formula test: random reciprocal polys from root data (integer real roots + complex pairs) via power sums
def gram(q,roots,D):
    # roots as complex numbers with Fraction parts given as pairs (re,im)
    def pw(z,r):
        a,b=F(1),F(0)
        for _ in range(r): a,b=a*z[0]-b*z[1],a*z[1]+b*z[0]
        return a,b
    S=[sum(pw(z,r)[0] for z in roots) for r in range(D)]
    S[0]=F(D)
    for z in roots: pass
    return [[q**min(i,j)*S[abs(i-j)] for j in range(D)] for i in range(D)]
res=[]
# q=4: unit radius 2. case on-circle pair 2e^{i th} with rational coords: (2*3/5... ) use (6/5,8/5): modulus 2
on=[(F(6,5),F(8,5)),(F(6,5),F(-8,5))]
off=[(F(1),F(0)),(F(4),F(0))]  # 1*4=4 reciprocal real pair
fix=[(F(2),F(0))]  # real root sqrt q
cases={'on':(on,(2,0,0)),'off':(off,(1,1,0)),'on+off':(on+off,(3,1,0)),'on*2':(on+on,(2,0,2)),'fix2':(fix+fix,(1,0,1)),'off*2':(off+off,(1,1,2))}
for k,(r,exp) in cases.items():
    D=len(r); res.append((k,inertia(gram(4,r,D)),exp))
out['AF03']=res
# AF-04 quartet controls q=5
def gram_poly(q,coeffs,D):  # monic coeffs of X^D + c1 X^{D-1}+...; Newton sums
    e=coeffs; S=[F(D)]
    for k in range(1,D):
        s=-k*e[k-1]-sum(e[i-1]*S[k-i] for i in range(1,k))
        S.append(F(s))
    return [[q**min(i,j)*S[abs(i-j)] for j in range(D)] for i in range(D)]
def mul(p,q_):
    r=[0]*(len(p)+len(q_)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q_): r[i+j]+=a*b
    return r
p=mul([1,-1,5],[1,-1,5]); out['q5_direct']=inertia(gram_poly(5,p[1:],4))
p=mul([1,-5,5],[1,3,5]); out['q5_fake']=inertia(gram_poly(5,p[1:],4))
for k,v in out.items(): print(k,v)

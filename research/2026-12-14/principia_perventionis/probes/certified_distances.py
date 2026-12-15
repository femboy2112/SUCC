#!/usr/bin/env python3
"""Rational outward bounds for true Báez-Duarte distances N=1..200.
Float Cholesky ONLY proposes a coefficient vector; integer bounds verify it.
No zeta zero coordinates. DLMF 5.11.2/ii digamma remainder.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd,comb
import json,sys,hashlib
import numpy as np
from scipy.linalg import cholesky,solve_triangular
S=10**24
CS=10**15
OUT=10**17

def ceildiv(a,b):return -((-a)//b)
def bounds(x):
    x=F(x);return x.numerator*S//x.denominator,ceildiv(x.numerator*S,x.denominator)
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def scale(a,k,d=1):
    if k<0:return neg(scale(a,-k,d))
    return a[0]*k//d,ceildiv(a[1]*k,d)
def atanh_log(p,q):
    assert q<=p<=2*q
    a,b=p-q,p+q
    # 32 positive terms; exact rational term floors; remainder bounded geometrically.
    u,v=a,b;lo=0
    for j in range(32):
        lo+=(2*S*u)//((2*j+1)*v)
        u*=a*a;v*=b*b
    tail=ceildiv(2*S*u*b*b,65*v*(b*b-a*a))
    return lo,lo+32+tail
LOG2=atanh_log(2,1)
@lru_cache(None)
def logq(p,q=1):
    assert p>0 and q>0
    k=p.bit_length()-q.bit_length()
    if k>=0:q<<=k
    else:p<<=-k
    if p<q:p*=2;k-=1
    if p>=2*q:q*=2;k+=1
    return plus(atanh_log(p,q),scale(LOG2,k))
def arctan_bound(q):
    # alternating arctan series, next term encloses
    z=sum((F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(40)),F(0))
    term=F(1,81*q**81)
    return bounds(z)[0],bounds(z+term)[1]
PI=plus(scale(arctan_bound(5),16),scale(arctan_bound(239),-4))
LOG2PI=(logq(2*PI[0],S)[0],logq(2*PI[1],S)[1])
B=[F(1)]
for n in range(1,25):
    B.append(-sum((comb(n+1,k)*B[k] for k in range(n)),F(0))/(n+1))
@lru_cache(None)
def psi(p,q):
    g=gcd(p,q)
    if g!=1:return psi(p//g,q//g)
    z=F(p,q)+16
    ans=plus(logq(z.numerator,z.denominator),bounds(-1/(2*z)))
    for j in range(1,12):
        ans=plus(ans,bounds(-B[2*j]/(2*j*z**(2*j))))
    rem=bounds(abs(B[24]/(24*z**24)))[1]
    ans=ans[0]-rem,ans[1]+rem
    for k in range(16):ans=plus(ans,bounds(-F(q,p+k*q)))
    return ans
GAMMA=neg(psi(1,1))
@lru_cache(None)
def group(h,k):
    if h==1:return (0,0)
    lo=hi=0
    for i in range(1,h):
        r=(k*i)%h
        a,b=psi(i,h)
        lo+=r*a;hi+=r*b
    return lo//h,ceildiv(hi,h)
def gram(m,n):
    l=m*n//gcd(m,n);h=l//m;k=l//n
    z=plus(scale(LOG2PI,h+k,2),neg(GAMMA))
    z=plus(z,scale(logq(h),k,2));z=plus(z,scale(logq(k),h,2))
    z=plus(z,group(h,k));z=plus(z,group(k,h))
    return scale(z,1,l)
def target(n):
    return scale(plus(plus(logq(n),(S,S)),neg(GAMMA)),1,n)
def dot_int(c,lo,hi):
    a=b=0
    for x,l,h in zip(c,lo,hi):
        if x>=0:a+=x*l;b+=x*h
        else:a+=x*h;b+=x*l
    return a,b

def fstr(n,den):
    sign="-" if n<0 else "";n=abs(n)
    d=len(str(den))-1
    return sign+str(n//den)+'.'+str(n%den).zfill(d)
def run(N):
    lo=[[0]*N for _ in range(N)];hi=[[0]*N for _ in range(N)]
    for m in range(1,N+1):
        for n in range(1,m+1):
            a,b=gram(m,n);lo[m-1][n-1]=lo[n-1][m-1]=a;hi[m-1][n-1]=hi[n-1][m-1]=b
        if m%50==0:print("Gram",m,file=sys.stderr)
    bl,bh=zip(*(target(n) for n in range(1,N+1)))
    G=np.array([[(a+b)/(2*S) for a,b in zip(la,ha)] for la,ha in zip(lo,hi)])
    v=np.array([(a+b)/(2*S) for a,b in zip(bl,bh)])
    L=cholesky(G,lower=True)
    z=solve_triangular(L,v,lower=True)
    rows=[]
    for n in range(1,N+1):
        # Leading Cholesky prefix supplies numerical candidate only.
        u=solve_triangular(L[:n,:n].T,z[:n],lower=False)
        c=[int(round(float(x)*CS)) for x in u]
        rl=[];rh=[]
        for j in range(n):
            a,b=dot_int(c,lo[j][:n],hi[j][:n])
            rl.append(bl[j]*CS-b);rh.append(bh[j]*CS-a)
        # q=1-b^T c-c^T r. Scale numerator S*CS².
        b0,b1=dot_int(c,bl[:n],bh[:n]);r0,r1=dot_int(c,rl,rh)
        den=S*CS*CS
        qlo=den-b1*CS-r1
        qhi=den-b0*CS-r0
        # lambda_min(G_n)>=1/(16 n²(n+1)²) by jump inversion (proved in manuscript)
        repair=sum(max(abs(a),abs(b))**2 for a,b in zip(rl,rh))*16*n*n*(n+1)**2
        # repair denominator S² CS² = S*den
        lo_out=(qlo*S-repair)*OUT//(den*S)
        hi_out=ceildiv(qhi*OUT,den)
        assert lo_out>0 and hi_out-lo_out<=10000, (n,hi_out-lo_out)
        rows.append(dict(N=n,d_squared_lower=fstr(lo_out,OUT),d_squared_upper=fstr(hi_out,OUT),
          candidate_sha256=hashlib.sha256(','.join(map(str,c)).encode()).hexdigest(),certificate_max_residual_scaled=str(max(max(abs(a),abs(b)) for a,b in zip(rl,rh)))))
    return dict(status="rational enclosures verified",scale=S,coefficient_scale=CS,output_scale=OUT,
      gram_max_width_ticks=max(hi[j][k]-lo[j][k] for j in range(N) for k in range(N)),
      method="Integer outward log, Machin pi, positive-real digamma remainder; candidate float only; analytic coercivity and exact residual enclosure.",
      distances=rows)
if __name__=="__main__":
    print(json.dumps(run(int(sys.argv[1]) if len(sys.argv)>1 else 200),indent=2))

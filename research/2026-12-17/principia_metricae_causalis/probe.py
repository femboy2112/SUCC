"""Exact finite CM checks. No logarithm floats, no nontrivial-zero inputs."""
from fractions import Fraction as F
from itertools import product
from math import lcm, prod
import json

def plus(x,y):
    assert len(x)==len(y)
    return tuple(a+b for a,b in zip(x,y))

def mul(x,c):
    return tuple(c*a for a in x)

def sub(x,y):
    return plus(x,mul(y,-1))

def inner(x,y):
    assert len(x)==len(y)
    return sum(a*b for a,b in zip(x,y))/len(x)

def zero(K):
    return (F(0),)*K

def center(x):
    return sub(x,(sum(x)/len(x),)*len(x))

def lift(x,K):
    assert K%len(x)==0
    return x*(K//len(x))

def lower(x,K):
    assert len(x)%K==0
    return tuple(sum(x[r::K])/(len(x)//K) for r in range(K))

def D(x):
    return tuple(x[a]-x[a-1] for a in range(len(x)))

def Dt(x):
    return tuple(x[a]-x[(a+1)%len(x)] for a in range(len(x)))

def invD(e):
    assert sum(e)==0
    v=[F(0)]
    for t in e[1:]:v.append(v[-1]+t)
    return center(v)

def invDt(e):
    # direct solution of x[a]-x[a+1]=e[a], not inverse via forward D
    v=[F(0)]
    for t in e[:-1]:v.append(v[-1]-t)
    return center(v)

def report_projection(x,lab):
    return tuple(sum(x[j] for j,b in enumerate(lab) if b==a)/
                 lab.count(a) for a in lab)

def report_checks():
    a=[h%2 for h in range(6)];b=[h%3 for h in range(6)]
    s=tuple(F(1-2*z) for z in a);f=tuple(F(z-1) for z in b)
    joint=tuple(x*y for x,y in zip(s,f))
    assert report_projection(joint,a)==zero(6)==report_projection(joint,b)
    assert inner(joint,joint)==F(2,3)
    assert inner(s,f)==0
    for h in range(6):
        x=tuple(F(r==h) for r in range(6))
        assert report_projection(report_projection(x,a),b)==(F(1,6),)*6
        assert report_projection(report_projection(x,b),a)==(F(1,6),)*6
    a=[0,0,1];b=[0,1,1]
    x=center(tuple(map(F,a)));y=center(tuple(map(F,b)))
    assert inner(x,y)==F(1,9)
    assert report_projection(report_projection(x,a),b)!=report_projection(report_projection(x,b),a)
    return {"crt_basis_checks":6,"joint_interaction_norm":"2/3","nonperpendicular_covariance":"1/9"}

def metric(Y,weighted=False):
    K=len(Y)
    value=inner(Y,Y)
    if weighted and K%2==0:
        phase=tuple(F((-1)**a) for a in range(K))
        value+=inner(Y,phase)**2
    return K*K*value

def metric_checks():
    checks=0
    for K in range(2,9):
        for b in (2,3,5):
            M=K*b
            for r in range(K):
                y=center(tuple(F(j==r) for j in range(K)))
                new=mul(lift(y,M),F(K,M))
                assert metric(y)==metric(new)
                assert metric(y,True)==metric(new,True)
                assert inner(y,y)>inner(new,new)
                checks+=1
    x=(F(1),F(-1),F(1),F(-1))
    z=(F(1),F(1),F(-1),F(-1))
    assert metric(x)==metric(z) and metric(x,True)==2*metric(z,True)
    return {"metric_transport_checks":checks,"spectral_countermodel_ratio":2}

def mixed(X):
    e=[];old=zero(len(X[0]))
    for x in X:
        e.append(sub(D(x),lift(old,len(x))))
        old=D(x)
    return e

def invert(e):
    X=[];old=zero(len(e[0]))
    for t in e:
        old=plus(lift(old,len(t)),invD(t))
        X.append(old)
    return X

def adjoint(lam):
    out=[]
    for i,z in enumerate(lam):
        tail=lower(lam[i+1],len(z)) if i+1<len(lam) else zero(len(z))
        out.append(Dt(sub(z,tail)))
    return out

def solve_adjoint(rhs):
    out=[];tail=zero(len(rhs[-1]))
    for r in reversed(rhs):
        z=plus(invDt(r),lower(tail,len(r)))
        out.append(z);tail=z
    return list(reversed(out))

def total_inner(x,y):
    return sum(inner(a,b) for a,b in zip(x,y))

def action(X,w):
    return sum(m*inner(x,x) for x,m in zip(X,w))

def dual_value(e,l,w):
    aa=adjoint(l)
    return 2*total_inner(e,l)-sum(inner(t,t)/m for t,m in zip(aa,w))

def sheet_checks():
    cases=0;splitchecks=0;flat_checks=0
    for ks in ([2,2],[3,3,3],[2,6,12],[2,4,8],[3,6,6]):
        n=len(ks)
        for salt in range(5):
            X=[center(tuple(F(((r+1)*(j+1)+salt*r*r)%7-3) for r in range(K)))
               for j,K in enumerate(ks)]
            w=[F(j+salt+1,j+1) for j in range(n)]
            e=mixed(X)
            assert invert(e)==X
            B=action(X,w)
            assert B==sum(w[j]*ks[j]**2*inner(mul(x,F(1,ks[j])),mul(x,F(1,ks[j])))
                          for j,x in enumerate(X))
            rhs=[mul(x,m) for x,m in zip(X,w)]
            l=solve_adjoint(rhs)
            assert adjoint(l)==rhs
            assert total_inner(e,l)==B==dual_value(e,l,w)
            mut=l.copy();mut[0]=plus(l[0],center(tuple(F(a==0) for a in range(ks[0]))))
            gap=adjoint([sub(a,b) for a,b in zip(mut,l)])
            assert B-dual_value(e,mut,w)==sum(inner(t,t)/m for t,m in zip(gap,w))>0
            cs=[invD(t) for t in e]
            G=F(0)
            for i,ci in enumerate(cs):
                for j,cj in enumerate(cs):
                    K=max(len(ci),len(cj))
                    G+=sum(w[max(i,j):])*inner(lift(ci,K),lift(cj,K))
            assert G==B
            for r in range(1,n):
                z=X[r-1];R=invert(e[r:]);m=w[r:]
                joined=[plus(lift(z,len(x)),x) for x in R]
                assert joined==X[r:]
                actual=action(joined,m)
                seam=sum(m)*inner(z,z)+2*sum(t*inner(z,lower(x,len(z))) for t,x in zip(m,R))+action(R,m)
                assert actual==seam
                assert B==action(X[:r],w[:r])+actual
                splitchecks+=1
            if len(set(ks))==1:
                total=zero(ks[0])
                for x,m in zip(X,w):total=plus(total,mul(x,m))
                z=mul(total,-1/sum(w))
                assert action([plus(x,z) for x in X],w)==B-inner(total,total)/sum(w)
                flat_checks+=1
            cases+=1
    # Anchored vs floating and innovation-only: one persistent contrast.
    u=(F(1),F(-1))
    X=[u,u,u];e=mixed(X);w=[F(1)]*3
    assert e[1:]==[zero(2),zero(2)] and action(X,w)==3
    assert sum(inner(invD(v),invD(v)) for v in e)==1
    assert action([plus(x,mul(u,-1)) for x in X],w)==0
    # Mean circulation must not disappear into centered inverse.
    ext=(F(3),F(1),F(2));omega=sum(ext)/len(ext);ce=center(ext)
    assert omega==2 and ext==plus(D(invD(ce)),(omega,)*3)
    assert inner(ext,ext)==inner(ce,ce)+omega**2
    return {"mixed_source_cases":cases,"boundary_sewings":splitchecks,
            "floating_origin_cases":flat_checks,"persistent_history_cost":3,"innovation_cost":1,
            "floating_cost":0}

def seam_raw(q,pred,s,K):
    # direct integer formula from q*u_q(a-pred)-q*u_q(a-s)
    return tuple(F((a-s)%q-(a-pred)%q) for a in range(K))

def exact_partition(ls):
    K=ls[-1];q=[K//L for L in ls[1:]]
    b=[v//u for u,v in zip(ls,ls[1:])]
    beta=4*K
    Z=F(0);Zhalf=F(0);earlier=F(0);last=F(0);n=0
    # exact exp[-beta log(b)*||X||²] using integer powers
    for ds in product(*(range(t) for t in q)):
        X=zero(K);s=0;w=F(1);wh=F(1)
        for d,t,p in zip(ds,q,b):
            pred=s%t;s=(pred+d)%t
            c=seam_raw(t,pred,s,K)
            assert inner(c,c)==d*(t-d)
            X=plus(X,c)
            z=beta*inner(X,X)
            assert z.denominator==1 and z.numerator%2==0
            w*=F(1,p**z.numerator)
            wh*=F(1,p**(z.numerator//2))
        assert s==0
        Z+=w;Zhalf+=wh;n+=1
        if any(ds[:-2]):earlier+=w
        elif len(ds)>=2 and ds[-2]:last+=w
        else:assert w==1
    assert Z==1+earlier+last
    cap=F(1);capR=[]
    for t in q:
        r=sum(F(1,2**(K*d*(t-d))) for d in range(1,t))
        cap*=1+r;capR.append(r)
    assert Z<=cap and Zhalf>=Z>=1
    assert earlier<=cap*sum(capR[:-2])
    if len(q)>=2:
        P=b[-2]*b[-1]
        exact=sum(F(1,P**(beta*d*(b[-1]-d))) for d in range(1,b[-1]))
        assert last==exact
    return n

def interpolation_checks():
    # Rational duration proxies verify the mass matrix by Simpson's
    # exact rule for the quadratic integrand, independent of its formula.
    cells=0
    for a,b in product(range(-3,4),repeat=2):
        x=(F(a),F(-a));y=(F(b),F(-b))
        mid=mul(plus(x,y),F(1,2))
        for w in (F(1),F(3,2),F(7,5)):
            integral=w*(inner(x,x)+4*inner(mid,mid)+inner(y,y))/6
            formula=w*(inner(x,x)+inner(y,y)+inner(x,y))/3
            assert integral==formula>=w*(inner(x,x)+inner(y,y))/6
            cells+=1
    # Beta=3: exact Gibbs weights for the isolated late q=2 rival.
    # Right: P^-3; affine: b_prev^-1 * 2^-3; left: 2^-3.
    late=[]
    for p in (2,3,5,101,1009):
        right=F(1,(2*p)**3)
        affine=F(1,p*2**3)
        left=F(1,2**3)
        assert right<=affine<=left
        late.append({"preceding_factor":p,"right":str(right),"affine":str(affine),"left":str(left)})
    assert late[0]["left"]==late[-1]["left"]=="1/8"
    return {"affine_cell_checks":cells,"late_binary_weights":late}

def births(Dmax):
    prime=[True]*(Dmax+1);prime[0]=prime[1]=False
    for p in range(2,Dmax+1):
        if prime[p]:
            for k in range(p*p,Dmax+1,p):prime[k]=False
    out=[]
    for p in range(2,Dmax+1):
        if prime[p]:
            k=p
            while k<=Dmax:out.append((k,p));k*=p
    return sorted(out)

def frontier_checks():
    tested=0
    for ls in ([1,2,6],[1,2,6,12],[1,2,4,8],[1,3,9]):
        tested+=exact_partition(ls)
    native=births(100000)
    # LCM cross-check through 100, including composite non-prime powers.
    L=1;observed=[]
    for d in range(2,101):
        M=lcm(L,d)
        if M>L:observed.append((d,M//L))
        L=M
    assert observed==[x for x in native if x[0]<=100]
    data={}
    for pmax in (2,3,5,7,11,13,17):
        matches=[(x,y) for x,y in zip(native,native[1:]) if max(x[1],y[1])<=pmax]
        data[str(pmax)]={"count":len(matches),"last":matches[-1] if matches else None}
    # Constant-two factors fail adjacency on a toy schedule; actual
    # pair P=6 at D=3,4. Exact late-only weight in intrinsic duration.
    assert F(1,6**1)==F(1,3)*F(1,2)
    assert F(1,4**1)>F(1,202**1)
    return {"exact_log_partition_paths":tested,"native_births_through_100000":len(native),
            "bounded_pair_diagnostics":data,"lcm_crosschecks":99}

def main():
    return {"reports":report_checks(),"metric":metric_checks(),"sheet":sheet_checks(),
            "frontier":frontier_checks(),"interpolation":interpolation_checks()}
if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))

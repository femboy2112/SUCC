"""Exact finite jets for the characteristic metric/volume system."""
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location('ei_parent',
    Path(__file__).resolve().parent.parent/'principia_einsteini_causalis/probe.py')
ei=importlib.util.module_from_spec(spec)
spec.loader.exec_module(ei)
du=ei.du


def P(i,k):
    return comb(i+k,i)


def corner(i,k):
    m=i+k
    v=P(i,k)
    return F(v),F(comb(m,i+1) if i<m else 0),F(comb(m,i-1) if i else 0)


def const(x):
    return {(0,0):F(x)} if x else {}


def add(*ps):
    a={}
    for p in ps:
        for k,v in p.items():
            a[k]=a.get(k,F())+v
    return {k:v for k,v in a.items() if v}


def scale(p,a):
    return {k:v*a for k,v in p.items() if v*a}


def trunc(p,N):
    return {k:v for k,v in p.items() if sum(k)<=N and v}


def mul(p,q,N):
    out={}
    for (i,j),a in p.items():
        for (k,l),b in q.items():
            if i+j+k+l<=N:
                z=i+k,j+l
                out[z]=out.get(z,F())+a*b
    return {k:v for k,v in out.items() if v}


def deriv(p,axis):
    if axis==0:
        return {(i-1,j):i*v for (i,j),v in p.items() if i}
    return {(i,j-1):j*v for (i,j),v in p.items() if j}


def exp0(p,N):
    assert not p.get((0,0),0)
    result=term=const(1)
    for k in range(1,N+1):
        term=scale(mul(term,p,N),F(1,k))
        result=add(result,term)
    return result


def inv(p,N):
    a=p[(0,0)]
    assert a
    r=scale(add(p,const(-a)),-1/a)
    result=term=const(1)
    for _ in range(N):
        term=mul(term,r,N)
        result=add(result,term)
    return scale(result,1/a)


def dot(A,B,G,N):
    a,b,d=G
    return add(scale(mul(A[0],B[0],N),a),
               scale(mul(A[1],B[1],N),b),
               scale(mul(A[0],B[1],N),d),
               scale(mul(A[1],B[0],N),d))


def rhs(Y,G,lam,kap,N):
    phi,sig,*X=Y
    ev=exp0(scale(sig,2),N)
    uv=[deriv(x,0) for x in X]
    vv=[deriv(x,1) for x in X]
    pu,pv=deriv(phi,0),deriv(phi,1)
    c=dot(uv,vv,G,N)
    out=[scale(mul(ev,phi,N),lam),scale(add(scale(ev,lam),scale(c,-kap)),F(1,2))]
    inverse=inv(phi,N)
    for u,v in zip(uv,vv):
        out.append(scale(mul(add(mul(pu,v,N),mul(pv,u,N)),inverse,N),F(-1,2)))
    return out


def jet(G,N=5,vol=(2,2),lam=F(1),kap=F(1)):
    a,b,d=map(F,G)
    assert a>=0 and b>=0 and a*b>=d*d
    p0,pu,pv=corner(*vol)
    phi=const(p0); sig={}
    X=[{(1,0):F(1)}, {(0,1):F(1)}]
    phi[(1,0)]=pu; phi[(0,1)]=pv
    for n in range(2,N+1):
        phi[n,0]=-kap*a*phi[n-2,0]/(n*(n-1))
        phi[0,n]=-kap*b*phi[0,n-2]/(n*(n-1))
    Y=[phi,sig,*X]
    for total in range(2,N+1):
        H=rhs(Y,G,lam,kap,total-2)
        for i in range(1,total):
            j=total-i
            for y,r in zip(Y,H):
                v=r.get((i-1,j-1),F())/(i*j)
                if v:y[i,j]=v
    return Y


def verify(Y,G,N,lam=F(1),kap=F(1)):
    # Test all retained evolution equations, both constraints and
    # charge flux against exact rational truncated power series.
    phi,sig,*X=Y
    m=N-2
    R=rhs(Y,G,lam,kap,m)
    for y,r in zip(Y,R):
        assert not trunc(add(deriv(deriv(y,0),1),scale(r,-1)),m)
    pu,pv=deriv(phi,0),deriv(phi,1)
    Xu=[deriv(x,0) for x in X]; Xv=[deriv(x,1) for x in X]
    au,av=dot(Xu,Xu,G,m),dot(Xv,Xv,G,m)
    for i,p,s in [(0,pu,au),(1,pv,av)]:
        constraint=add(deriv(p,i),scale(mul(deriv(sig,i),p,m),-2),
                       scale(mul(phi,s,m),kap))
        assert not trunc(constraint,m)
    ev=exp0(scale(sig,-2),N-1)
    M=add(scale(mul(phi,phi,N-1),-lam),scale(mul(ev,mul(pu,pv,N-1),N-1),2))
    for i,v,norm in [(0,pv,au),(1,pu,av)]:
        flux=scale(mul(mul(ev,phi,m),mul(v,norm,m),m),-2*kap)
        assert not trunc(add(deriv(M,i),scale(flux,-1)),m)
    # Independent scalar curvature and volume equation
    cross=dot(Xu,Xv,G,m)
    curvature=scale(mul(ev,deriv(deriv(sig,0),1),m),4)
    assert not trunc(add(curvature,const(-2*lam),scale(mul(ev,cross,m),2*kap)),m)
    return M,curvature


def ppb(x):
    return (x*10**9)//1


def cut(z):
    return du.tensor(z)[len(z)//2]


def source_records(B):
    N=2*B
    row,_,_,err=du.transcript(N)
    force,_=du.decode(row,N,err)
    raw,corr,anc=du.sew(force)
    _,lock,_=du.sew(force,-raw[-1]/16**N)
    tape,_=du.marks(B)
    _,marked,anc2=du.sew(force,edits=tape)
    assert anc==anc2
    return [(kind,cut(du.folded(cc,B))) for kind,cc in
            [('literal_DU',corr),('moving_seed_same_force',lock),
             ('common_mark_same_anchor',marked)]]


def record(B,kind,G,N=5):
    a,b,d=G
    Y=jet(G,N)
    M,R=verify(Y,G,N)
    phi,sig,*X=Y
    p0,pu,pv=corner(2,2)
    assert phi[1,1]==p0
    assert 2*phi[2,0]==-p0*a and 2*phi[0,2]==-p0*b
    assert R[0,0]==2-2*d
    assert M[0,0]==-p0*p0+2*pu*pv
    assert M.get((1,0),F())==-2*p0*pv*a
    assert M.get((0,1),F())==-2*p0*pu*b
    assert X[0][1,1]==-pv/(2*p0) and X[1][1,1]==-pu/(2*p0)
    return dict(B=B,kind=kind,degree=N,
      gram_floor_ppb=[ppb(x) for x in G],
      curvature_floor_ppb=ppb(R[0,0]),
      phi_uu_floor_ppb=ppb(2*phi[2,0]),phi_vv_floor_ppb=ppb(2*phi[0,2]),
      phi_uv=str(phi[1,1]),charge_corner=str(M[0,0]),
      charge_u_floor_ppb=ppb(M.get((1,0),F())),
      charge_v_floor_ppb=ppb(M.get((0,1),F())),
      constraints_and_charge_verified_through_degree=N-2)


def receipt():
    rec=[]
    for B in (8,16,32,64):
        cases=source_records(B)
        assert cases[0][1][2]!=cases[1][1][2]
        assert cases[0][1][2]!=cases[2][1][2]
        for kind,G in cases:
            rec.append(record(B,kind,G))
    return dict(corner=dict(grade=[2,2],volume=6,volume_slopes=[4,4],Lambda=1,kappa=1),
                cases=rec)


if __name__=='__main__':
    print(json.dumps(receipt(),indent=2))

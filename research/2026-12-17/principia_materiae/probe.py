"""Exact finite arithmetic and Einstein–Maxwell receipt. No fitted constants."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt, prod
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location('dy_parent',
    Path(__file__).resolve().parent.parent/'principia_dynamica_causalis/probe.py')
dy=importlib.util.module_from_spec(spec)
spec.loader.exec_module(dy)
add,scale,trunc,mul,deriv,exp0,inv,const,dot=(
    dy.add,dy.scale,dy.trunc,dy.mul,dy.deriv,dy.exp0,dy.inv,dy.const,dy.dot)


def modes(limit):
    """All genuine dyadic prime powers <= limit, exact integer order."""
    out=[]
    for p in range(2,limit+1):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        j=0; w=p
        while w<=limit:
            out.append((w,p,j))
            j+=1; w*=w
    return sorted(out)


def create(mask,i):
    return (mask|(1<<i),(-1)**((mask&((1<<i)-1)).bit_count())) if not mask&(1<<i) else None


def annihilate(mask,i):
    return (mask&~(1<<i),(-1)**((mask&((1<<i)-1)).bit_count())) if mask&(1<<i) else None


def car_product(mask,i,j,first,second):
    a=second(mask,j)
    if a is None:return {}
    b=first(a[0],i)
    return {b[0]:a[1]*b[1]} if b else {}


def car_sum(mask,i,j,P,Q):
    r=car_product(mask,i,j,P,Q)
    for k,v in car_product(mask,j,i,Q,P).items():
        r[k]=r.get(k,0)+v
    return {k:v for k,v in r.items() if v}


def shuffle_sign(A,B):
    assert not set(A)&set(B)
    return (-1)**sum(a>b for a in A for b in B)


def address(mask,weights):
    return prod(w for i,w in enumerate(weights) if mask>>i&1)


def valuation(n,p):
    a=0
    while n%p==0:
        a+=1;n//=p
    return a


def chemistry(limit=64,count=16):
    n=1; old=1; out=[]
    for k,(w,p,j) in enumerate(modes(limit)[:count],1):
        n*=w
        out.append(dict(N=k,mode=[p,j],addition_energy_log_argument=w,
                        ground_address=n,gap_log_argument=str(F(w,old)) if k>1 else None))
        old=w
    return out


def resonance(w,k,m):
    w,k,m=map(F,(w,k,m))
    assert w>1 and k>=1 and m>0
    return m==w*k


def rhs(Y,G,lam,kap,Z,N):
    phi,sig,x,y,chi=Y
    ev=exp0(scale(sig,2),N)
    pu,pv=deriv(phi,0),deriv(phi,1)
    Xu=[deriv(a,0) for a in (x,y)]; Xv=[deriv(a,1) for a in (x,y)]
    au,av=deriv(chi,0),deriv(chi,1)
    ip=inv(phi,N)
    cross=dot(Xu,Xv,G,N)
    ecross=scale(mul(mul(ip,ip,N),mul(au,av,N),N),Z)
    r=[scale(mul(ev,phi,N),lam),
       scale(add(scale(ev,lam),scale(cross,-kap),scale(ecross,kap)),F(1,2))]
    for u,v in zip(Xu+[au],Xv+[av]):
        r.append(scale(mul(ip,add(mul(pu,v,N),mul(pv,u,N)),N),
                       F(1 if len(r)==4 else -1,2)))
    return r


def jet(G,A,B,N=6,vol=(2,2),lam=F(1),kap=F(1),Z=F(1)):
    a,b,d=map(F,G); A,B=F(A),F(B)
    assert a>=0 and b>=0 and a*b>=d*d and kap>0 and Z>0
    p0,pu,pv=dy.corner(*vol)
    phi=const(p0); sig={}
    phi[1,0]=pu; phi[0,1]=pv
    Y=[phi,sig,{(1,0):F(1)},{(0,1):F(1)},{(1,0):A,(0,1):B}]
    for axis,norm,amp in [(0,a,A),(1,b,B)]:
        for n in range(2,N+1):
            edge={k:v for k,v in phi.items() if k[1-axis]==0}
            k=(n-2,0) if axis==0 else (0,n-2)
            v=-kap*(norm*edge.get(k,F())+Z*amp**2*inv(edge,n-2).get(k,F()))/(n*(n-1))
            if v:phi[(n,0) if axis==0 else (0,n)]=v
    for total in range(2,N+1):
        H=rhs(Y,G,lam,kap,Z,total-2)
        for i in range(1,total):
            j=total-i
            for y,r in zip(Y,H):
                v=r.get((i-1,j-1),F())/(i*j)
                if v:y[i,j]=v
    return Y


def verify(Y,G,N,lam=F(1),kap=F(1),Z=F(1)):
    phi,sig,x,y,chi=Y; m=N-2
    for y0,r in zip(Y,rhs(Y,G,lam,kap,Z,m)):
        assert not trunc(add(deriv(deriv(y0,0),1),scale(r,-1)),m)
    pu,pv=deriv(phi,0),deriv(phi,1)
    ip=inv(phi,m)
    Xu=[deriv(t,0) for t in (x,y)]; Xv=[deriv(t,1) for t in (x,y)]
    cu,cv=deriv(chi,0),deriv(chi,1)
    stress=[]
    for i,p,X,c in [(0,pu,Xu,cu),(1,pv,Xv,cv)]:
        norm=dot(X,X,G,m)
        T=add(mul(phi,norm,m),scale(mul(ip,mul(c,c,m),m),Z))
        stress.append(T)
        C=add(deriv(p,i),scale(mul(deriv(sig,i),p,m),-2),scale(T,kap))
        assert not trunc(C,m)
    ev=exp0(scale(sig,-2),N-1)
    M=add(scale(mul(phi,phi,N-1),-lam),scale(mul(ev,mul(pu,pv,N-1),N-1),2))
    for i,p,T in [(0,pv,stress[0]),(1,pu,stress[1])]:
        flux=scale(mul(ev,mul(p,T,m),m),-2*kap)
        assert not trunc(add(deriv(M,i),scale(flux,-1)),m)
    R=scale(mul(ev,deriv(deriv(sig,0),1),m),4)
    d=dot(Xu,Xv,G,m)
    ecross=scale(mul(mul(ip,ip,m),mul(cu,cv,m),m),Z)
    assert not trunc(add(R,const(-2*lam),scale(mul(ev,d,m),2*kap),
                          scale(mul(ev,ecross,m),-2*kap)),m)
    return M,R


def records():
    result=[]
    for B in (8,16,32,64):
        for kind,G in dy.source_records(B):
            for A,C in ((F(0),F(0)),(F(1),F(0)),(F(1),F(1)),(F(1),F(-1))):
                N=5
                Y=jet(G,A,C,N)
                M,R=verify(Y,G,N)
                phi=Y[0]; a,b,d=G
                assert 2*phi[2,0]==-6*a-A*A/6
                assert 2*phi[0,2]==-6*b-C*C/6
                assert R[0,0]==2-2*d+A*C/18
                result.append(dict(B=B,source=kind,amplitudes=[str(A),str(C)],
                    curvature_floor_ppb=dy.ppb(R[0,0]),
                    phi_uu_floor_ppb=dy.ppb(2*phi[2,0]),
                    phi_vv_floor_ppb=dy.ppb(2*phi[0,2]),
                    charge_u_floor_ppb=dy.ppb(M.get((1,0),F())),
                    charge_v_floor_ppb=dy.ppb(M.get((0,1),F())),
                    verified_degree=N-2))
    return result


def receipt():
    return dict(occupation_table=chemistry(),
        loop_controls=[dict(rank=r,flat_trace=r,twisted_trace=r-2)
                       for r in (2,3,4)],
        photoelectric=[dict(W=str(w),K=str(k),omega=str(m),matched=resonance(w,k,m))
                      for w,k,m in [(2,3,6),(2,3,5),(2,3,F(3,2)),(3,5,15),(2,1,2)]],
        corner=dict(volume=6,slopes=[4,4],Lambda=1,kappa=1,Z=1),
        records=records())


if __name__=='__main__':
    print(json.dumps(receipt(),indent=2))

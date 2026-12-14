#!/usr/bin/env python3
"""Exact rational CAR trace, Haar geometry, oscillator scattering and null shell controls."""
from fractions import Fraction as F
from itertools import product
from math import prod
import json
import sympy as sp

def Z(n):return [[F(0) for _ in range(n)] for _ in range(n)]
def dot(A,B):return sum(a*b for a,b in zip(A,B))
def packet_projectors(n):
    # full orthonormal standard Haar hierarchy with rank-one projectors represented rationally
    vs=[([1]*n,n,"root")]
    k=n
    while k>=2:
        for i in range(0,n,k):
            v=[0]*n;v[i:i+k//2]=[1]*(k//2);v[i+k//2:i+k]=[-1]*(k//2)
            vs.append((v,k,f"difference_{i}_{k}"))
        k//=2
    return [(name,[[F(a*b,norm) for b in v] for a in v]) for v,norm,name in vs]
def car_step(state,j,create):
    present=(state>>j)&1
    if (create and present) or (not create and not present):return None
    sign=(-1)**((state&((1<<j)-1)).bit_count())
    return state^(1<<j),sign
def dgamma(M):
    n=len(M);out={}
    for col in range(1<<n):
        for i,j in product(range(n),repeat=2):
            if not M[i][j]:continue
            st=car_step(col,j,False)
            if st is None:continue
            new=car_step(st[0],i,True)
            if new is None:continue
            row=new[0];v=M[i][j]*st[1]*new[1]
            out[row,col]=out.get((row,col),F(0))+v
    return {k:v for k,v in out.items() if v}
def A_entry(i,j,r,s,lam,phase):
    ans=F(1)
    for k in range(len(r)):
        a=(i>>k)&1;b=(j>>k)&1
        ans*= (r[k] if a else 1-r[k]) if a==b else lam*s[k]*phase[k]
    return ans
def cov_trace(M,N,r,s,lam,phase):
    # independent exact occupation-basis trace of actual paired density;
    # real symmetric or equal real antisymmetric representations of imaginary Hermitian.
    A=dgamma(M);B=dgamma(N);ans=F(0)
    for (i,j),a in A.items():
        # conjugate transpose convention cancels imaginary phases when both
        # probes use same representation; for real matrices direct product.
        ans+=A_entry(i,j,r,s,lam,phase)*a*B.get((i,j),0)
    mu=sum(A_entry(i,i,r,s,lam,phase)*A.get((i,i),0) for i in range(1<<len(r)))
    nu=sum(A_entry(i,i,r,s,lam,phase)*B.get((i,i),0) for i in range(1<<len(r)))
    return ans-mu*nu
def formula(M,N,r,s,lam,phase):
    n=len(r)
    return sum(s[i]**2*M[i][i]*N[i][i] for i in range(n))+lam**2*sum(s[i]*s[j]*phase[i]*phase[j]*M[i][j]*N[i][j] for i,j in product(range(n),repeat=2) if i!=j)

# Gaussian rational arithmetic
def ga(a,b=0):return (F(a),F(b))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def norm(a):return a[0]**2+a[1]**2
def div(a,b):return mul(a,(b[0]/norm(b),-b[1]/norm(b)))
def s(x):return str(x)

def main():
    cov_count=0; row_count=0; sign_count=0; detector_count=0; receipts=[]
    primesets=[[(2,0),(3,0),(2,1),(5,0)],[(3,1),(7,0),(2,2),(11,0)]]
    for modes in primesets:
        r=[];sq=[]
        for p,j in modes:
            z=p**(2**j);r.append(F(1,1+z*z));sq.append(F(z,1+z*z))
        n=len(r);bank=packet_projectors(n);ph=[1]*n
        assert all(sum(M[i][j] for _,M in bank)==(i==j) for i,j in product(range(n),repeat=2))
        for lam in [F(0),F(1,5),F(2,3),F(1)]:
            mat=[]
            for name,M in bank:
                row=[]
                for name2,N in bank:
                    got=cov_trace(M,N,r,sq,lam,ph); exp=formula(M,N,r,sq,lam,ph)
                    assert got==exp
                    # calibrated curvature contrast with fixed arbitrary kappa=3/5
                    kappa=F(3,5)
                    baseline=cov_trace(M,N,r,sq,F(0),ph)
                    assert kappa**2*(got-baseline)==kappa**2*lam**2*sum(sq[i]*sq[j]*M[i][j]*N[i][j] for i,j in product(range(n),repeat=2) if i!=j)
                    detector_count+=1;row.append(got);cov_count+=1
                assert sum(row)==sum(sq[i]**2*M[i][i] for i in range(n))
                row_count+=1;mat.append(row)
            assert sum(map(sum,mat))==sum(x*x for x in sq)
            if modes==primesets[0]:
                E=Z(n);E[0][0]=E[0][1]=E[1][0]=E[1][1]=F(1,2)
                D=Z(n);D[0][0]=D[1][1]=F(1,2);D[0][1]=D[1][0]=F(-1,2)
                a=cov_trace(E,E,r,sq,lam,ph);b=cov_trace(E,D,r,sq,lam,ph)
                assert a+b==(sq[0]**2+sq[1]**2)/2
                receipts.append(dict(lambda_value=s(lam),same=s(a),cross=s(b),same_float=float(a),cross_float=float(b)))
        # exact spectator CAR signs, independent phase mutation, imaginary exchange coefficients
        for i,j in product(range(n),repeat=2):
            if i==j:continue
            X=Z(n);X[i][j]=X[j][i]=F(1)
            Y=Z(n);Y[i][j]=F(-1);Y[j][i]=F(1) # coefficient of i, conjugate matched
            for M in [X,Y]:
                for lam in [F(1,3),F(1)]:
                    c=cov_trace(M,M,r,sq,lam,ph)
                    assert c==2*lam**2*sq[i]*sq[j]
                    phase=[1]*n;phase[i]=-1
                    assert cov_trace(M,M,r,sq,lam,phase)==-c
                    sign_count+=1
    # held-out eight-mode bank with nonadjacent exchanges and two-level support;
    # avoid reusing fitting prime pairs.
    modes=[(13,0),(17,0),(3,2),(5,1),(11,1),(7,1),(19,0),(23,0)]
    r=[];sq=[]
    for p,j in modes:
        z=p**(2**j);r.append(F(1,1+z*z));sq.append(F(z,1+z*z))
    bank=packet_projectors(8)
    heldout=0
    for i,j in [(0,0),(0,1),(1,2),(3,7),(4,5)]:
        M,N=bank[i][1],bank[j][1]
        for lam in [F(0),F(3,7),F(1)]:
            got=cov_trace(M,N,r,sq,lam,[1]*8)
            assert got==formula(M,N,r,sq,lam,[1]*8);heldout+=1
    for i,j in [(0,7),(2,6)]:
        M=Z(8);M[i][j]=M[j][i]=F(1)
        assert cov_trace(M,M,r,sq,F(2,5),[1]*8)==2*F(2,5)**2*sq[i]*sq[j]
        heldout+=1
    # product with same marginals gives zero cross covariance by factorization
    # numerical model source: exact proof above, verify explicit occupation normalization
    rs=[F(1,5),F(1,10),F(1,17),F(1,26)]
    ps=[prod(rs[j] if (i>>j)&1 else 1-rs[j] for j in range(4)) for i in range(16)]
    assert sum(ps)==1
    assert sum(ps[i]*ps[j] for i,j in product(range(16),repeat=2))==1
    # oscillator scattering rational amplitudes incl exact resonance
    scatter=0;positive=0
    for Om,g,ell in [(F(1),F(1,2),F(1)),(F(2),F(3),F(3)),(F(3,2),F(1),F(1))]:
        assert ell>g*g/(Om*Om)
        for k in [F(j,7) for j in range(1,19)]+[Om]:
            d=Om*Om-k*k
            den=ga(g*g-ell*d,2*k*d)
            t=div(ga(0,2*k*d),den);r=div(ga(ell*d-g*g),den);q=div(ga(0,-2*k*g),den)
            assert add(ga(1),r)==t and norm(t)+norm(r)==1
            assert add(mul(ga(d),q),mul(ga(g),t))==ga(0)
            assert mul(ga(0,2*k),r)==add(mul(ga(ell),t),mul(ga(g),q))
            if d==0:
                assert t==ga(0) and r==ga(-1) and q==ga(0,-2*Om/g)
            if abs(ell*d)<=g*g/2:assert norm(t)<=16*k*k*d*d/g**4
            # integrated time average surface energy at harmonic frequency (one-sided)
            E=(k*k+Om*Om)*norm(q)/4+ell*norm(t)/4+g*mul(q,(t[0],-t[1]))[0]/2
            assert E>=0;positive+=1;scatter+=1
    # Exact two-shell characteristic formula & equal means test. q=e^-d chosen rational.
    shells=0;contrast=[]
    for q in [F(1,2),F(2,3),F(1,10),F(9,10)]:
        for w in [F(1,100),F(1,40),F(1,10)]:
            for C in [F(0),F(1,3),F(1)]:
                probs=[(1+C*u*v)/4 for u,v in product([1,-1],repeat=2)]
                pairs=[(0 if u==1 else 3,1 if v==1 else 2) for u,v in product([1,-1],repeat=2)]
                assert sum(probs)==1
                assert [sum(p for p,ij in zip(probs,pairs) if i in ij) for i in range(4)]==[F(1,2)]*4
                assert all(len(set(ij))==2 for ij in pairs)
                jval=sum(p*w*w*(1+q**abs(i-j)) for p,(i,j) in zip(probs,pairs))
                base=w*w*(1+(q+q*q)/2)
                assert jval-base==C*w*w*(q-q*q)/2
                y_near=1-2*w+w*w*(1-q);y_far=1-2*w+w*w*(1-q*q)
                assert 0<y_near<y_far
                # different layout flips sign
                alt=[(0 if u==1 else 1,2 if v==1 else 3) for u,v in product([1,-1],repeat=2)]
                jalt=sum(p*w*w*(1+q**abs(i-j)) for p,(i,j) in zip(probs,alt))
                basealt=w*w*(1+(2*q*q+q+q**3)/4)
                assert jalt-basealt==-C*w*w*q*(1-q)**2/4
                shells+=1
                if q==F(1,2) and w==F(1,40):
                    contrast.append(dict(C=s(C),positive_layout_delta_J=s(jval-base),negative_layout_delta_J=s(jalt-basealt)))
    # Independently derive flat linearized Einstein tensor from generic metric perturbation
    t,x,y,z=sp.symbols('t x y z'); coords=[t,x,y,z]
    A=sp.Function('A')(t,x);R=sp.Function('R')(t,x)
    eta=sp.diag(-1,1,1,1);h=sp.diag(-2*A,2*A,2*R,2*R)
    Gam=[[[sum(eta[k,l]*(sp.diff(h[j,l],coords[i])+sp.diff(h[i,l],coords[j])-sp.diff(h[i,j],coords[l]))/2 for l in range(4)) for j in range(4)] for i in range(4)]for k in range(4)]
    Ric=sp.Matrix(4,4,lambda i,j:sum(sp.diff(Gam[k][i][j],coords[k])-sp.diff(Gam[k][i][k],coords[j]) for k in range(4)))
    scal=sp.trace(eta*Ric);G=Ric-eta*scal/2
    box=lambda f:-sp.diff(f,t,2)+sp.diff(f,x,2)
    target=sp.Matrix([[-2*sp.diff(R,x,2),-2*sp.diff(R,t,x),0,0],[-2*sp.diff(R,t,x),-2*sp.diff(R,t,2),0,0],[0,0,box(A)+box(R),0],[0,0,0,box(A)+box(R)]])
    assert all(sp.simplify(v)==0 for v in G-target)
    return dict(status="exact rational and symbolic controls passed",Haar_covariance_cases=cov_count,heldout_eight_mode_cases=heldout,fixed_curvature_transport_cases=detector_count,Haar_row_ledgers=row_count,CAR_exchange_and_sign_mutations=sign_count,oscillator_scattering_cases=scatter,positive_surface_energy_cases=positive,shell_ensemble_cases=shells,Einstein_components=16,prime_2_prime_3_pair=receipts,shell_examples=contrast,
                boundary="Curvature transport tests logical density algebra, not detector simulation; symbolic Einstein coefficients planar, shell conditions native prescribed ray.")
if __name__=="__main__":print(json.dumps(main(),indent=2))

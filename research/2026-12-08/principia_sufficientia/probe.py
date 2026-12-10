#!/usr/bin/env python3
"""Exact rational calibration of the selected Abel/primitive field.
No imported pi digits; displayed decimals are not proof of an asymptotic.
"""
from fractions import Fraction as F
from math import lcm, isqrt
import json

b=16

def g(n):
    return 15*(F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2))

def kernel(x):
    x=x%1
    return x*x-x+F(1,6)

def prim(x):
    return kernel(x)-kernel(b*x)/b**2

def pair(points,weights,K=kernel):
    return sum(w*v*K(x-y) for x,w in zip(points,weights) for y,v in zip(points,weights))

def grid_energy(points,weights,D,W):
    # x_j/D, w_j/W, positive weights sum W.  Exact cumulative integral.
    cloud={}
    for x,w in zip(points,weights): cloud[x]=cloud.get(x,0)+w
    total=0; i1=i2=0; last=0
    for x,w in sorted(cloud.items())+[(D,0)]:
        if x>last:
            a=D*total-W*last; h=W*(x-last)
            i1+=(x-last)*(2*a-h)
            i2+=(x-last)*(3*a*a-3*a*h+h*h)
        total+=w;last=x
    assert total==W
    mean=F(i1,2*D*D*W)
    energy=2*(F(i2,3*D**3*W**2)-mean**2)
    total=0; jump=F(0)
    for x,w in sorted(cloud.items()):
        mid=F(2*total+w,2*W)-F(x,D)
        jump+=F(w,W)**3/6+2*F(w,W)*(mid-mean)**2
        total+=w
    assert energy==jump
    assert energy>=sum(F(w,W)**3/6 for w in weights)
    return energy

def source(N):
    gs=[F(0)]+[g(n) for n in range(1,N+1)]
    L=lcm(*(z.denominator for z in gs))
    G=[z.numerator*(L//z.denominator) for z in gs]
    x=[0]
    for n in range(1,N+1): x.append((b*x[-1]+G[n])%L)
    return gs,L,G,x

def coeff_checks():
    gs,L,G,x=source(24); xs=[F(v,L) for v in x]; count=0
    A=[];P=[];C=[];D=[]
    for n in range(23):
        A.append(sum(kernel(xs[i]-xs[n-i]) for i in range(n+1)))
        P.append(sum(prim(xs[i]-xs[n-i]) for i in range(n+1)))
        C.append(kernel(xs[n]))
        D.append(sum(kernel(b*(xs[i]-xs[n-i]))-kernel(xs[i+1]-xs[n-i+1]) for i in range(n+1)))
        assert abs(D[n])<=2*sum(abs(z) for z in gs);count+=1
        if n>=2: assert P[n-2]==A[n-2]-A[n]/b**2+(2*C[n]-D[n-2])/b**2
        else: assert A[n]==2*C[n]-(F(1,6) if n==0 else 0)
    return count

def fixtures():
    D=120; W=24; count=0
    # Weighted atoms, duplicate positions, seam, uniform and strongly biased samples.
    for a in range(0,D,11):
        pts=[0,a,(3*a+17)%D,(a+60)%D]; ws=[1,5,7,11]
        p=[F(v,D) for v in pts];w=[F(v,W) for v in ws]
        E=grid_energy(pts,ws,D,W); T=grid_energy([b*x%D for x in pts],ws,D,W)
        assert E==pair(p,w); assert E-T/b**2==pair(p,w,prim);count+=2
    for n in (2,3,4,5,6,8,10,12,15,20,24):
        assert grid_energy([D*i//n for i in range(n)],[1]*n,D,n)==F(1,6*n*n); count+=1
    # Arbitrary prescribed weights, optimal jump centers (gaps (w_i+w_{i+1})/2).
    for ws in ([1,2,3,4],[3,8,1,4],[1,1,8,2,5]):
        W=sum(ws);D=2*W;pts=[0]
        for i in range(len(ws)-1):pts.append(pts[-1]+ws[i]+ws[i+1])
        assert grid_energy(pts,ws,D,W)==sum(F(w,W)**3/6 for w in ws);count+=1
    return count

def primary_word(gs,L,G,xN,N,S):
    # Enumerate the actual odd prime powers of the common denominator.
    limit=8*N; sieve=bytearray(b'\1')*(limit+1); sieve[:2]=b'\0\0'
    for p in range(2,isqrt(limit)+1):
        if sieve[p]:sieve[p*p::p]=b'\0'*((limit-p*p)//p+1)
    charges=[];prod=1
    for p in range(3,limit+1,2):
        if not sieve[p] or L%p:continue
        Q=p
        while L%(Q*p)==0:Q*=p
        prod*=Q
        m=sum(pow(b,N-n,Q)*(G[n]%Q) for n in range(1,N+1) if gs[n].denominator%p==0)%Q
        assert m==xN%Q
        c=m*pow(L//Q,-1,Q)%Q
        charges.append((c,Q))
    assert prod==L
    a=0
    for n in range(1,N+1):
        z=gs[n];a=(b*a+z.numerator*pow(z.denominator,-1,S))%S
    v=(a-sum(c*pow(Q,-1,S) for c,Q in charges))%S
    ell=sum(F(c,Q) for c,Q in charges)//1
    return v,ell,len(charges)

def row(B,lock=False):
    N=16*B; D=2**48; W=2**48; q=F(B-1,B)
    gs,L,G,x=source(N)
    if lock:
        # Rational changed seed whose completed phase stays near 0 through N clocks.
        # Reconstruct finite beta from the exact unwrapped recurrence, not digits.
        acc=0
        for n in range(1,N+1):acc=b*acc+G[n]
        # Seed approximates -beta.  Denominator odd preserves the binary-place type.
        den=b**(N+8)+1; seed=F(round(-F(acc,L*b**N)*den),den)
        L2=lcm(L,seed.denominator)
        xs=[(x[n]*(L2//L)+pow(b,n,L2)*seed.numerator*(L2//seed.denominator))%L2 for n in range(N+1)]
        L=L2;x=xs
    pts=[D*v//L for v in x[:N]]
    # Exactly round geometric weights; transfer missing mass to zero.
    ws=[]; num=W; den=B
    for _ in range(N):ws.append(num//den);num*=B-1;den*=B
    ws.append(W-sum(ws));pts.append(0)
    E=grid_energy(pts,ws,D,W); Et=grid_energy([b*v%D for v in pts],ws,D,W)
    P=E-Et/b**2
    assert P>=0
    delta=q**N+F(N,W); radius=F(2,D)+delta
    assert E+radius>=F((1-q)**3,6*(1-q**3))
    # Source recurrence in the raw chart, exact upper bound on difference of energies.
    source_sum=sum(abs(z) for z in gs)+F(68) # conservative bound on omitted tail
    assert abs(Et-E)<=2*(F(1,2)+source_sum)/B+(b+1)*radius
    # Same literal terminal integer, reconstructed without the full integer winding.
    # On the zero-seeded source, use a single rational terminal word and compare all prefix phases.
    terminal=None
    if not lock:
        S=b**N; a=0
        for n in range(1,N+1):
            z=gs[n];a=(b*a+z.numerator*pow(z.denominator,-1,S))%S
        word=((a*L-x[N])*pow(L,-1,S))%S
        # Integer-floor word mod S; independent direct exact recurrence reconstruction.
        acc=0
        for n in range(1,N+1):acc=b*acc+G[n]
        assert word==(acc//L)%S
        p2=[D*((word*b**n)%S)//S for n in range(N)]+[0]
        E2=grid_energy(p2,ws,D,W)
        # Direct exact grid coupling cost (same weights).
        d=F(sum(w*min(abs(u-v),D-abs(u-v)) for u,v,w in zip(pts,p2,ws)),D*W)
        assert abs(E-E2)<=2*d
        terminal={'E_word_grid':float(E2),'mean_transport_grid':float(d)}
        if B<=32:
            v,ell,np=primary_word(gs,L,G,x[N],N,S)
            assert (v+ell)%S==word and 0<=ell<np
            p3=[D*((v*b**n)%S)//S for n in range(N)]+[0]
            E3=grid_energy(p3,ws,D,W)
            dv=F(sum(w*min(abs(u-v),D-abs(u-v)) for u,v,w in zip(pts,p3,ws)),D*W)
            assert abs(E-E3)<=2*dv
            terminal.update(E_no_floor_grid=float(E3),no_floor_transport_grid=float(dv),primary_registers=np,omitted_lift=ell)
    if lock: assert E-radius>F(3,20)
    # Exact interval endpoints represented in rational form via decimal outward rounding.
    Q=10**12
    lo=max(0,(E-radius)*Q//1); hi=-(-(E+radius)*Q//1)
    pl=max(0,(P-(1+F(1,b))*radius)*Q//1); ph=-(-(P+(1+F(1,b))*radius)*Q//1)
    return {'B':B,'N':N,'locked':lock,'E_grid':float(E),'E_interval_1e-12':[int(lo),int(hi)],'P_grid':float(P),'P_interval_1e-12':[int(pl),int(ph)],'transport_radius':float(radius),'terminal':terminal}

def run():
    out={'exact_fixture_checks':fixtures(),'anti_diagonal_checks':coeff_checks(),'selected':[]}
    for B in (16,32,64,128,256):
        out['selected'].append(row(B));print('checked B',B,flush=True,file=__import__('sys').stderr)
    out['changed_seed_lock']=row(64,True)
    out['notes']='All checked inequalities use exact fractions. Grid energy intervals are outward rounded in units of 1e-12. Finite shells only; no asymptotic inference.'
    print(json.dumps(out,indent=2))

if __name__=='__main__':run()

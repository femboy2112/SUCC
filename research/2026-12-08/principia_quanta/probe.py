#!/usr/bin/env python3
"""Exact SUCC grid, history, primitive clock spectrum checks. No pi digits imported."""
from fractions import Fraction as F
from math import gcd,lcm
import json
b=16; C=F(85,512); C2=(1-F(1,b**4))/180

def K(t):
    t=t%1; return t*t-t+F(1,6)
def Ks(t,b=16):return K(t)-K(b*t)/b**2
def Jgrid(v,Q,N):
    s=0; a=[]
    for x in v:s+=x;a.append(s)
    assert s==0
    return F(2*(Q*sum(x*x for x in a)-sum(a)**2),N*N*Q*Q)
def Egrid(c,Q,N):
    a=[];s=0
    for j,x in enumerate(c):s+=x;a.append(Q*s-N*(j+1))
    assert s==N
    return F(1,6*Q*Q)+F(2*(Q*sum(x*x for x in a)-sum(a)**2),N*N*Q**4)
def comps(n,k):
    if k==1:yield (n,);return
    for j in range(n+1):
        for u in comps(n-j,k-1):yield (j,)+u

def grid_checks():
    hist=gap=pair=0
    for Q in range(2,9):
        for N in range(1,8):
            cs=list(comps(N,Q));mn=min(Egrid(c,Q,N) for c in cs);hist+=len(cs)
            assert mn==F(1,6*Q*Q)+F(Q*Q-gcd(N,Q)**2,6*N*N*Q*Q)
            assert Egrid(tuple(N*(i+1)//Q-N*i//Q for i in range(Q)),Q,N)==mn
            if Q<=5 and N<=4:
                for x in cs:
                    assert Egrid(x,Q,N)==sum(F(x[i]*x[j],N*N)*K(F(i-j,Q)) for i in range(Q) for j in range(Q));pair+=1
                    for y in cs:
                        if x==y:continue
                        assert Jgrid([a-b for a,b in zip(x,y)],Q,N)>=F(2*(Q-1),N*N*Q*Q);gap+=1
            assert Jgrid([1,-1]+[0]*(Q-2),Q,N)==F(2*(Q-1),N*N*Q*Q)
    return {'histograms':hist,'signed_gaps':gap,'direct_pair_checks':pair}

def history_checks():
    count=0
    for base in (2,4,16):
        Q=base**3*3;eta=F(1,base+2)
        for a in range(Q):
            delta=F(min(a,Q-a),Q)
            for L in range(4):
                ok=all(F(min((a*base**j)%Q,(-a*base**j)%Q),Q)<=eta for j in range(L+1))
                assert ok==(delta<=eta/base**L);count+=1
    gamma=F(2,3);depth=3;Q=b**depth;sums={}
    for x in range(1,Q):
        v=(x&-x).bit_length()-1;e=F(0)
        for r in range(1,depth+1):
            D=b**r;y=x%D;z=F(min(y,D-y),D);e+=(1-gamma)*gamma**r*2*z*(1-z)
        sums[v]=min(e,sums.get(v,e))
    for v,e in sums.items():
        assert e==sum((1-gamma)*gamma**r*2*F(2**v,b**r)*(1-F(2**v,b**r)) for r in range(v//4+1,depth+1))
    return {'history_equivalences':count,'fiber_elements':Q-1,'fiber_minima':len(sums)}

def prod_integral(f,g,base):
    cuts=sorted(set([F(j,base*f) for j in range(base*f+1)]+[F(j,base*g) for j in range(base*g+1)]))
    total=F(0)
    for x,y in zip(cuts,cuts[1:]):
        a,c=Ks(f*x,base),Ks(f*y,base);d,e=Ks(g*x,base),Ks(g*y,base)
        total+=(y-x)*(2*a*d+a*e+c*d+2*c*e)/6
    return total

def orthog_checks():
    checks=0
    for base in (2,4,16):
        c2=(1-F(1,base**4))/180
        fs=[(i,d,base**i*(base**d-1)) for i in range(2) for d in range(1,3 if base==16 else 4)]
        for i,d,f in fs:
            for j,e,g in fs:
                if base*(f+g)>9000:continue
                expected=F(0) if i!=j else c2*F(gcd(f,g)**4,f*f*g*g)
                assert prod_integral(f,g,base)==expected,(base,i,d,j,e,g);checks+=1
    return checks

def r(n):return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
def source(N):
    gs=[F(0)]+[15*r(n) for n in range(1,N+1)]
    L=lcm(*(x.denominator for x in gs));G=[x.numerator*(L//x.denominator) for x in gs];xs=[0];a=0
    for n in range(1,N+1):xs.append((b*xs[-1]+G[n])%L);a=b*a+G[n]
    assert a%L==xs[-1]
    return L,xs,a

def grid_kernel(x,Q):
    x%=Q;y=b*x%Q
    f=lambda z:6*z*z-6*Q*z+Q*Q
    return b*b*f(x)-f(y)
def periodogram(pts,Q):
    N=len(pts);D=6*b*b*Q*Q;diag=grid_kernel(0,Q)
    assert F(diag,D)==C
    cs=[sum(grid_kernel(pts[n+d]-pts[n],Q) for n in range(N-d)) for d in range(1,N)]
    E=F(N*diag+2*sum(cs),N*N*D);P=C*C+2*sum(F(x*x,N*N*D*D) for x in cs)
    assert E>=0 and E*E<=F(2*N-1,N*N)*P
    if N<=16:assert E==sum(Ks(F(x-y,Q)) for x in pts for y in pts)/N**2
    return E,P

def enc(x,err):
    D=10**12;return [max(0,(x-err)*D//1),-(-(x+err)*D//1)]
def selected_checks():
    rows=[];Q=2**48
    for N in (16,32,64,128,256,512,1024):
        nn=2*N+8;L,xs,a=source(nn);pts=[Q*x//L for x in xs[N:2*N]];E,P=periodogram(pts,Q)
        delta=2*(1+F(1,b))/Q;eerr=delta;perr=4*C*delta*(N-1)
        den=b**(nn+4)+1;seed=F(round(-F(a,L*b**nn)*den),den);L2=lcm(L,seed.denominator)
        lock=[Q*((xs[n]*(L2//L)+pow(b,n,L2)*seed.numerator*(L2//seed.denominator))%L2)//L2 for n in range(N,2*N)]
        El,Pl=periodogram(lock,Q);assert El-eerr>F(3,20) and Pl-perr>F(1,100)*N
        S=b**nn;word=(a//L)%S;wpts=[Q*((word*b**n)%S)//S for n in range(N,2*N)];Ew,Pw=periodogram(wpts,Q)
        d=F(sum(min(abs(x-y),Q-abs(x-y)) for x,y in zip(pts,wpts)),N*Q);assert abs(E-Ew)<=2*(1+F(1,b))*d
        rows.append({'N':N,'selected_E':float(E),'selected_E_interval_1e-12':enc(E,eerr),'selected_P':float(P),'selected_P_interval_1e-12':enc(P,perr),'P_over_N':float(P/N),'lock_E':float(El),'lock_P_over_N':float(Pl/N),'word_mean_transport':float(d),'word_P_over_N':float(Pw/N)})
    return rows

def tail_checks():
    rows=[];eta=F(1,2*b+1)
    for n in (16,64,256,1024):
        for M in (0,1,4,8):
            N=n+M;lo=sum(r(N+j)/b**j for j in range(1,17));hi=lo+r(N+17)/(15*b**16);lo*=F(15,b**M);hi*=F(15,b**M)
            k=0
            while b**k*hi<=eta:k+=1
            assert b**k*lo>eta and b**k*hi<F(1,2)
            assert k==0 or b**(k-1)*hi<=eta
            rows.append({'n':n,'analytic_tail_terms':M,'first_escape_tick':k,'raw_error_lo':float(lo),'raw_error_hi':float(hi)})
    return rows
if __name__=='__main__':
    a=grid_checks();print('grid',a,flush=True,file=__import__('sys').stderr)
    h=history_checks();print('history',h,flush=True,file=__import__('sys').stderr)
    o=orthog_checks();print('orthogonality',o,flush=True,file=__import__('sys').stderr)
    t=tail_checks();rows=selected_checks();print('selected',len(rows),flush=True,file=__import__('sys').stderr)
    print(json.dumps({'grid':a,'history':h,'orthogonality_integrals':o,'escape_checks':len(t),'escape_rows':t,'selected':rows,'reference':{'C':str(C),'C2':str(C2),'limiting_clock_purity':str(C*C+C2)},'scope':'Exact rational identities and outward intervals; finite shell diagnostics, not a normality proof.'},indent=2))

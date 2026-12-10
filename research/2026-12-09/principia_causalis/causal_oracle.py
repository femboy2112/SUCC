"""Independent finite source-birth, horizon and curvature oracle.
Exact integer/Fraction and SymPy assertions; numerical arrays and quadrature
are diagnostics only. Run with Python 3, sympy, numpy, mpmath.
"""
from fractions import Fraction as F
from math import gcd, lcm, log
import json
import numpy as np
import sympy as s
import mpmath as mp


def forcing(n):
    return 15 * (F(4, 8*n-7)-F(2, 8*n-4)-F(1, 8*n-3)-F(1, 8*n-2))


def births():
    ds, cs, xs = [1], [0], [0]
    R = F(0)
    transitions = primitive = branch = paths = pairs = 0
    for n in range(1, 193):
        g = forcing(n)
        R = 16*R + g
        D = lcm(ds[-1], g.denominator)
        m = D//ds[-1]
        c = int(D*g)
        x = int(D*R) % D
        assert D % 2 == 1 and (16*m*xs[-1]+c) % D == x
        transitions += 1
        if m > 1:
            assert gcd(m, c) == 1
            primitive += 1
        for k in {0, 1 % ds[-1], ds[-1]//2, ds[-1]-1}:
            k0 = 0 if ds[-1] == 1 else k*pow(16, -1, ds[-1]) % ds[-1]
            for j in {0, min(1, m-1), m//2, m-1}:
                z = k0 + j*ds[-1]
                assert 16*z % ds[-1] == k
                assert (F(-z*c, D)-F(-k0*c, D)+F(j*c, m)) % 1 == 0
                branch += 1
        ds.append(D); cs.append(c); xs.append(x)
        if n in (1,2,3,4,5,7,11,16,31,32,63,64,127,128,191,192):
            def backward(k):
                k %= D
                phase = 0
                for j in range(n, 0, -1):
                    phase += k*cs[j]*(D//ds[j])
                    k = 16*k % ds[j-1]
                return phase % D
            for k in {0,1,2,3,5,17,D//2,D//3,D-1}:
                assert backward(k) == k*x % D
                paths += 1
                for h in (1,-2,3,5):
                    assert (backward(k+h)-backward(k)) % D == h*x % D
                    pairs += 1
    return dict(transitions=transitions, primitive_births=primitive, lift_checks=branch,
                backward_paths=paths, path_pair_checks=pairs), ds, cs


def finite_matrices():
    cases = 0
    err = 0.0
    for d, m, c in ((1,3,2),(3,5,7),(5,9,11),(9,5,12),(15,7,2),(9,1,4)):
        D = d*m
        V = np.zeros((D,d), complex)
        for x in range(d):
            V[(16*m*x+c)%D,x] = 1
        Fd = np.exp(2j*np.pi*np.outer(np.arange(d),np.arange(d))/d)/np.sqrt(d)
        FD = np.exp(2j*np.pi*np.outer(np.arange(D),np.arange(D))/D)/np.sqrt(D)
        actual = FD.conj().T@V@Fd
        expected = np.zeros_like(actual)
        for k in range(D):
            expected[k,16*k%d] = np.exp(-2j*np.pi*k*c/D)/np.sqrt(m)
        e = float(np.max(np.abs(actual-expected)))
        err = max(err,e)
        assert e < 1e-11 and np.max(np.abs(V.conj().T@V-np.eye(d))) == 0
        cases += 1
    return dict(cases=cases,max_float_error=err)


def horizons():
    fibers = hidden = 0
    for Q in (1,3,5,9,15,45):
        for e in range(0,9):
            D = (2**e)*Q
            for n in range(0,5):
                counts = {}
                for a in range(D):
                    x = (pow(16,n,D)*a+7*n+1)%D
                    counts[x] = counts.get(x,0)+1
                lost = 2**min(4*n,e)
                assert len(counts)==D//lost and set(counts.values())=={lost}
                fibers += 1
    for q in (15,45,105,315,1575):
        for F0 in (1,3,5,15):
            if q%F0 or gcd(F0,q//F0)!=1:
                continue
            D = q//F0
            for k in range(F0):
                vals=[a for a in range(q) if a%F0==k]
                assert len(vals)==D
                for n in range(6):
                    assert len({(pow(16,n,q)*a+5*n)%F0 for a in vals})==1
                    assert len({(pow(16,n,q)*a+5*n)%q for a in vals})==D
                    hidden += 1
    return dict(binary_fiber_cases=fibers,odd_hidden_cases=hidden)


def growing_independent(ds,cs):
    counts=0
    for B in (16,31,64,95):
        R=F(0)
        for n in range(1,2*B+2):
            R=16*R+forcing(n)
        assert R.denominator%2==1
        def primary(p):
            q=R.denominator; Q=1
            while q%p==0:
                q//=p; Q*=p
            c=0 if Q==1 else R.numerator*pow(q,-1,Q)%Q
            return Q,c
        Q3,c3=primary(3); Q5,c5=primary(5)
        for d in range(1,B):
            a=Q3//gcd(Q3,16**d-1)
            b=Q5//gcd(Q5,16**d-1)
            assert a*b*15*d>=Q3*Q5
            for p,Q,c,q in ((3,Q3,c3,a),(5,Q5,c5,b)):
                for t in (1,B-d):
                    x=F(c*pow(16,-t,Q)%Q,Q) if Q>1 else F(0)
                    y=F(c*pow(16,-(t+d),Q)%Q,Q) if Q>1 else F(0)
                    assert (y-x).denominator==q
                    counts+=1
    return dict(independent_driver_phase_checks=counts)


def scalar(g, coords):
    inv=g.inv(); d=2
    G=[[[s.simplify(sum(inv[i,l]*(s.diff(g[l,k],coords[j])+s.diff(g[l,j],coords[k])-s.diff(g[j,k],coords[l]))/2 for l in range(d))) for k in range(d)] for j in range(d)] for i in range(d)]
    ric=[[s.simplify(sum(s.diff(G[i][l][j],coords[i])-s.diff(G[i][i][j],coords[l])+sum(G[i][i][m]*G[m][l][j]-G[i][l][m]*G[m][i][j] for m in range(d)) for i in range(d))) for l in range(d)] for j in range(d)]
    return s.simplify(sum(inv[i,j]*ric[i][j] for i in range(d) for j in range(d)))


def curvature_symbolic():
    N,v=s.symbols('N v', positive=True)
    A=s.Function('A')(N); C=s.Function('C')(v)
    g=s.Matrix([[A,1],[1,C]])
    R=scalar(g,(N,v))
    assert s.simplify(R-s.diff(A,N)*s.diff(C,v)/(2*(A*C-1)**2))==0
    assert scalar(s.Matrix([[0,1],[1,C]]),(N,v))==0
    r=s.symbols('r',positive=True)
    a=r/N**2; c=(r-1)/v**2
    native=R.subs({A:a,C:c}).doit()
    expected=2*r*(r-1)*N*v/(r*(r-1)-(N*v)**2)**2
    assert s.simplify(native-expected)==0
    t,y=s.symbols('t y',real=True)
    # Independent tensor calculation after the boost coordinates (log N, Nv).
    g2=s.Matrix([[r-2*y+r-1,1-(r-1)/y],[1-(r-1)/y,(r-1)/y**2]])
    assert s.simplify(scalar(g2,(t,y))-2*r*(r-1)*y/(r*(r-1)-y*y)**2)==0
    return dict(symbolic_curvature_checks=4)


def curvature_diagnostics():
    mp.mp.dps=40
    rows=[]
    for lags in ((),(1,),(1,3)):
        r=len(lags)+2; k=[8*a for a in lags]
        y0=mp.sqrt(r*(r-1))
        def rho(v):
            z=mp.exp(-v)
            G=1/(4*(1-z+z*z/2)*(1-z*z/2))
            return z*(-mp.expm1(-v))*G*mp.fprod(-mp.expm1(-a*v) for a in k)
        def C(v):
            return -mp.diff(lambda w:mp.log(rho(w)),v,2)
        for B in (32,128,512,2048):
            N=mp.mpf(8*B)
            def weight(y): return mp.exp(-y)*rho(y/N)*N**(r-1)
            mom=[mp.quad(lambda y:y**j*weight(y),[0,1,4,16,64,mp.inf]) for j in range(4)]
            M=[z/mom[0] for z in mom]
            A=(M[2]-M[1]**2)/N**2
            Ap=-(M[3]-3*M[1]*M[2]+2*M[1]**3)/N**3
            lo,hi=mp.mpf('.8')*y0,mp.mpf('1.2')*y0
            f=lambda y:A*C(y/N)-1
            assert f(lo)>0 and f(hi)<0
            for _ in range(65):
                mid=(lo+hi)/2
                if f(mid)>0:lo=mid
                else:hi=mid
            ystar=(lo+hi)/2
            y=mp.mpf('1.4')*y0; v=y/N
            Cv=C(v); Cp=-mp.diff(lambda w:mp.log(rho(w)),v,3)
            curvature=Ap*Cp/(2*(A*Cv-1)**2)
            limit=2*r*(r-1)*y/(r*(r-1)-y*y)**2
            assert A*Cv<1 and curvature>0
            if B==2048:assert abs(ystar/y0-1)<.01 and abs(curvature/limit-1)<.03
            rows.append(dict(lags=lags,B=B,root_ratio=float(ystar/y0),curvature_ratio=float(curvature/limit)))
    return rows


if __name__=='__main__':
    b,ds,cs=births()
    print(json.dumps(dict(births=b,matrices=finite_matrices(),horizons=horizons(),
        independent=growing_independent(ds,cs),symbolic=curvature_symbolic(),
        native_curvature=curvature_diagnostics()),indent=2,sort_keys=True))

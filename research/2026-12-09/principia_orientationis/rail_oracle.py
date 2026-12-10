"""Exact symbolic and rational checks for the SUCC rail construction."""
from fractions import Fraction as Q
from math import gcd, isqrt
import json
import sympy as s


def main():
    counts = dict(cayley=0, tensor=0, geodesic=0, curvature=0, germ=0,
                  source_birth=0, charge=0, frame=0)
    z,w=s.symbols('z w', real=True)
    I=s.eye(2); J=s.Matrix([[0,-1],[1,0]]); H=s.diag(1,-1)
    eta=s.Matrix([[0,-1],[-1,0]])
    for A,metric,sign in ((J,I,-1),(H,eta,1)):
        C=lambda x:(I+x*A)*(I-x*A).inv()
        assert s.simplify(C(z).subs(z,0)-I)==s.zeros(2)
        assert s.simplify(C(z).diff(z).subs(z,0)-2*A)==s.zeros(2)
        assert s.simplify(C(z).T*metric*C(z)-metric)==s.zeros(2)
        assert s.simplify(C(z)*C(w)-C((z+w)/(1+sign*z*w)))==s.zeros(2)
        counts['cayley']+=4
    V,X=s.symbols('V X', real=True); F=s.Function('F')(X)
    g=s.Matrix([[-F,1],[1,0]]); gi=g.inv(); coords=(V,X)
    G=[[[s.simplify(sum(gi[i,a]*(s.diff(g[a,k],coords[j])+s.diff(g[a,j],coords[k])-s.diff(g[j,k],coords[a])) for a in range(2))/2) for k in range(2)] for j in range(2)] for i in range(2)]
    l=s.Matrix([1,F/2]); n=s.Matrix([0,-1])
    assert s.simplify(l.T*g*l)==s.zeros(1) and s.simplify(n.T*g*n)==s.zeros(1)
    assert (l.T*g*n)[0]==-1
    for j in range(2):
        def cov(Y):
            return s.Matrix([s.diff(Y[i],coords[j])+sum(G[i][j][k]*Y[k] for k in range(2)) for i in range(2)])
        omega=s.diff(F,X)/2 if j==0 else 0
        assert s.simplify(cov(l)-omega*l)==s.zeros(2,1)
        assert s.simplify(cov(n)+omega*n)==s.zeros(2,1)
        counts['tensor']+=2
    Ric=s.Matrix(2,2,lambda i,j:s.simplify(sum(s.diff(G[k][i][j],coords[k])-s.diff(G[k][i][k],coords[j])+sum(G[k][k][a]*G[a][i][j]-G[k][j][a]*G[a][i][k] for a in range(2)) for k in range(2))))
    assert s.simplify(s.trace(gi*Ric)+s.diff(F,X,2))==0
    counts['curvature']+=1
    E,R=s.symbols('E R',positive=True)
    vv=1/(E+R); xx=-R; ff=E**2-R**2
    assert s.simplify(-ff*vv**2+2*vv*xx)==-1
    assert s.simplify(ff*vv-xx)==E
    assert vv.subs(R,E)==1/(2*E)
    counts['geodesic']+=3
    r,y,k=s.symbols('r y k',positive=True)
    D=1-r*(r-1)/y**2
    scalar=-s.diff(2/s.sqrt(D),y)/s.sqrt(D)
    assert s.simplify(scalar-2*r*(r-1)*y/(y**2-r*(r-1))**2)==0
    assert s.simplify(scalar.subs(y,r-s.Rational(1,2))-16*r*(r-1)*(2*r-1))==0
    counts['curvature']+=2
    A,B,C=s.symbols('A B C'); f=k*X+A*X**2+B*X**3+C*X**4
    c2=-A/k; c3=A**2/k**2-B/(2*k); c4=-(3*A*c3+2*B*c2+C)/(3*k)
    xi=X+c2*X**2+c3*X**3+c4*X**4
    p=s.Poly(s.expand(f*s.diff(xi,X)-k*xi),X)
    assert all(s.simplify(p.nth(j))==0 for j in range(5))
    counts['germ']+=5
    u=s.symbols('u',positive=True)
    K=(4*s.exp(-u)-2*s.exp(-4*u)-s.exp(-5*u)-s.exp(-6*u))/(1-s.exp(-8*u))
    assert s.limit(K,u,0,dir='+')==s.Rational(15,8)
    counts['germ']+=1
    # Exact source prime births using reduced fractions, independently of the address formulas.
    U=Q(0); hist=[U]; inputs=[U]
    for n0 in range(1,514):
        g0=60*Q(1,8*n0-7)-30*Q(1,8*n0-4)-15*Q(1,8*n0-3)-15*Q(1,8*n0-2)
        inputs.append(g0); U=16*U+g0; hist.append(U)
    for p in range(7,2049):
        if any(p%d==0 for d in range(2,isqrt(p)+1)): continue
        j=(p+7)//8 if p%8==1 else (p+3)//8 if p%8==5 else (p+1)//4
        assert 1<=j<len(hist)
        assert all(g.denominator%p for g in inputs[:j])
        assert inputs[j].denominator%p==0 and inputs[j].denominator%(p*p)!=0
        counts['source_birth']+=1
        old=hist[j-1]/16**(j-1); new=hist[j]/16**j
        assert old.denominator%p!=0
        d=p*new; c=d.numerator*pow(d.denominator,-1,p)%p
        w0=60 if p%8==1 else -15 if p%8==5 else -15*pow(2,-1,p)
        assert c==w0*pow(16,-j,p)%p and c!=0
        counts['charge']+=1
        assert c!=(-c)%p
        counts['frame']+=1
    return counts


if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True))

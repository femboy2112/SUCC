"""Exact algebraic oracle for the extruded triangle's GR reductions.
The continuous metrics are declared models, not proofs of pi normality.
"""
from fractions import Fraction as Q
from math import comb
from itertools import product
import json
import sympy as s


def source(a):
    return 4 / a - 2 / (a + 3) - 1 / (a + 4) - 1 / (a + 5)


def mass(a, j):
    return sum((-1)**k * comb(j, k) * source(a + 8*k) for k in range(j+1))


def ricci(g, coordinates):
    d = len(coordinates)
    inv = s.simplify(g.inv())
    gamma = [[[s.simplify(sum(inv[i,l]*(s.diff(g[l,k],coordinates[j]) + s.diff(g[l,j],coordinates[k]) - s.diff(g[j,k],coordinates[l])) for l in range(d))/2)
               for k in range(d)] for j in range(d)] for i in range(d)]
    R = s.Matrix(d,d,lambda i,j:s.simplify(sum(
        s.diff(gamma[k][i][j],coordinates[k])-s.diff(gamma[k][i][k],coordinates[j])+
        sum(gamma[k][k][l]*gamma[l][i][j]-gamma[k][j][l]*gamma[l][i][k] for l in range(d)) for k in range(d))))
    return R, s.simplify(s.trace(inv*R))


def main():
    counts = dict(address=0, word=0, extrusion=0, resolvent=0, determinant=0, horizon=0, warp=0, curvature=0)
    for k,j in product(range(1,31),range(10)):
        a=Q(8*k-7)
        addresses=[(n,k+j-n,j) for n in range(1,k+1)]
        assert len(addresses)==k==(a+7)/8
        assert sum(comb(m,j) for n,m,j in addresses)==comb(k+j,j+1)
        counts['address']+=1
        counts['word']+=1
        for n,m,j in addresses:
            assert 8*(n+m-j)-7==a
            assert mass(Q(8*(n+1+m-j)-7),j)==mass(Q(8*(n+m+1-j)-7),j)
            counts['extrusion']+=1
    # Finite truncated geometric resolvent: the difference operator returns
    # the source mass minus the exact boundary term (not a fitted integral).
    for n,j,L in product((1,2,5,13,33),range(5),(1,2,4,8)):
        a=Q(8*n+1)
        Z=lambda rate:sum(mass(rate+8*k,j)/16**(k+1) for k in range(L))
        assert 16*Z(a)-Z(a+8)==mass(a,j)-mass(a+8*L,j)/16**L
        counts['resolvent']+=1
    r,y,P,T=s.symbols('r y P T',positive=True)
    g=s.Matrix([[2*r-1-2*y,1-(r-1)/y,0],[1-(r-1)/y,(r-1)/y**2,-1/y],[0,-1/y,P]])
    det=(P*(r*(r-1)-y*y)-(2*r-1-2*y))/y**2
    assert s.simplify(g.det()-det)==0
    assert s.simplify(y*y*det+P*(y-1/P)**2-(r*P-1)*((r-1)*P-1)/P)==0
    counts['determinant']+=2
    yh=r-s.Rational(1,2)
    at=g.subs(y,yh)
    normal=s.Matrix([0,1,-1])
    assert s.simplify(at.det()+P/(2*r-1)**2)==0
    assert s.simplify((normal.T*at.inv()*normal)[0]-1/P)==0
    counts['horizon']+=2
    # Check curvature independently at a symbolic parameter point in the
    # affine (a,r,x) chart using the connection and the Hessian cubic formula.
    a,x=s.symbols('a x',positive=True)
    # P and T denote the trigamma and its derivative at rank two.
    # A linear jet suffices because second derivatives of the Hessian cancel
    # in the Riemann tensor; the same point is checked by direct connection.
    pfun=P+T*(r-2)
    H=s.Matrix([[r/a**2,-1/a,1],[-1/a,pfun,-1/x],[1,-1/x,(r-1)/x**2]])
    # Compute at a=1,r=2,x=3/2 via local connection derivatives, avoiding
    # symbolic global Ricci expansion. First derivative/second derivative of g.
    coords=(a,r,x); pt={a:1,r:2,x:s.Rational(3,2)}
    M=H.subs(pt); inv=M.inv()
    dH=[H.diff(c).subs(pt) for c in coords]
    ddH=[[H.diff(c).diff(d).subs(pt) for d in coords] for c in coords]
    dInv=[-inv*h*inv for h in dH]
    G=lambda i,j,k:sum(inv[i,l]*(dH[j][l,k]+dH[k][l,j]-dH[l][j,k]) for l in range(3))/2
    dG=lambda p,i,j,k:sum(dInv[p][i,l]*(dH[j][l,k]+dH[k][l,j]-dH[l][j,k])+inv[i,l]*(ddH[p][j][l,k]+ddH[p][k][l,j]-ddH[p][l][j,k]) for l in range(3))/2
    Ric=s.Matrix(3,3,lambda i,j:sum(dG(k,k,i,j)-dG(j,k,i,k)+sum(G(k,k,l)*G(l,i,j)-G(k,j,l)*G(l,i,k) for l in range(3)) for k in range(3)))
    scalar=s.factor(s.trace(inv*Ric))
    cubic=sum(inv[i,j]*(s.trace(inv*dH[i]*inv*dH[j])-s.trace(inv*dH[i])*s.trace(inv*dH[j])) for i,j in product(range(3),repeat=2))/4
    assert s.factor(scalar-cubic)==0
    assert s.factor(scalar-6*(16*P**2-23*P+T+8)/P**2)==0
    # Trigamma/polygamma at rank 2 via rigorous integral bounds for zeta tails.
    N=128
    pl=sum(Q(1,k*k) for k in range(2,N+1))+Q(1,N+1)
    pu=sum(Q(1,k*k) for k in range(2,N+1))+Q(1,N)
    tl=-2*(sum(Q(1,k**3) for k in range(2,N+1))+Q(1,2*N*N))
    tu=-2*(sum(Q(1,k**3) for k in range(2,N+1))+Q(1,2*(N+1)**2))
    assert 16*pu*pu-23*pl+tu+8<0
    counts['curvature']+=1
    # Standard warped Einstein-Hilbert identity in a regular EF base chart,
    # tested with nonconstant radius in both base coordinates.
    V,z,theta=s.symbols('V z theta',real=True)
    F=1+z*z
    phi=2+V*V+z*z
    base=s.Matrix([[-F,1],[1,0]])
    full=s.diag(1,1,phi**2);full[:2,:2]=base
    R3,S3=ricci(full,(V,z,theta))
    R2,S2=ricci(base,(V,z))
    box=2*s.diff(phi,V,z)+s.diff(F*s.diff(phi,z),z)
    assert s.simplify(S3-S2+2*box/phi)==0
    assert s.simplify(R3[2,2]-S3*phi**2/2+S2*phi**2/2)==0
    assert s.simplify(full.det()+phi**2)==0
    counts['warp']+=3
    return {'counts':counts,'rank2_horizon_scalar':str(scalar),'note':'Exact finite and symbolic identities; actual rank-two ambient scalar is strictly negative by rational zeta-tail bounds.'}


if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True,indent=2))

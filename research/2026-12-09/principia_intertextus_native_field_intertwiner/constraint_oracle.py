import sympy as s
from fractions import Fraction
print('SymPy',s.__version__)
y,c,h,beta,kappa,q=s.symbols('y c h beta kappa q', positive=True)
L=s.symbols('Lambda', real=True)
D=y*y-c; F=2*(y-h); rho=s.sqrt(beta*y)
# d/drho = (2*rho/beta) d/dy
rder=lambda e:s.diff(e,y)*2*rho/beta
f=F*beta*y/(4*D)
K=(y*y+c)/(2*kappa*y*y*D)
Z=(beta*y-beta**2*c*h*y*y/D**2)/(kappa*q*q)
V=(1/(2*beta*y)-c*h/(2*D**2)-y*(y*y-2*c)/D**2-L)/kappa
e=Z*q*q/(2*rho**4)
C=K*rder(y)**2
m=rho*(1-f-L*rho**2/3)/2
energy=f*C/2+V+e
checks={}
def test(name,v):
    z=s.simplify(v); assert z==0,(name,z); checks[name]=True
# Independent warped 3D Ricci from metric drho^2/f + rho^2 dOmega^2.
r,t,p=s.symbols('r theta varphi',positive=True)
a=s.Function('a')(r);g=s.diag(1/a,r*r,r*r*s.sin(t)**2);gi=g.inv();coords=(r,t,p)
G=[[[s.simplify(sum(gi[i,k]*(s.diff(g[k,j],coords[l])+s.diff(g[k,l],coords[j])-s.diff(g[j,l],coords[k])) for k in range(3))/2) for l in range(3)] for j in range(3)] for i in range(3)]
Ric=s.Matrix(3,3,lambda j,l:s.simplify(sum(s.diff(G[i][l][j],coords[i])-s.diff(G[i][i][j],coords[l])+sum(G[i][i][k]*G[k][l][j]-G[i][l][k]*G[k][i][j] for k in range(3)) for i in range(3))))
R=s.simplify(s.trace(gi*Ric));test('3-curvature',R-2*(1-a-r*s.diff(a,r))/r**2)
test('background constraint',rder(m)-kappa*rho**2*energy/2)
test('A0',kappa*rho*C/2-(y*y+c)/(rho*D))
I=s.sqrt(D/y);test('integrating factor',rder(I)/I-kappa*rho*C/2)
test('monotone radial lapse',s.diff(f,y)-beta*(h*y*y-2*c*y+h*c)/(2*D**2))
# Independently check general difference equation of two constraint mass derivatives.
r0,k,f0,C0,Cw,mass,amp,mu,W=s.symbols('r0 k f0 C0 Cw delta_m amp mu W', real=True)
V0=s.symbols('V0',real=True)
E0=f0*C0/2+V0; E1=(f0-2*mass/r0)*(C0+amp**2*Cw)/2+V0+amp**2*mu**2*W/2
test('mass response',k*r0*r0*(E1-E0)/2+k*r0*(C0+amp**2*Cw)*mass/2-k*r0*r0*amp**2*(f0*Cw+mu**2*W)/4)
# Test f0 slope positive polynomial via exact complete-square identity.
test('positive slope numerator',h*y*y-2*c*y+h*c-h*(y-c/h)**2-c*(h*h-c)/h)
# Horizon and infinity potential independent differentiation.
ds=lambda z:F*y/s.sqrt(D)*s.diff(z,y)
Wgeom=s.simplify(ds(ds(rho))/rho)
test('radial potential',Wgeom-(y-h)*(y**3+h*y*y-3*c*y+c*h)/D**2)
test('potential vanishes at horizon',Wgeom.subs(y,h))
test('surface slope',s.diff(F,y)*y/s.sqrt(D)-2*y/s.sqrt(D))
# Reference trace and radial constraints are not claims of observed normalization.
print('PASS',len(checks),','.join(checks))

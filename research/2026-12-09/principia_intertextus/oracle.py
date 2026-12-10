"""Symbolic geometry and spectral-energy identities. Not a scattering solver."""
import sympy as s
x,t,theta,ph=s.symbols('x t theta phi', real=True)
F=s.Function('F')(x); r=s.Function('rho')(x)
coords=(t,x,theta,ph)
g=s.diag(-F,1/F,r**2,r**2*s.sin(theta)**2); gi=g.inv(); N=range(4)
G=[[[s.simplify(sum(gi[a,e]*(s.diff(g[e,c],coords[b])+s.diff(g[e,b],coords[c])-s.diff(g[b,c],coords[e])) for e in N)/2) for c in N] for b in N] for a in N]
Ric=s.Matrix(4,4,lambda b,d:s.simplify(sum(s.diff(G[a][d][b],coords[a])-s.diff(G[a][a][b],coords[d])+sum(G[a][a][e]*G[e][d][b]-G[a][d][e]*G[e][a][b] for e in N) for a in N)))
u=s.diff(r,x)/r; q=-s.diff(r,x,2)/r
Rt=s.diff(F,x,2)/2+s.diff(F,x)*u
Rx=-s.diff(F,x,2)/2-s.diff(F,x)*u+2*F*q
Rs=1/r**2+F*q-s.diff(F,x)*u-F*u**2
expected=s.diag(F*Rt,Rx/F,r**2*Rs,r**2*s.sin(theta)**2*Rs)
assert all(s.simplify(a-b)==0 for a,b in zip(Ric,expected))
# Independent matter with K (dy/dx)^2 = 2q/kappa.
k,L=s.symbols('kappa Lambda', real=True, nonzero=True)
e=(Rt+Rs)/(2*k); V=(Rs-Rt-2*L)/(2*k)
Torth=s.diag(F*q/k+V+e,F*q/k-V-e,-F*q/k-V+e,-F*q/k-V+e)
eta=s.diag(-1,1,1,1); trace=s.trace(eta*Torth); R4=-Rt+Rx+2*Rs
assert all(s.simplify(a-b)==0 for a,b in zip(s.diag(Rt,Rx,Rs,Rs)-R4*eta/2+L*eta,k*Torth))
# Conservation on the actual coupled solution with arbitrary radius and F.
T=s.diag(F*Torth[0,0],Torth[1,1]/F,r**2*Torth[2,2],r**2*s.sin(theta)**2*Torth[3,3])
div=[s.simplify(sum(gi[a,b]*(s.diff(T[b,d],coords[a])-sum(G[c][a][b]*T[c,d]+G[c][a][d]*T[b,c] for c in N)) for a in N for b in N)) for d in N]
assert div==[0]*4
# Ingoing affine radial component independent of static-chart singularity.
assert s.simplify((Rt+Rx)/F-2*q)==0
# Schr operator factorization for arbitrary warp.
z=s.symbols('z',real=True); w=s.Function('w')(z); f=s.Function('f')(z)
A=lambda f:s.diff(f,z)-w*f; Ad=lambda f:-s.diff(f,z)-w*f
assert s.simplify(Ad(A(f))+s.diff(f,z,2)-(s.diff(w,z)+w*w)*f)==0
# Hardy quotient in the logarithmic coordinate (L>0).
L0=s.symbols('L0', positive=True); zz=s.symbols('zz',real=True)
V0=s.sin(s.pi*zz/L0); numer=s.integrate((s.diff(V0,zz)+V0/2)**2,(zz,0,L0)); denom=s.integrate(V0**2,(zz,0,L0))
assert s.simplify(numer/denom-(s.Rational(1,4)+s.pi**2/L0**2))==0
# Exact band mean and N-channel sum.
p,d,hbar=s.symbols('p Delta hbar',positive=True); j=s.symbols('j',integer=True, nonnegative=True); n=s.symbols('N',integer=True, positive=True)
mean=s.integrate(p*d/(2*s.pi),(p,2*s.pi*j/d,2*s.pi*(j+1)/d))
assert s.simplify(mean-s.pi*(2*j+1)/d)==0
assert s.simplify(s.summation(mean,(j,0,n-1))-s.pi*n*n/d)==0
print('SymPy',s.__version__)
print('PASS: 16 arbitrary F/rho Ricci identities, 16 Einstein components, 4 divergence components, affine radial response, KG factorization, Hardy quotient, band mean and channel sum')

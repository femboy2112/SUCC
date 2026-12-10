import sympy as s
print('SymPy', s.__version__)
t,th,ph=s.symbols('t theta phi', real=True); y=s.symbols('y', positive=True)
c,h,b,k,q=s.symbols('c h beta kappa q', positive=True)
L=s.symbols('Lambda', real=True)
D=y*y-c; F=2*(y-h); rho2=b*y
coords=(t,y,th,ph)
g=s.diag(-F,D/(F*y*y),rho2,rho2*s.sin(th)**2)
gi=g.inv()
S=lambda a:s.factor(s.trigsimp(a))
C=[[[S(sum(gi[a,e]*(s.diff(g[e,d],coords[j])+s.diff(g[e,j],coords[d])-s.diff(g[j,d],coords[e])) for e in range(4))/2) for d in range(4)] for j in range(4)] for a in range(4)]
Ric=s.Matrix(4,4,lambda j,d:S(sum(s.diff(C[a][d][j],coords[a])-s.diff(C[a][a][j],coords[d])+sum(C[a][a][e]*C[e][d][j]-C[a][d][e]*C[e][a][j] for e in range(4)) for a in range(4))))
R=S(s.trace(gi*Ric))
K=(y*y+c)/(2*k*y*y*D)
Z=(b*y-b*b*c*h*y*y/D**2)/(k*q*q)
V=(1/(2*b*y)-c*h/(2*D**2)-y*(y*y-2*c)/D**2-L)/k
M=s.zeros(4); M[2,3]=q*s.sin(th); M[3,2]=-M[2,3]
Mu=gi*M*gi; M2=S(sum(M[a,d]*Mu[a,d] for a in range(4) for d in range(4)))
dphi=s.Matrix([0,1,0,0]); X=gi[1,1]
T=K*dphi*dphi.T+Z*M*gi*M.T-g*(K*X/2+V+Z*M2/4)
assert all(S(a)==0 for a in Ric-g*R/2+L*g-k*T)
print('16 full Einstein equations: PASS (arbitrary c,h,beta,kappa,q,Lambda)')
vol=b*s.sqrt(D)*s.sin(th)
Max=[S(sum(s.diff(vol*Z*Mu[a,d],coords[a]) for a in range(4))) for d in range(4)]
assert Max==[0]*4
box=S(s.diff(vol*X,y)/vol)
scalar=S(K*box+s.diff(K,y)*X/2-s.diff(V,y)-s.diff(Z,y)*M2/4)
assert scalar==0
print('4 Maxwell equations, scalar equation: PASS')
div=[S(sum(gi[a,j]*(s.diff(T[j,d],coords[a])-sum(C[e][a][j]*T[e,d]+C[e][a][d]*T[j,e] for e in range(4))) for a in range(4) for j in range(4))) for d in range(4)]
assert div==[0]*4
print('4 stress divergence equations: PASS')
Rt=S(Ric[0,0]/F); Rr=S(Ric[1,1]*X); Ra=S(Ric[2,2]/rho2)
assert S(Rt+Rr-F*(y*y+c)/(2*D**2))==0
assert S(Rt+Ra-(1/(b*y)-c*h/D**2))==0
assert S(Rt-y*(y*y-2*c)/D**2)==0
print('3 null/energy identities: PASS')
# Derivatives of the explicitly integrated volume and curvature densities.
Iv=b*(y*s.sqrt(D)-c*s.log(y+s.sqrt(D)))/2
Ir=(2-3*b)*s.sqrt(D)-2*s.sqrt(c)*s.acos(s.sqrt(c)/y)-b*h*s.log(y+s.sqrt(D))+b*(4*h*y-6*c)/s.sqrt(D)
# On y>sqrt(c), derivative of acos(sqrt(c)/y) is sqrt(c)/(y sqrt(D)).
Ird=(2-3*b)*y/s.sqrt(D)-2*c/(y*s.sqrt(D))-b*h/s.sqrt(D)+b*(4*h/s.sqrt(D)-(4*h*y-6*c)*y/D**s.Rational(3,2))
assert S(s.diff(Iv,y)-b*s.sqrt(D))==0
assert S(Ird-b*s.sqrt(D)*R)==0
assert S(s.diff(Ir,y)-Ird).subs(s.Abs(y),y).simplify()==0
print('3 volume/curvature primitive derivative identities: PASS')
rho=s.sqrt(rho2); ds=lambda a:F*y/s.sqrt(D)*s.diff(a,y)
Vgeom=S(ds(ds(rho))/rho)
P=y**3+h*y*y-3*c*y+c*h
assert S(Vgeom-(y-h)*P/D**2)==0
assert S(s.limit(Vgeom,y,s.oo)-1)==0
print('2 radial wave potential identities: PASS')
# Raychaudhuri in the regular chart: x derivative is y/sqrt(D) d/dy.
theta=1/s.sqrt(D)
assert S(-y/s.sqrt(D)*s.diff(theta,y)-theta**2/2-(y*y+c)/(2*D**2))==0
print('1 affine radial focusing identity: PASS')

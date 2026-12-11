import sympy as s
v,r,th,ph=s.symbols('v r theta phi', real=True)
m=s.Function('m')(v)
x=(v,r,th,ph)
g=s.Matrix([[-1+2*m/r,1,0,0],[1,0,0,0],[0,0,r**2,0],[0,0,0,r**2*s.sin(th)**2]])
gi=g.inv()
G=[[[s.simplify(sum(gi[a,d]*(s.diff(g[d,c],x[b])+s.diff(g[d,b],x[c])-s.diff(g[b,c],x[d]))/2 for d in range(4))) for c in range(4)] for b in range(4)] for a in range(4)]
Ric=s.Matrix(4,4,lambda b,c:s.simplify(sum(s.diff(G[a][b][c],x[a])-s.diff(G[a][b][a],x[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(4)) for a in range(4))))
assert Ric == s.diag(2*s.diff(m,v)/r**2,0,0,0), Ric
assert s.simplify(s.trace(gi*Ric))==0
# k=-partial_r; null and affine; independent species with densities p(v)*m'(v)/(4pi r^2)
k=s.Matrix([0,-1,0,0]);assert (k.T*g*k)[0]==0
assert all(G[a][1][1]==0 for a in range(4))
p=s.Function('p')(v);rho=p*s.diff(m,v)/(4*s.pi*r**2)
assert s.diff(r**2*rho,r)==0
# Ray tracing in terms of delta; derivative with respect to u = -delta/(a+delta) d/d(delta)
a,d=s.symbols('a delta',positive=True)
D=lambda z:s.simplify(-d/(a+d)*s.diff(z,d))
U1=d/(a+d);U2=D(U1);U3=D(U2)
assert s.simplify(U2+a*d/(a+d)**3)==0
assert s.simplify(U3-a*d*(a-2*d)/(a+d)**5)==0
sch=s.simplify(U3/U1-s.Rational(3,2)*(U2/U1)**2)
assert s.simplify(sch+a*(a+4*d)/(2*(a+d)**4))==0
z=s.symbols('z', positive=True)
E=s.log((1+z)/z)-1/(1+z)+s.Rational(3,2)/(1+z)**2
assert s.simplify(s.diff(E,z)+(1+4*z)/(z*(1+z)**3))==0
assert s.limit(E,z,s.oo)==0
assert s.limit((1+4*z)/(1+z)**4,z,0)==1
assert s.limit(E,z,0,dir='+')==s.oo
print('Ricci:',Ric)
print('Schwarzian:',s.factor(sch))
print('Integrated flux primitive:',E)
print('All symbolic geometry, conservation, flux checks passed. SymPy',s.__version__)


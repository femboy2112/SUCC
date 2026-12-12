import sympy as s
# Einstein-static metric in standard round S^3 polar coordinates.
t, x, y, z = s.symbols('t x y z', real=True)
a, w, kappa, F = s.symbols('a w kappa F', positive=True)
coords = (t,x,y,z)
g = s.diag(-1,a*a,a*a*s.sin(x)**2,a*a*s.sin(x)**2*s.sin(y)**2)
gi = g.inv()
G = [[[s.simplify(sum(gi[i,l]*(s.diff(g[l,j],coords[k])+s.diff(g[l,k],coords[j])-s.diff(g[j,k],coords[l]))/2 for l in range(4))) for k in range(4)] for j in range(4)] for i in range(4)]
Ric = s.Matrix(4,4,lambda j,k:s.trigsimp(s.simplify(sum(s.diff(G[i][j][k],coords[i])-s.diff(G[i][j][i],coords[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(4)) for i in range(4)))))
assert s.simplify(Ric-s.diag(0,2,2*s.sin(x)**2,2*s.sin(x)**2*s.sin(y)**2))==s.zeros(4)
Y=s.Matrix([s.cos(x),s.sin(x)*s.cos(y),s.sin(x)*s.sin(y)*s.cos(z),s.sin(x)*s.sin(y)*s.sin(z)])
assert s.trigsimp((Y.T*Y)[0])==1
assert s.simplify(s.trigsimp(Y.jacobian((x,y,z)).T*Y.jacobian((x,y,z))))==s.diag(1,s.sin(x)**2,s.sin(x)**2*s.sin(y)**2)
# Sphere eigenmap, coordinate patch 0<x,y<pi.
lap=lambda f:s.trigsimp(s.simplify(s.diff(f,x,2)+2*s.cot(x)*s.diff(f,x)+(s.diff(f,y,2)+s.cot(y)*s.diff(f,y)+s.diff(f,z,2)/s.sin(y)**2)/s.sin(x)**2))
assert all(s.trigsimp(lap(f)+3*f)==0 for f in Y)
rho=F*(w*w+3/a**2)/2; p=F*(w*w-1/a**2)/2
lam=kappa*F*w*w
sub={a**(-2):kappa*F*w*w/(2-kappa*F)}
assert s.simplify((3/a**2-lam-kappa*rho).subs(sub))==0
assert s.simplify((-1/a**2+lam-kappa*p).subs(sub))==0
print('6 symbolic assertion groups passed: Ricci, embedding norm, pullback metric, sphere Laplacian, Einstein 00 and ij')

import sympy as s
u,v,x,y=s.symbols('u v x y', real=True)
r=s.Function('r')(u,v); sig=s.Function('sig')(u,v); coords=[u,v,x,y]
g=s.Matrix([[0,-s.exp(2*sig)/2,0,0],[-s.exp(2*sig)/2,0,0,0],[0,0,r*r,0],[0,0,0,r*r]]); inv=g.inv(); n=4
G=[[[s.simplify(sum(inv[i,l]*(s.diff(g[l,k],coords[j])+s.diff(g[l,j],coords[k])-s.diff(g[j,k],coords[l]))/2 for l in range(n))) for k in range(n)] for j in range(n)] for i in range(n)]
def ric(j,k):
 return s.simplify(sum(s.diff(G[i][j][k],coords[i])-s.diff(G[i][j][i],coords[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(n)) for i in range(n)))
assert s.simplify(ric(0,0)+2*(s.diff(r,u,2)-2*s.diff(sig,u)*s.diff(r,u))/r)==0
assert s.simplify(ric(0,1)+2*s.diff(sig,u,v)+2*s.diff(r,u,v)/r)==0
assert s.simplify(ric(2,2)-4*s.exp(-2*sig)*(s.diff(r,u)*s.diff(r,v)+r*s.diff(r,u,v)))==0
assert s.simplify(ric(1,1)+2*(s.diff(r,v,2)-2*s.diff(sig,v)*s.diff(r,v))/r)==0
print('4 symbolic Ricci component identities passed')
R,Ru,Rv,Ruu,Su,Quu,Quv,k=s.symbols('R Ru Rv Ruu Su Quu Quv k', nonzero=True)
Ruv=-Ru*Rv/R; Ruuv=-Ruu*Rv/R+2*Ru**2*Rv/R**2; Suv=Ru*Rv/R**2-k*Quv/2; Quuv=-2*(Ru*Quv+Rv*Quu)/R
E=Ruu-2*Su*Ru+k*R*Quu/2
Ev=Ruuv-2*Suv*Ru-2*Su*Ruv+k*(Rv*Quu+R*Quuv)/2
assert s.simplify(Ev+Rv/R*E)==0
print('constraint propagation identity passed')
z=s.symbols('z'); P=s.legendre(4,z)
assert all(s.integrate(z**j*P,(z,-1,1))==0 for j in range(3))
assert s.integrate(P**2,(z,-1,1))==s.Rational(2,9)
print('4 Legendre angular integrals passed; SymPy',s.__version__)

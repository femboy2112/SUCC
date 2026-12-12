import sympy as s
w,k,c,h=s.symbols('w k c h', positive=True)
D=lambda f:s.diff(f,w)*(-k*w/(1+w))
p1=w/(1+w)
K=s.factor(-D(p1)/p1)
assert s.simplify(K-k/(1+w)**2)==0
K1=D(K)
Sch=s.factor(D(D(p1))/p1-s.Rational(3,2)*(D(p1)/p1)**2)
assert s.simplify(Sch+K1+K**2/2)==0
flux=s.factor(-h*c*Sch/(24*s.pi))
assert s.simplify(flux-h*c*k*k*(1+4*w)/(48*s.pi*(1+w)**4))==0
S1=c*K/12
assert s.simplify(flux-h/(2*s.pi)*(D(S1)+6*S1**2/c))==0
x,T,S0=s.symbols('x T S0',positive=True)
S=256*S0*x**4*(1-x)**4
assert s.diff(S,x).subs(x,s.Rational(1,2))==0
assert s.diff(S,x,2).subs(x,s.Rational(1,2))==-32*S0
assert all(s.diff(S,x,i).subs(x,j)==0 for j in [0,1] for i in range(4))
print('7 symbolic assertion groups passed; SymPy',s.__version__)
print('Schwarzian:',Sch,'flux:',flux)
v,r,th,ph=s.symbols('v r theta phi',real=True); m=s.Function('m')(v); X=[v,r,th,ph]
g=s.Matrix([[-1+2*m/r,1,0,0],[1,0,0,0],[0,0,r*r,0],[0,0,0,r*r*s.sin(th)**2]])
gi=g.inv(); n=4
G=[[[s.simplify(sum(gi[i,l]*(s.diff(g[l,k],X[j])+s.diff(g[l,j],X[k])-s.diff(g[j,k],X[l]))/2 for l in range(n))) for k in range(n)] for j in range(n)] for i in range(n)]
for j in range(n):
 for k0 in range(n):
  Ric=s.simplify(sum(s.diff(G[i][j][k0],X[i])-s.diff(G[i][j][i],X[k0])+sum(G[i][i][l]*G[l][j][k0]-G[i][k0][l]*G[l][j][i] for l in range(n)) for i in range(n)))
  assert s.simplify(Ric-(2*s.diff(m,v)/r**2 if j==k0==0 else 0))==0
print('16 Vaidya Ricci component checks passed')

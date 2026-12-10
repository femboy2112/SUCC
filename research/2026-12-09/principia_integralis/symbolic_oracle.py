import sympy as s
print('SymPy',s.__version__)
u,v,x,z=s.symbols('u v x z', real=True); l=s.symbols('ell',positive=True); coords=(u,v,x,z); H=s.Function('H')(u,x,z)
base=s.Matrix([[H,-1,0,0],[-1,0,0,0],[0,0,1,0],[0,0,0,1]])
for name,fac,Lam in [('Brinkmann',s.Integer(1),s.Integer(0)),('Siklos',l*l/z**2,-3/l**2)]:
 g=fac*base; gi=s.simplify(g.inv()); n=4
 Gamma=[[[s.simplify(sum(gi[a,e]*(s.diff(g[e,c],coords[b])+s.diff(g[e,b],coords[c])-s.diff(g[b,c],coords[e])) for e in range(n))/2) for c in range(n)] for b in range(n)] for a in range(n)]
 ric=s.Matrix(n,n,lambda b,d:s.simplify(sum(s.diff(Gamma[a][d][b],coords[a])-s.diff(Gamma[a][a][b],coords[d])+sum(Gamma[a][a][e]*Gamma[e][d][b]-Gamma[a][d][e]*Gamma[e][a][b] for e in range(n)) for a in range(n))))
 E=-(s.diff(H,x,2)+s.diff(H,z,2)-(2*s.diff(H,z)/z if name=='Siklos' else 0))/2
 expected=Lam*g+s.diag(E,0,0,0)
 assert all(s.simplify(a-b)==0 for a,b in zip(ric,expected))
 R=s.simplify(s.trace(gi*ric)); assert s.simplify(R-4*Lam)==0
 psi=s.Function('psi')(u); box=s.simplify(sum(gi[a,b]*(s.diff(psi,coords[a],coords[b])-sum(Gamma[c][a][b]*s.diff(psi,coords[c]) for c in range(n))) for a in range(n) for b in range(n)))
 assert box==0
 T=s.diag(s.Function('E')(u),0,0,0)
 div=[s.simplify(sum(gi[a,b]*(s.diff(T[b,d],coords[a])-sum(Gamma[c][a][b]*T[c,d]+Gamma[c][a][d]*T[b,c] for c in range(n))) for a in range(n) for b in range(n))) for d in range(n)]
 assert div==[0]*n
 print(name, '16 arbitrary-profile Ricci identities; scalar=', R,'; box=',box,'; divT=',div)

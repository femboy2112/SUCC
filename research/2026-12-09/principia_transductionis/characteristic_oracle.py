"""Symbolic double-null geometry, constraint propagation, and matter conservation."""
import sympy as s
u,v,th,ph=s.symbols('u v theta phi',real=True)
r=s.Function('r')(u,v); sig=s.Function('sigma')(u,v); p=s.Function('psi')(u,v)
coords=(u,v,th,ph); N=range(4); a=s.exp(2*sig)
g=s.Matrix([[0,-a,0,0],[-a,0,0,0],[0,0,r**2,0],[0,0,0,r**2*s.sin(th)**2]])
gi=s.simplify(g.inv())
Gamma=[[[s.simplify(sum(gi[i,e]*(s.diff(g[e,k],coords[j])+s.diff(g[e,j],coords[k])-s.diff(g[j,k],coords[e])) for e in N)/2) for k in N] for j in N] for i in N]
Ric=s.Matrix(4,4,lambda b,d:s.simplify(sum(s.diff(Gamma[i][d][b],coords[i])-s.diff(Gamma[i][i][b],coords[d])+sum(Gamma[i][i][e]*Gamma[e][d][b]-Gamma[i][d][e]*Gamma[e][i][b] for e in N) for i in N)))
ru,rv=s.diff(r,u),s.diff(r,v); pu,pv=s.diff(p,u),s.diff(p,v)
rs=s.diff(r,u,v); ss=s.diff(sig,u,v)
ang=1+2*(r*rs+ru*rv)/a
expected=s.Matrix([[-2*(s.diff(r,u,2)-2*s.diff(sig,u)*ru)/r,-2*ss-2*rs/r,0,0],[-2*ss-2*rs/r,-2*(s.diff(r,v,2)-2*s.diff(sig,v)*rv)/r,0,0],[0,0,ang,0],[0,0,0,ang*s.sin(th)**2]])
assert all(s.simplify(x-y)==0 for x,y in zip(Ric,expected))
kap,Lam,q=s.symbols('kappa Lambda q',real=True)
V=s.Function('V')(p); Z=s.Function('Z')(p); e=Z*q*q/(2*r**4); L=s.Function('L')(v)
grad2=-2*pu*pv/a
T=s.Matrix(4,4,lambda b,d:s.diff(p,coords[b])*s.diff(p,coords[d])-g[b,d]*(grad2/2+V))
T+=s.diag(0,0,e*r*r,e*r*r*s.sin(th)**2)
T[0,1]+=e*a;T[1,0]+=e*a;T[1,1]+=L/r**2
trace=s.simplify(s.trace(gi*T)); TR=s.simplify(T-g*trace/2)
# Proposed mixed evolution; leave uu and vv as separate null constraints.
r_uv=-ru*rv/r+a*(r*r*(Lam+kap*(V+e))-1)/(2*r)
s_uv=-r_uv/r-kap*pu*pv/2+a*(Lam+kap*(V-e))/2
p_uv=-(ru*pv+rv*pu)/r-a*(s.diff(V,p)+s.diff(e,p))/2
# Sympy diff wrt applied function is supported; r is independent of p in expression.
res=s.simplify(Ric-Lam*g-kap*TR)
sub={rs:r_uv,ss:s_uv}
for b,d in [(0,1),(1,0),(2,2),(3,3)]: assert s.simplify(res[b,d].subs(sub))==0
C0=-2*(s.diff(r,u,2)-2*s.diff(sig,u)*ru)/r-kap*pu**2
C1=-2*(s.diff(r,v,2)-2*s.diff(sig,v)*rv)/r-kap*(pv**2+L/r**2)
assert s.simplify(res[0,0]-C0)==0 and s.simplify(res[1,1]-C1)==0
box=s.simplify(sum(gi[b,d]*(s.diff(p,coords[b],coords[d])-sum(Gamma[i][b][d]*s.diff(p,coords[i]) for i in N)) for b in N for d in N))
scalar=s.simplify(box-s.diff(V,p)-s.diff(e,p))
assert s.simplify(scalar.subs(s.diff(p,u,v),p_uv))==0
# Direct off-shell Ward identity with magnetic and ingoing dust conservation.
div=[s.simplify(sum(gi[b,d]*(s.diff(T[d,k],coords[b])-sum(Gamma[i][b][d]*T[i,k]+Gamma[i][b][k]*T[d,i] for i in N)) for b in N for d in N)) for k in N]
assert all(s.simplify(div[k]-scalar*s.diff(p,coords[k]))==0 for k in N)
# Propagation: after mixed and angular equations, Einstein residual is pure uu,vv.
C=s.Function('C')(u,v); D=s.Function('D')(u,v); E=s.diag(C,D,0,0)
divE=[s.simplify(sum(gi[b,d]*(s.diff(E[d,k],coords[b])-sum(Gamma[i][b][d]*E[i,k]+Gamma[i][b][k]*E[d,i] for i in N)) for b in N for d in N)) for k in N]
assert s.simplify(divE[0]+s.diff(r*r*C,v)/(a*r*r))==0
assert s.simplify(divE[1]+s.diff(r*r*D,u)/(a*r*r))==0
assert divE[2:]==[0,0]
# Quotient focusing identity on the affine outgoing initial ray.
t=s.symbols('t',real=True); r0=s.Function('r0')(t); w=s.Function('w')(t)
assert s.simplify(r0*(s.diff(r0*w,t,2)-s.diff(r0,t,2)*w)-s.diff(r0*r0*s.diff(w,t),t))==0
print('SymPy',s.__version__)
print('PASS: 16 double-null Ricci components; four mixed/angular equations; two null constraints; scalar equation; four off-shell Ward components; four residual divergence components; quotient focusing identity')

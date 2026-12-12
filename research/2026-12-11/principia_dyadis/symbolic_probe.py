import sympy as s
x,l,theta,beta=s.symbols('x l theta beta',real=True)
a=s.exp(l)
q=(x,l,theta)
h=s.Matrix([[(1+beta**2)*a*a,0,beta*a],[0,1,0],[beta*a,0,1]])
hi=s.simplify(h.inv())
Gamma=[[[s.simplify(sum(hi[i,k]*(s.diff(h[k,j],q[m])+s.diff(h[k,m],q[j])-s.diff(h[j,m],q[k]))/2 for k in range(3))) for m in range(3)] for j in range(3)] for i in range(3)]
assert s.simplify(h.det()-a*a)==0
assert s.simplify(hi*h-s.eye(3))==s.zeros(3)
u,v=s.symbols('u v',real=True)
S=s.Matrix([1/a,0,-beta]); F=s.Matrix([0,1,0])
assert s.simplify((S.T*h*S)[0]-1)==0
assert s.simplify((F.T*h*F)[0]-1)==0
assert s.simplify((S.T*h*F)[0])==0
p,t=s.symbols('p t',real=True)
Su=p*S; Fv=t*F
mix=s.Matrix([-s.simplify(sum(Gamma[i][j][k]*Su[j]*Fv[k] for j in range(3) for k in range(3))) for i in range(3)])
eta_u_v=s.simplify(mix[2]+beta*a*(mix[0]+Fv[1]*Su[0]))
eta_v_u=s.simplify(mix[2]+beta*a*(mix[0]+Su[1]*Fv[0]))
assert s.simplify(eta_u_v-beta*p*t/2)==0
assert s.simplify(eta_v_u+beta*p*t/2)==0
assert s.simplify(eta_u_v+eta_v_u)==0
assert s.simplify(a*s.diff(1/a,l)/a)==-1/a
h0=s.diag(a*a,1); inv=h0.inv(); q0=(x,l)
G0=s.simplify(sum(inv[0,k]*(s.diff(h0[k,0],q0[1])+s.diff(h0[k,1],q0[0])-s.diff(h0[0,1],q0[k]))/2 for k in range(2)))
assert G0==1
print('SymPy',s.__version__)
print('Target metric determinant:',s.simplify(h.det()))
print('Mixed characteristic acceleration:',mix.T)
print('Forced phase derivatives d_v eta_u, d_u eta_v:',eta_u_v,eta_v_u)
print('10 symbolic assertion groups passed')
y,z=s.symbols('y z',real=True); coords=(u,v,y,z)
r=s.Function('r')(u,v); sigma=s.Function('sigma')(u,v)
g=s.Matrix([[0,-s.exp(2*sigma)/2,0,0],[-s.exp(2*sigma)/2,0,0,0],[0,0,r*r,0],[0,0,0,r*r]])
gi=g.inv(); dim=4
C=[[[s.simplify(sum(gi[i,j]*(s.diff(g[j,k],coords[l0])+s.diff(g[j,l0],coords[k])-s.diff(g[k,l0],coords[j]))/2 for j in range(dim))) for l0 in range(dim)] for k in range(dim)] for i in range(dim)]
Ric=s.Matrix(dim,dim,lambda j,k:s.simplify(sum(s.diff(C[i][j][k],coords[i])-s.diff(C[i][j][i],coords[k])+sum(C[i][i][l0]*C[l0][j][k]-C[i][k][l0]*C[l0][j][i] for l0 in range(dim)) for i in range(dim))))
ru,rv=s.diff(r,u),s.diff(r,v)
expected=s.zeros(4);expected[0,0]=-2*(s.diff(r,u,2)-2*s.diff(sigma,u)*ru)/r;expected[1,1]=-2*(s.diff(r,v,2)-2*s.diff(sigma,v)*rv)/r;expected[0,1]=expected[1,0]=-2*s.diff(sigma,u,v)-2*s.diff(r,u,v)/r;expected[2,2]=expected[3,3]=4*s.exp(-2*sigma)*(r*s.diff(r,u,v)+ru*rv)
assert s.simplify(Ric-expected)==s.zeros(4)
R,Ru,Rv,Ruu,Su,Quu,Quv,k=s.symbols('R Ru Rv Ruu Su Quu Quv k',nonzero=True)
Ruv=-Ru*Rv/R; Ruuv=-Ruu*Rv/R+2*Ru**2*Rv/R**2; Suv=Ru*Rv/R**2-k*Quv/2; Quuv=-2*(Ru*Quv+Rv*Quu)/R
E=Ruu-2*Su*Ru+k*R*Quu/2
Ev=Ruuv-2*Suv*Ru-2*Su*Ruv+k*(Rv*Quu+R*Quuv)/2
assert s.simplify(Ev+Rv/R*E)==0
print('16 Ricci components and null-constraint propagation identity passed')

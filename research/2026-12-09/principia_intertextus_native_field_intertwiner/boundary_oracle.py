import sympy as s
print('SymPy',s.__version__)
eta,Q,ar,hbar,Delta,theta=s.symbols('eta Q a_ref hbar Delta theta', real=True, positive=True)
f=s.Function('f')(eta,Q); kap=s.exp(-eta)/(2*ar)
P=lambda u:-s.I*hbar*s.diff(u,eta)
lam=lambda u:-s.I*hbar*s.diff(u,Q)
L=lambda u:kap*lam(u)
checks={
 'scale':P(kap*f)-kap*P(f)-s.I*hbar*kap*f,
 'cosmological_scale':P(L(f))-L(P(f))-s.I*hbar*L(f),
 'volume_lambda':Q*L(f)-L(Q*f)-s.I*hbar*kap*f,
 'commuting_constants':kap*L(f)-L(kap*f),
 'scale_canonical':eta*P(f)-P(eta*f)-s.I*hbar*f}
for name,v in checks.items():assert s.simplify(v)==0,name
for j in range(-8,9):
 val=s.integrate(theta*s.exp(s.I*j*theta),(theta,0,2*s.pi))/(2*s.pi)
 assert s.simplify(val-(s.pi if j==0 else 1/(s.I*j)))==0,j
print('PASS',len(checks),'boundary commutators; 17 Fourier energy entries')

"""Direct symbolic oracle for spherical mass balance, accretion, and internal clock gate.
All equalities are symbolic identities under the stated smoothness/domain assumptions.
No numerical Einstein evolution or quantum-gravity simulation.
"""
import sympy as s

v, x, th, ph = s.symbols('v x theta phi', real=True)
G, Lam = s.symbols('G Lambda', real=True, positive=True)
F = s.Function('F')(v, x)
r = s.Function('rho')(v, x)
coords = (v, x, th, ph)
N = range(4)
g = s.Matrix([[-F,1,0,0],[1,0,0,0],[0,0,r**2,0],[0,0,0,r**2*s.sin(th)**2]])
gi = s.simplify(g.inv())
Gamma = [[[s.simplify(sum(gi[a,e]*(s.diff(g[e,d],coords[b])+s.diff(g[e,b],coords[d])-s.diff(g[b,d],coords[e])) for e in N)/2) for d in N] for b in N] for a in N]
Ric = s.Matrix(4,4,lambda b,d:s.simplify(sum(s.diff(Gamma[a][d][b],coords[a])-s.diff(Gamma[a][a][b],coords[d])+sum(Gamma[a][a][e]*Gamma[e][d][b]-Gamma[a][d][e]*Gamma[e][a][b] for e in N) for a in N)))
R = s.simplify(s.trace(gi*Ric))
Ein = s.simplify(Ric-R*g/2)
# Einstein-geometric identity before any material law is specified.
X = s.simplify(sum(gi[a,b]*s.diff(r,coords[a])*s.diff(r,coords[b]) for a in range(2) for b in range(2)))
m = r*(1-X-Lam*r*r/3)/(2*G)
T = (Ein+Lam*g)/(8*s.pi*G)
Tm = s.simplify(T*gi)
tr2 = Tm[0,0]+Tm[1,1]
for a in range(2):
    rhs=4*s.pi*r*r*sum((Tm[a,b]-(tr2 if a==b else 0))*s.diff(r,coords[b]) for b in range(2))
    assert s.simplify(s.diff(m,coords[a])-rhs)==0
# Restrict to static radius, time-dependent lapse.
r0=s.Function('r')(x)
def static_radius(z):
    return s.simplify(z.subs(r,r0).doit())
Es=Ein.applyfunc(static_radius)
assert s.simplify(Es[1,1]+2*s.diff(r0,x,2)/r0)==0
expect=2*F*s.diff(r0,x,2)/r0+s.diff(F,x)*s.diff(r0,x)/r0+(F*s.diff(r0,x)**2-1)/r0**2
assert s.simplify(Es[0,1]-expect)==0
assert s.simplify(Es[0,0]+F*Es[0,1]+s.diff(F,v)*s.diff(r0,x)/r0)==0
# Vaidya arbitrary profile; all 16 components.
M=s.Function('m')(v)
f=1-2*G*M/x
Ev=Es.applyfunc(lambda z:s.simplify(z.subs(r0,x).doit().subs(F,f).doit()))
expected=s.diag(2*G*s.diff(M,v)/x**2,0,0,0)
assert all(s.simplify(a-b)==0 for a,b in zip(Ev,expected))
# Null dust scalar v: divergence of lambda grad v = 0.
L=s.Function('L')(v)
# sqrt(-g)=x^2 sin(theta) on standard angular chart.
assert s.simplify(s.diff(x*x*L/(x*x),x))==0
# Geodesic reconstruction; timelike normalization f vdot^2 - 2 vdot xdot = 1.
w=s.symbols('w', positive=True)
x_dot=(f*w*w-1)/(2*w)
Gxvv=s.simplify(Gamma[1][0][0].subs(F,f).doit())
Gxvx=s.simplify(Gamma[1][0][1].subs(F,f).doit())
Gxxx=s.simplify(Gamma[1][1][1].subs(F,f).doit())
acc=s.simplify(-Gxvv*w*w-2*Gxvx*w*x_dot-Gxxx*x_dot*x_dot)
assert s.simplify(acc+G*M/x**2+G*s.diff(M,v)*w*w/x)==0
# Frozen background: vx equation forces delta F = C(v)/(r r').
C=s.Function('C')(v)
dF=C/(r0*s.diff(r0,x))
assert s.simplify(s.diff(dF,x)*s.diff(r0,x)/r0+dF*(s.diff(r0,x,2)/r0+s.diff(r0,x)**2/r0**2))==0
assert s.simplify(-s.diff(dF,v)*s.diff(r0,x)/r0+s.diff(C,v)/r0**2)==0
# Scalar response in canonical scalar coordinate psi(x), K absorbed.
psi=s.Function('psi')(x)
assert s.simplify(s.diff(r0**2*dF*s.diff(psi,x),x)/r0**2-C*s.diff(r0*s.diff(psi,x)/s.diff(r0,x),x)/r0**2)==0
# Original explicit Oily warp has nonconstant necessary ratio.
y,c=s.symbols('y c',positive=True)
D=y*y-c
assert s.simplify(s.diff((y*y+c)/D,y)+4*c*y/D**2)==0
# Phase transport and internal-clock connection: explicit noncommuting smooth W(s).
u,hbar=s.symbols('u hbar',real=True,positive=True)
a=s.Function('a',real=True)(u); b=s.Function('b',real=True)(u)
W=s.diag(s.exp(s.I*a),s.exp(-s.I*a))*s.Matrix([[s.cos(b),-s.sin(b)],[s.sin(b),s.cos(b)]])
Wd=W.conjugate().T
assert s.simplify(Wd*W)==s.eye(2)
A=s.simplify(s.I*hbar*W.diff(u)*Wd)
da,db=s.symbols('da db',real=True)
Ar=A.xreplace({a.diff(u):da,b.diff(u):db})
assert s.simplify(Ar-Ar.conjugate().T)==s.zeros(2)
q=s.Matrix([s.Function('q0')(u),s.Function('q1')(u)])
assert s.simplify(-s.I*hbar*(W*q).diff(u)+A*W*q-W*(-s.I*hbar*q.diff(u)))==s.zeros(2,1)
# Dual-rail excitation and two-port readout in the one-particle energy sector.
t=s.symbols('theta',real=True); ref=s.symbols('alpha',real=True)
beam=s.Matrix([[1,s.exp(-s.I*ref)],[1,-s.exp(-s.I*ref)]])/s.sqrt(2)
assert s.simplify(beam.conjugate().T*beam)==s.eye(2)
z=beam*s.Matrix([1,s.exp(s.I*t)])/s.sqrt(2)
for i in range(2):
    assert s.simplify(s.expand_complex(z[i]*s.conjugate(z[i]))-(1+(-1)**i*s.cos(t-ref))/2)==0
assert s.simplify(sum(s.expand_complex(a0*s.conjugate(a0)) for a0 in z)-1)==0
# Four quadrature mean contrasts: equal energy costs, recover both phases.
p=lambda a0:(1+s.cos(t-a0))/2
assert s.simplify(p(0)-p(s.pi)-s.cos(t))==0
assert s.simplify(p(s.pi/2)-p(3*s.pi/2)-s.sin(t))==0
assert s.simplify(p(0)+p(s.pi)+p(s.pi/2)+p(3*s.pi/2)-2)==0
print('SymPy',s.__version__)
print('PASS: two arbitrary EF mass-gradient identities; three frozen-radius Einstein identities; 16 Vaidya components; null dust; radial geodesic; frozen constraint, flux and scalar residual; Oily ratio derivative; unitary connection; dual-rail probabilities and quadrature budget')

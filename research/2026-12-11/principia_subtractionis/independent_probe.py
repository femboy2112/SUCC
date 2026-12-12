from fractions import Fraction as F
from math import lcm
import sympy as s

u,R,w,k = s.symbols('u R w k', positive=True, real=True)
# Rational circle parametrization, d/dt = (w/2)(1+u²)d/du.
p=R*(1-u*u)/(1+u*u); q=2*R*u/(1+u*u)
d=lambda f:s.diff(f,u)*w*(1+u*u)/2
lam=w*w/R**2
K=(d(p)**2+d(q)**2)/2; V=lam*(p*p+q*q)**2/4
rho=K+V; pressure=K-V
curv=k*R*R*w*w/2; Lambda=3*k*R*R*w*w/4
E1=d(p)**2/2+lam*p**4/4; E2=d(q)**2/2+lam*q**4/4; Ei=lam*p*p*q*q/2
checks=[p*p+q*q-R**2,d(d(p))+lam*(p*p+q*q)*p,d(d(q))+lam*(p*p+q*q)*q,d(rho),d(pressure),3*curv-Lambda-k*rho,-curv+Lambda-k*pressure,d(E1)+lam*p*q*q*d(p),d(E2)+lam*q*p*p*d(q),d(E1+E2+Ei),p*d(q)-q*d(p)-R*R*w]
assert all(s.simplify(x)==0 for x in checks)
print('independent symbolic static solution identities:',len(checks))

def force(n): return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
u=[F(0)]; H=[1]
for n in range(1,257):
    u.append(16*u[-1]+force(n)); H.append(lcm(H[-1],3,2*n-1))
def tent(qs):
    D=lcm(*(x.denominator for x in qs)); xs=[int(x*D)%D for x in qs]; N=len(xs)
    return F(sum(max(0,D-16*min(abs(x-y),D-abs(x-y))) for x in xs for y in xs),D*N*N)-F(1,16)
for B in [8,16,32,64,128]:
    seed=-u[2*B]/16**(2*B); raw=[u[n]%1 for n in range(B,2*B)]; cof=[F(int(x*H[n]),H[n]) for x,n in zip(raw,range(B,2*B))]; lock=[u[n]+16**n*seed for n in range(B,2*B)]
    assert all(-F(1,(8*n+1)**2)<x<0 for n,x in zip(range(B,2*B),lock))
    a,b,c=tent(raw),tent(cof),tent(lock)
    assert abs(a-b)<=F(32,H[B]); assert c>=F(15,16)-F(32,(8*B+1)**2)
    print(B,format(float(a),'.12g'),format(float(b),'.12g'),format(float(c),'.12g'))

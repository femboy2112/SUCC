import json, math
import numpy as np
import scipy
from scipy.integrate import quad
import sympy as sp

symbolic=0
numerical=0
max_residual=0.
def check(expr):
    global symbolic
    assert sp.simplify(expr)==0, expr
    symbolic+=1

def near(a,b,tol=1e-9):
    global numerical,max_residual
    e=float(abs(a-b)); assert e<=tol,(a,b,e,tol)
    numerical+=1; max_residual=max(max_residual,e)

k=sp.symbols('k',positive=True)
f=sp.Function('f')(k)
K=lambda f:sp.I*(k*sp.diff(f,k)+f/2)
check(K(k*f)-k*K(f)-sp.I*k*f)
check(K(sp.log(k)*f)-sp.log(k)*K(f)-sp.I*f)
for n in range(1,9):
    rate=sp.Integer(2)
    rho=rate**n*k**(n-1)*sp.exp(-rate*k)/sp.factorial(n-1)
    mean=sp.Rational(n,2); var=sp.Rational(n,4)
    check(sp.integrate(rho,(k,0,sp.oo))-1)
    check(sp.integrate(k*rho,(k,0,sp.oo))-mean)
    check(sp.integrate((k-mean)**2*rho,(k,0,sp.oo))-var)
    check(var*var-mean**2/4)
n=4; rate=2.0
norm=rate**(n/2)/math.sqrt(math.gamma(n))
def base(k): return norm*k**((n-1)/2)*math.exp(-k)
def psi(k,a,c): return base(k/a)*np.exp(1j*k*c/a)/math.sqrt(a)
def overlap_quad(a,c,A,C):
    def integrand(k):return np.conj(psi(k,a,c))*psi(k,A,C)
    return quad(lambda k:integrand(k).real,0,np.inf,epsabs=1e-12)[0]+1j*quad(lambda k:integrand(k).imag,0,np.inf,epsabs=1e-12)[0]
def overlap(a,c,A,C):
    return rate**n/(a*A)**(n/2)/(1/a+1/A-1j*(C/A-c/a))**n
for a,c,A,C in [(1,0,2,.7),(.4,-1,1.8,2),(1.5,2,.9,-.3),(2,1,2,1)]:
    near(overlap_quad(a,c,A,C),overlap(a,c,A,C),2e-11)
rows=[]
for a,c in [(1,0),(2,3),(.4,-1)]:
    for s,t,dtheta in [(1,0,0),(0,1,0),(0,0,1),(1,1,-2),(.3,-.4,.2)]:
        expected=s*s+t*t+(dtheta+2*s)**2
        vals=[]
        for eps in [1e-3,5e-4,2.5e-4]:
            chord=[]; phase=[]
            for e in [eps,-eps]:
                A=a*math.exp(t*e); C=c*math.exp(t*e)+s*e
                z=overlap(a,c,A,C)
                pair=(np.exp(1j*dtheta*e)*z+np.exp(-1j*dtheta*e)*np.conj(z))/2
                chord.append((1-abs(pair)**2)/eps**2)
                phase.append(np.angle(z))
            val=sum(chord)/2; berry=(phase[0]-phase[1])/(2*eps)
            vals.append(val)
        near(vals[-1],expected,2e-5)
        near(berry,2*s,2e-6)
        rows.append(dict(a=a,c=c,s=s,t=t,dtheta=dtheta,expected=expected,values=vals,berry=berry))
print(json.dumps(dict(symbolic_checks=symbolic,numerical_checks=numerical,max_comparison_residual=max_residual,versions=dict(sympy=sp.__version__,numpy=np.__version__,scipy=scipy.__version__),metric=rows),indent=2))

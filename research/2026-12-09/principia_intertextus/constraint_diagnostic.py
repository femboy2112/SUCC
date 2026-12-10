"""Floating ODE cross-check, not an interval certificate or evolution of spacetime."""
from fractions import Fraction as F
import json
import numpy as np
import scipy
from scipy.integrate import solve_ivp
r=2; c=r*(r-1); h=r-.5; beta=1/148; kappa=3/7; lam=-.4
H=np.eye(3)+(3*np.eye(3)-np.ones((3,3)))/3
rhoH=np.sqrt(beta*h); lo=.15; hi=1.25
centers=.2+.08*np.arange(1,7); width=.03
assert lo>rhoH and centers[0]-width>lo and centers[-1]+width<hi
R=F(0); coeff=[]
for n in range(1,7):
    a=15*(F(4,8*n-7)-F(2,8*n-4)); b=15*(-F(1,8*n-3)-F(1,8*n-2))
    R=16*R+a+b; coeff.append([R/16**n,a,b])
coeff0=np.array(coeff,dtype=float)
def geom(rho):
    y=rho*rho/beta; D=y*y-c
    f0=beta*y*(y-h)/(2*D)
    f0p=(h*y*y-2*c*y+h*c)*rho/D**2
    A0=(y*y+c)/(rho*D)
    return f0,f0p,A0,np.sqrt(D/y)
def pulseC(rho,coeffs):
    z=(rho-centers)/width; ix=np.flatnonzero(np.abs(z)<1)
    if len(ix)==0:return 0.
    i=ix[0]; u=z[i]; deriv=np.exp(1-1/(1-u*u))*(-2*u/(1-u*u)**2)/width
    v=coeffs[i]*deriv
    return float(v@H@v)
def run(alpha,coeffs):
    def f_rhs(rho,x):
        f0,fp,A0,_=geom(rho); C=pulseC(rho,coeffs); da=kappa*rho*alpha**2*C/2
        return [fp+(1/rho+A0)*f0-(1/rho+A0+da)*x[0]]
    def m_rhs(rho,x):
        f0,_,A0,_=geom(rho); C=pulseC(rho,coeffs); da=kappa*rho*alpha**2*C/2
        return [-(A0+da)*x[0]+kappa*rho*rho*alpha**2*f0*C/4]
    t=np.linspace(lo,hi,2201); base=geom(lo)[0]
    opt=dict(method='Radau',rtol=2e-10,atol=1e-12,max_step=.004,t_eval=t)
    f1=solve_ivp(f_rhs,(lo,hi),[base],**opt); m1=solve_ivp(m_rhs,(lo,hi),[0.],**opt)
    assert f1.success and m1.success
    ff=f1.y[0]; dm=m1.y[0]; f0,_,_,I=geom(t); err=np.max(np.abs(ff-(f0-2*dm/t)))
    assert err<2e-8 and np.min(ff)>0 and np.min(dm)>-1e-10
    assert np.max(ff-f0)<2e-8
    mask=t>centers[-1]+width+.02; tail=I[mask]*dm[mask]; spread=float(np.ptp(tail))
    assert spread<2e-8
    return dict(alpha=alpha,min_f=float(np.min(ff)),max_delta_m=float(np.max(dm)),end_delta_m=float(dm[-1]),crosscheck=float(err),tail_invariant_spread=spread)
base=[run(a,coeff0) for a in [0,.0005,.005,.02]]
alt=coeff0.copy();alt[:,0]+=1/17
changed=run(.02,alt); reversed_=run(.02,-coeff0)
assert abs(changed['end_delta_m']-base[-1]['end_delta_m'])>1e-9
assert reversed_==base[-1]
print(json.dumps(dict(status='PASS',scope='floating constraint ODE diagnostics, not rigorous enclosures',scipy=scipy.__version__,r=r,beta=beta,coefficients=[[str(x) for x in row] for row in coeff],base=base,changed_seed=changed,sign_reverse_same=reversed_==base[-1]),indent=2))

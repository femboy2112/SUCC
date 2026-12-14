"""Independent symbolic PONTIS constraints and finite radial response diagnostic.
No actual escape seed or zeta zero inputs. Floating ODE diagnostics are not intervals.
"""
import json
import numpy as np
import sympy as S
from scipy.integrate import solve_ivp

def symbolic():
    y,c,h,b,k,q,La=S.symbols('y c h b k q La', positive=True)
    D=y*y-c; F=2*(y-h); r2=b*y
    K=(y*y+c)/(2*k*y*y*D)
    Z=(b*y-b*b*c*h*y*y/D**2)/(k*q*q)
    V=(1/(2*b*y)-c*h/(2*D**2)-y*(y*y-2*c)/D**2-La)/k
    rp2=r2*F/(4*D)
    rpp_over_r=-F*(y*y+c)/(4*D**2)+y/(2*D)
    rho=K*F*y*y/(2*D)+V+Z*q*q/(2*r2**2)
    R3=2*(1-rp2)/r2-4*rpp_over_r
    assert S.simplify(R3-2*La-2*k*rho)==0
    # The spherically reduced KG equation in arbitrary smooth A,R.
    t,x=S.symbols('t x',real=True); R=S.Function('R')(t,x); A=S.Function('A')(t,x)
    psi=S.Function('psi')(t,x); mu=S.symbols('mu',positive=True); phi=psi/R
    kg=S.diff(phi,t,2)-S.diff(phi,x,2)+2*S.diff(R,t)/R*S.diff(phi,t)-2*S.diff(R,x)/R*S.diff(phi,x)+A*mu**2*phi
    assert S.simplify(R*kg-(S.diff(psi,t,2)-S.diff(psi,x,2)+(A*mu**2-(S.diff(R,t,2)-S.diff(R,x,2))/R)*psi))==0
    # Radial null dust: gradient U or V is affinely geodesic; weighted current divergence vanishes.
    u,v,theta=S.symbols('u v theta',real=True); Ar=S.Function('a')(u,v); Rr=S.Function('r')(u,v)
    w=S.Function('w')(v); density=Ar*Rr**2*S.sin(theta)/2
    assert S.simplify(S.diff(density*(-2/Ar)*w/Rr**2,u))==0
    w2=S.Function('z')(u)
    assert S.simplify(S.diff(density*(-2/Ar)*w2/Rr**2,v))==0
    # Exact throat response with additional positive density eps.
    eps=S.symbols('eps',nonnegative=True)
    # r''/r = (1-r'^2)/(2 r^2) - (Lambda+kappa rho)/2.
    assert S.simplify((1/(2*r2)-(La+k*(rho+eps))/2).subs(y,h).subs(c,h*h-S.Rational(1,4))-(2*h-k*eps/2))==0
    return {'hamiltonian_background':1,'kg_reduction':1,'null_current_divergence':2,'throat_response':1}

def diagnostic():
    h=1.5;c=2.;beta=.01;kappa=1.;r0=np.sqrt(beta*h)
    L=.20
    # Odd z=sqrt(Y-h) on proper distance solves a nonsingular equation.
    zz=solve_ivp(lambda l,z:(h+z*z)/np.sqrt(2*((h+z*z)**2-c)),[0,L],[0.],rtol=2e-12,atol=1e-13,dense_output=True)
    def data(l):
        z=float(zz.sol(abs(l))[0]);Y=h+z*z;D=Y*Y-c;F=2*z*z
        K=(Y*Y+c)/(2*Y*Y*D);Z=beta*Y-beta**2*c*h*Y*Y/D**2
        V=1/(2*beta*Y)-c*h/(2*D**2)-Y*(Y*Y-2*c)/D**2
        return Y,K,Z,V,F*Y*Y/D
    def solve(eps):
        def rhs(l,state):
            r,v=state;Y,K,Z,V,Yp2=data(l)
            extra=eps*np.exp(-(l/.08)**2)
            rho=K*Yp2/2+V+Z/(2*r**4)+extra
            return [v,(1-v*v)/(2*r)-kappa*r*rho/2]
        return solve_ivp(rhs,[0,L],[r0,0],rtol=1e-10,atol=1e-12,dense_output=True,max_step=.003)
    grid=np.linspace(0,L,501);base=solve(0);exact=np.sqrt(beta*(h+zz.sol(grid)[0]**2))
    err=float(np.max(abs(base.sol(grid)[0]-exact)));assert err<1e-8
    rows=[]
    for eps in [.05,.2,.8]:
        q=solve(eps); rr=q.sol(grid)[0];delta=float(rr[-1]-exact[-1]);assert q.success and rr.min()>0 and delta<0
        rows.append({'added_density_at_throat':eps,'throat_rpp_over_r':2*h-eps/2,'delta_radius_at_L':delta,'min_radius':float(rr.min())})
    return {'params':{'h':h,'c':c,'beta':beta,'L':L},'baseline_max_error':err,'perturbations':rows}

if __name__=='__main__':
    print(json.dumps({'symbolic':symbolic(),'diagnostic':diagnostic()},indent=2))

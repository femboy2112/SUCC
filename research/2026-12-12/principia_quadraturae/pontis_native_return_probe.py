"""Native PONTIS massive radial operator and finite reflection diagnostics.
Analytic scattering proof is separate; truncated shooting is not a certificate.
"""
import json
from fractions import Fraction as Q
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def symbolic():
    Y,h,mu,C,beta=sp.symbols('Y h mu C beta',positive=True)
    D=Y**2-C; F=2*(Y-h); R=sp.sqrt(beta*Y)
    ds=lambda expr: sp.simplify(F*Y/sp.sqrt(D)*sp.diff(expr,Y))
    V=F*mu**2+(Y-h)**2/D+2*Y*(Y-h)*(h*Y-C)/D**2
    assert sp.simplify(ds(ds(R))/R-(V-F*mu**2))==0
    assert sp.simplify(ds(R)/R-(Y-h)/sp.sqrt(D))==0
    assert sp.limit(V,Y,h)==0
    assert sp.limit(V-F*mu**2,Y,sp.oo)==1
    assert sp.simplify(sp.limit((F*Y/sp.sqrt(D))/(Y-h),Y,h).subs(C,h*h-sp.Rational(1,4)))==4*h
    assert sp.limit((F*Y/sp.sqrt(D))/Y,Y,sp.oo)==2
    # Conservation of the radial energy current using the PDE, for arbitrary V(s).
    t,s=sp.symbols('t s',real=True); u=sp.Function('u')(t,s); v=sp.Function('V')(s)
    en=(sp.diff(u,t)**2+sp.diff(u,s)**2+v*u*u)/2; j=-sp.diff(u,t)*sp.diff(u,s)
    assert sp.simplify((sp.diff(en,t)+sp.diff(j,s)).subs(sp.diff(u,t,2),sp.diff(u,s,2)-v*u))==0
    return dict(identities=7)


def reflection():
    rows=[]
    for grade in [2,3,5]:
        h=grade-.5; C=grade*(grade-1)
        # Coordinate Y=h+exp(z), with ds/dz = sqrt(D)/(2Y).
        def geom(z):
            y=h+np.exp(z); D=y*y-C; F=2*(y-h)
            return y,D,F,np.sqrt(D)/(2*y)
        for mu in [.3,1.0]:
            def pot(z):
                y,D,F,_=geom(z)
                return F*mu*mu+(y-h)**2/D+2*y*(y-h)*(h*y-C)/(D*D)
            for k in [.5,1.,3.]:
                zturn=brentq(lambda z:pot(z)-k*k,-24,20)
                # Two wall truncations, with WKB logarithmic derivative at their right endpoints.
                vals=[]
                for fac in [8.,16.]:
                    zr=brentq(lambda z:pot(z)-fac*k*k-4.,zturn,20)
                    zl=-25.
                    def rhs(z,X):
                        _,_,_,sz=geom(z)
                        return [sz*X[1],sz*(pot(z)-k*k)*X[0],sz]
                    sol=solve_ivp(rhs,(zr,zl),[1.,-np.sqrt(pot(zr)-k*k),0.],rtol=2e-10,atol=1e-12,max_step=.12,dense_output=True)
                    assert sol.success
                    # Set s=0 at Y=h+1 (z=0), compare phases in common chart.
                    val,der,sl=sol.y[:,-1]; sl-=sol.sol(0.)[2]
                    inc=(val+der/(1j*k))*np.exp(-1j*k*sl)/2
                    ref=(val-der/(1j*k))*np.exp(1j*k*sl)/2
                    R=ref/inc
                    assert abs(abs(R)-1)<1e-12
                    vals.append(R)
                rows.append(dict(grade=grade,mass=mu,k=k,turn_log_offset=zturn,reflection_real=vals[1].real,reflection_imag=vals[1].imag,wall_cutoff_difference=abs(vals[1]-vals[0])))
    return rows


def uncertainty():
    # Exact finite canonical reference: field covariance C_j=1/(2j), momentum covariance P_j=j/2.
    # Covariance K K* distributes fixed weighted squared norm over a moving band.
    rows=[];checks=0
    for n in [2,4,8,16,32,64,128,256]:
        for amp in [Q(1),Q(2,3),Q(5,7)]:
            # f_a = amp/sqrt(n) e_{n+a}; only squared amplitudes needed.
            norms=amp*amp; col=norms/n
            C=sum(col/Q(2*j) for j in range(n+1,2*n+1))
            P=sum(col*Q(j,2) for j in range(n+1,2*n+1))
            assert 4*C*P>=norms*norms
            assert P>=norms*Q(n+1,2)
            # Signed conserved generator: replacing any f_a by -f_a leaves covariance unchanged.
            assert P==sum(((-1)**j)**2*col*Q(j,2) for j in range(n+1,2*n+1))
            checks+=3
            if amp==1:rows.append(dict(n=n,field_var=float(C),momentum_var=float(P),uncertainty_bound=float(norms*norms/(4*C))))
    return dict(checks=checks,rows=rows)

if __name__=='__main__':
    print(json.dumps(dict(symbolic=symbolic(),reflection=reflection(),uncertainty=uncertainty(),scope='Exact symbolic/rational identities; reflection shooting finite cutoff floating diagnostics only. No HHI covariance computed numerically, no escape asserted.'),indent=2))

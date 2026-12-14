"""UT calibration. Symbolic laws and floating Volterra front, not a QFT entropy simulation."""
from fractions import Fraction as Q
import json
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp, cumulative_simpson
from scipy.special import expit
from numpy.polynomial.legendre import leggauss


def exact():
    b,r,m,K,L,w=sp.symbols("b r m K L w", positive=True)
    front=lambda x: (b/2+x*b*m*K+x*x*w)**2
    for gain in (0,L):
        est=((1+gain*r)**2*front(2*r)-front(r))/(4*r*m*front(r))
        assert sp.simplify(sp.limit(est,r,0)-K-gain/(2*m))==0
    # Distinct grades, masses and metric parameters with exact algebraic reconstruction.
    count=0
    for d in (2,3,7,13):
        h=sp.Rational(2*d-1,2)
        c=d*(d-1)
        for mu in (1,sp.Rational(2,3)):
            for a in (1,2,9):
                beta=1/(a*(16*c*h*h+4))
                for den in (2,19,103):
                    y=h+sp.Rational(1,den)
                    D=y*y-c
                    f=2*(y-h)
                    vs=f*mu**2+(y-h)**2/D+2*y*(y-h)*(h*y-c)/D**2
                    dip=vs+2*f/(beta*y)
                    angular=(dip-vs)/2
                    diff=(2*h/(beta*y**2))*f*y/sp.sqrt(D)
                    Y=sp.sqrt(c+(2*h*angular/diff)**2)
                    assert Y==y and 2*(Y-h)/angular==beta*y
                    assert (dip-vs)>0 and 2*(Y-h)/(2*angular)!=beta*y
                    count+=1
    p=Q(1,4)
    assert 1-3*p==p and p-2*Q(1,16)==Q(1,8)
    return count


def inverse(grade,mass,beta,y0,step,width,na):
    # Use x=log(Y-h) as the spectral ruler for the forward PDE only.
    h=grade-.5
    c=grade*(grade-1)
    rhs=lambda s,x: 2*(h+np.exp(x))/np.sqrt(.25+2*h*np.exp(x)+np.exp(2*x))
    opts=dict(rtol=1.e-12,atol=1.e-13,dense_output=True,method="DOP853")
    x0=[np.log(y0-h)]
    neg=solve_ivp(rhs,[0,-14],x0,**opts)
    pos=solve_ivp(rhs,[0,1],x0,**opts)
    def V(s,ell):
        x=np.empty(s.shape)
        for mask,sol in [(s<=0,neg),(s>0,pos)]:
            if np.any(mask): x[mask]=sol.sol(s[mask].ravel())[0]
        z=np.exp(x)
        y=h+z
        D=.25+2*h*z+z*z
        return 2*mass**2*z+z**2/D+2*y*z*(h*z+.25)/D**2+ell*(ell+1)*2*z/(beta*y)

    # Integrate the exact UT-01 characteristic rectangle via six Picard steps.
    # Template has left half plateau on [0,1/2], symmetric smooth step on [1/2,1].
    xs,ws=leggauss(14)
    u=np.r_[(xs+1)/4,(xs+3)/4]
    t=2*u[14:]-1
    shape=np.r_[np.ones(14),expit(1/t-1/(1-t))]
    weights=np.tile(ws/4,2)*shape
    m=weights.sum()
    assert abs(m-.75)<1.e-13
    def D(v,r,ell):
        y=v-u*r
        a=np.linspace(0,24,na)
        b=np.linspace(0,1,9)
        Vab=V(y[:,None,None]+(r*u[:,None,None]*b[None,:,None]-a[None,None,:])/2,ell)
        R=.5
        for _ in range(6):
            A=cumulative_simpson(Vab*R,x=a,axis=2,initial=0)
            integral=cumulative_simpson(A,x=b,axis=1,initial=0)
            R=.5-.25*(r*u[:,None,None])*integral
        K=-.25*cumulative_simpson(Vab[:,-1,:]*R[:,-1,:],x=a,axis=1,initial=0)[:,-1]
        gain=lambda s: (1+.2*ell)*np.exp(.16*s)
        return (.5*gain(v)+r*np.dot(weights,K*gain(y)))**2
    def diff(v):
        out=[]
        for ell in (0,1):
            first=D(v,width,ell)
            out.append((D(v,2*width,ell)-first)/(4*width*m*first))
        return out[1]-out[0]
    left,center,right=[diff(x) for x in (-step,0,step)]
    angular=-(right-left)/step
    derivative=-2*(right-2*center+left)/step**2
    Y=np.sqrt(c+(2*h*angular/derivative)**2)
    inferred=2*(Y-h)/(angular*Y)
    err=abs(inferred/beta-1)
    return dict(grade=grade,mu=mass,Y0=y0,beta=beta,width=width,step=step,na=na,
                recovered_Y=Y,recovered_beta=inferred,relative_beta_error=err)


if __name__=="__main__":
    rows=[]
    for family in [(2,1.,.01,1.62),(3,.55,.0015,2.54)]:
        for grid in [(.001,1.e-5,601),(.0005,2.5e-6,1201)]:
            rows.append(inverse(*family,*grid))
        assert rows[-1]["relative_beta_error"]<.01
    print(json.dumps(dict(exact=exact(),volterra=rows),indent=2,sort_keys=True))

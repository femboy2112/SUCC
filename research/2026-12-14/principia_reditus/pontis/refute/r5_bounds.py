# Dense scan of XP-05a two-sided bound and XP-05b pointwise lower bound, independent solver.
import subprocess, numpy as np, mpmath as mp
from scipy.integrate import quad
from scipy.optimize import brentq
def run(d,mu,l,w):
    o=subprocess.run(["./tau",str(d),str(mu),str(l),repr(float(w)),"300"],capture_output=True,text=True,check=True).stdout
    return float(o.split("delta=")[1].split()[0]), float(o.split("tau=")[1].split()[0])
def geo(d,mu,l):
    h=d-.5;C=h*h-.25;beta=1/(16*C*h*h+3);L=l*(l+1)
    V=lambda e:(lambda y,D:2*e*(mu*mu+L/(beta*y))+e*e/D+2*y*e*(h*e+.25)/D**2)(h+e,e*e+2*h*e+.25)
    dsde=lambda e: np.sqrt(e*e+2*h*e+.25)/(2*(h+e)*e)
    sC=np.sqrt(C);Ka=np.arccosh(h/sC)/2+sC*np.arccos(sC/h)/(2*h)+np.log(4*h)/(4*h)
    def s(e):
        y=h+e;D=e*e+2*h*e+.25
        return (h*np.arccosh(y/sC)+sC*np.arccos(sC/y)-.5*np.log((.25+h*e+np.sqrt(D)/2)/e))/(2*h)-Ka
    return V,dsde,s
worst_lo=worst_hi=worst_b=1e9; n=0;nb=0
for d in (2,3,5):
  for mu in (0.3,1.0):
    for l in (0,1):
      V,dsde,s=geo(d,mu,l)
      for w in np.geomspace(0.02,60,70):
        et=brentq(lambda e:V(e)-w*w,1e-300,1e12)
        st=s(et)
        # I_t = int V ds = int V dsde de ; substitute e=exp(z)
        It=quad(lambda z: V(np.exp(z))*dsde(np.exp(z))*np.exp(z),-200,np.log(et),limit=400,epsabs=1e-13,epsrel=1e-12)[0]
        de,ta=run(d,mu,l,w)
        lo=np.pi+2*w*st-2*It/w; hi=2*np.pi+2*w*st
        worst_lo=min(worst_lo,de-lo); worst_hi=min(worst_hi,hi-de); n+=1
        for eta in (0.05,0.2,0.5,0.8,0.95):
            eb=brentq(lambda e:V(e)-w*w*(1-eta),1e-300,et)
            Ib=quad(lambda z: V(np.exp(z))*dsde(np.exp(z))*np.exp(z),-200,np.log(eb),limit=400,epsabs=1e-13,epsrel=1e-12)[0]
            bound=2*s(eb)-2*Ib/w**2-1/np.sqrt(w*w-V(eb))
            worst_b=min(worst_b,ta-bound); nb+=1
print(f"XP-05a: {n} points, min(delta-lower)={worst_lo:.4g}, min(upper-delta)={worst_hi:.4g}")
print(f"XP-05b: {nb} points, min(tau-bound)={worst_b:.4g}")

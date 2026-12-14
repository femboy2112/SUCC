# Counterexample to the universality of "the return drops out of Cov(dg)" (MANUSCRIPT XP-07(iii) as used in Sec.5 2(a)).
# Observable: passive LTI point probe X(t) of the free-region field at s_c, which sees incident n(t-s_c) AND returned (Un)(t+s_c).
# PSD_X = N(w)|1+R(w)e^{-2iws_c}|^2.  Compare: no return (absorber) PSD_X = N; return R; return -R (another lossless all-pass).
import subprocess, numpy as np, mpmath as mp, sys
sig=0.05; sc=-3.0
# Gaussian stationary noise, normalized so Var_N=(1/2pi)int N dw = 1
N=lambda w: np.sqrt(2*np.pi)/sig*np.exp(-w**2/(2*sig**2))
# (1) exact Dirichlet-form all-pass R=-exp(2iw s*) : closed form Var = 2(1-exp(-2 sig^2 d^2)), d=s*-sc
sstar=0.4090559573  # manuscript s_* (d=2,mu=0.3,l=0); our solver: tau(0.01)/2 ~ s_* to 1e-4
d=sstar-sc
print("exact mirror form: Var_with_R =",2*(1-mp.e**(-2*sig**2*d**2)),"  Var_with_-R =",2*(1+mp.e**(-2*sig**2*d**2)),"  Var_no_return = 1")
# (2) native R from the independent C solver (d=2, mu=0.3, l=0)
ws=np.linspace(0,8*sig,161)[1:]
dl=[]
for w in ws:
    out=subprocess.run(["./tau","2","0.3","0",repr(float(w)),"400"],capture_output=True,text=True,check=True).stdout
    dl.append(float(out.split("delta=")[1].split()[0]))
dl=np.array(dl); ws=np.concatenate([[0.0],ws]); dl=np.concatenate([[np.pi],dl])  # R(0)=-1 (XP-03a)
fac=2+2*np.cos(dl-2*ws*sc)
from scipy.integrate import simpson
var_R  = simpson(N(ws)*fac,x=ws)/np.pi          # (1/2pi) int over R = (1/pi) int_0^inf (even)
var_mR = simpson(N(ws)*(4-fac),x=ws)/np.pi
var_0  = simpson(N(ws),x=ws)/np.pi
tail=float(mp.erfc(8/mp.sqrt(2)))
print(f"native R : Var_with_R={var_R:.6f}  Var_with_-R={var_mR:.6f}  Var_no_return={var_0:.6f}  (Gaussian tail beyond 8sig ~{tail:.1e})")
print(f"native |1+R e^(-2iws_c)|^2 at w=0,{ws[1]:.4f},{ws[40]:.3f}: {fac[0]:.3e} {fac[1]:.3e} {fac[40]:.3e}")
print("RESULT: return reduces point-probe variance by factor", round(var_0/var_R,2), "vs no return; R vs -R differ by", round(var_mR/var_R,1),"x")

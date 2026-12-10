"""Floating diagnostic only: two ODE formulations of the native outgoing null constraint.
The paper comparison theorem, not these tolerances, certifies the general result.
"""
from fractions import Fraction as Q
import json, math
import numpy as np
from scipy.integrate import solve_ivp, quad

rank=2; c=rank*(rank-1); h=rank-.5
beta=1/148; kap=3/7; y0=2.; a,b=0.,1.
E=.0002; ns=list(range(16,20)); width=.15

def force(n):
    return 15*(Q(4,8*n-7)-Q(2,8*n-4)-Q(1,8*n-3)-Q(1,8*n-2))

def phase(n):
    g=force(n)
    return (15*g/2+Q(n,2))%1

angles=[2*math.pi*float(phase(n)) for n in ns]
starts=[.05+.22*i for i in range(len(ns))]

def bump(t):
    return math.exp(-1/(t*(1-t))) if 0<t<1 else 0.

norm=quad(bump,0,1,epsabs=1e-14)[0]

def pulse(v,i):
    return bump((v-starts[i])/width)/(norm*width)

def Y(y): return y/math.sqrt(y*y-c)
def rho0(y): return math.sqrt(beta*y)
def q(y): return (y*y+c)/(4*(y*y-c)**2)

def solve(alpha, zero=False):
    p=[0. if zero else (1+math.cos(t-alpha))/2 for t in angles]
    def L(v): return E/(4*math.pi)*sum(p[i]*pulse(v,i) for i in range(len(ns)))
    def direct(v,z):
        y,r,rp=z
        return [Y(y),rp,-q(y)*r-kap*L(v)/(2*r)]
    def ratio(v,z):
        y,w,P,M,I=z
        r2=beta*y
        return [Y(y),P/r2,-kap*L(v)/(2*w),L(v),M/r2]
    opts=dict(rtol=2e-11,atol=2e-13,max_step=.003,dense_output=True)
    initial=rho0(y0)
    d=solve_ivp(direct,(a,b),[y0,initial,initial/(2*math.sqrt(y0*y0-c))],**opts)
    s=solve_ivp(ratio,(a,b),[y0,1.,0.,0.,0.],**opts)
    assert d.success and s.success
    t=np.linspace(a,b,501)
    yd,rd,_=d.sol(t); ys,w,P,M,I=s.sol(t)
    err=float(np.max(np.abs(rd/np.sqrt(beta*yd)-w)))
    assert err<2e-9
    assert kap*I[-1]<.5
    assert np.min(w)>0.5
    assert np.max(w-(1-kap*I/2))<2e-9
    assert np.max((1-kap*I)-w)<2e-9
    deposited=4*math.pi*M[-1]
    assert abs(deposited-E*sum(p))<2e-10
    if zero: assert np.max(np.abs(w-1))<2e-9
    return dict(reference=alpha,zero_flux=zero,probabilities=p,calibrated_flux=deposited,ratio_end=float(w[-1]),kappa_I=float(kap*I[-1]),max_formulation_difference=err,finite_bound_check='PASS (floating)')

rows=[solve(alpha) for alpha in (0.,math.pi,math.pi/2,3*math.pi/2)]
rows.append(solve(0.,True))
assert abs((rows[0]['calibrated_flux']-rows[1]['calibrated_flux'])/E-sum(math.cos(t) for t in angles))<1e-6
assert abs((rows[2]['calibrated_flux']-rows[3]['calibrated_flux'])/E-sum(math.sin(t) for t in angles))<1e-6
print(json.dumps(dict(status='PASS',scope='floating ODE diagnostic only, not interval certificate or full PDE evolution',rank=rank,beta=beta,kappa=kap,excitation_flux=E,source_clocks=ns,exact_phase_arguments=[str(phase(n)) for n in ns],rows=rows),indent=2))

"""Focused numerical/rational checks for anchored native spectral geometry.
Run: python probe.py. Requires NumPy and SciPy. Numerical checks are not proofs.
"""
from fractions import Fraction as F
from math import lcm, pi
import json
import numpy as np
from scipy.integrate import quad

b = 16
L = 4096
checks = 0

def check(condition, label):
    global checks
    assert condition, label
    checks += 1

def cofactor_tape(nmax, mutant=False):
    U, H, out = F(0), 1, {}
    for n in range(1, nmax+1):
        r = F(4, 8*n-7)-F(2, 8*n-4)-F(1, 8*n-3)-F(1, 8*n-2)
        if mutant:
            r += F(2, 8*n-3)  # reverse third pole sign
        U = (b*U+r) % 1
        H = lcm(H, 3, 2*n-1)
        v = F((H*U).__floor__(), H)
        check(v <= U < v+F(1,H), 'cofactor floor')
        out[n] = v
    return out

def B2(x):
    x %= 1
    return x*x-x+F(1,6)

def exact_norm(cloud, kind):
    s = F(0)
    for x in cloud:
        for y in cloud:
            z = (x-y) % 1
            if kind == 'green':
                s += (B2(z)-B2(b*z)/b**2)/2
            else:
                s += (b*max(F(0),1-b*min(z,1-z))-1)/2
    return s/len(cloud)**2

ks = np.arange(1,L+1,dtype=float)
mask = ks % b != 0
ks = ks[mask]

def spectrum(cloud,kind):
    # Reduce exact phases before floating conversion to avoid large-angle loss.
    # Independent norm check uses rational pair kernels, not this Fourier loop.
    modes = ks.astype(int)
    coeff = np.zeros(len(ks),complex)
    for x in cloud:
        coeff += np.exp(-2j*pi*np.array([float((int(k)*x)%1) for k in modes]))
    coeff /= len(cloud)
    if kind == 'green':
        return coeff/(np.sqrt(2)*pi*ks)
    return coeff*np.sinc(ks/b)

def moments(a,t):
    w = np.abs(a)**2*np.exp(-2*t*ks)
    s0,s1,s2 = w.sum(),np.dot(ks,w),np.dot(ks**2,w)
    Z=1+s0
    m=s1/Z
    V=s2/Z-m*m
    return Z,m,V,s2

def direct_pair(a,t,x,theta):
    k=np.r_[0.,ks]
    q=np.r_[1.+0j,a*np.exp((-t+1j*x)*ks)]
    q/=np.linalg.norm(q)
    m=np.dot(k,np.abs(q)**2)
    qt=-(k-m)*q
    qx=1j*k*q
    ep=np.exp(1j*theta)/np.sqrt(2)
    em=np.conj(ep)
    psi=np.r_[ep*q,em*np.conj(q)]
    ds=[np.r_[ep*qt,em*np.conj(qt)],np.r_[ep*qx,em*np.conj(qx)],np.r_[1j*ep*q,-1j*em*np.conj(q)]]
    D=np.column_stack(ds)
    Q=D.conj().T@D-np.outer(D.conj().T@psi,psi.conj()@D)
    return Q.real

source=cofactor_tape(255)
mutant=cofactor_tape(31,True)
clouds={f'BBP_{B}':[source[n] for n in range(B,2*B)] for B in (4,8,16,32,64,128)}
clouds.update({'lock':[F(0)],'false_friend':[F(1,15*b**n) for n in range(4,12)],'grid16':[F(j,b) for j in range(b)],'odd_grid17':[F(j,17) for j in range(17)],'third_pole_mutant_16':[mutant[n] for n in range(16,32)]})
rows=[]
for name,cloud in clouds.items():
    for kind in ('green','tent'):
        a=spectrum(cloud,kind)
        Z,m,V,s2=moments(a,0.)
        exact=exact_norm(cloud,kind)
        C=1/(2*pi*pi) if kind=='green' else b*b/(pi*pi)
        trunc=float(exact)-(Z-1)
        check(-1e-11<=trunc<=C/L+1e-11,'exact rational vs Fourier tail')
        if name=='grid16': check(exact==0,'exact primitive grid zero')
        if name=='lock': check(exact>0,'lock nonzero')
        # Integral t*V(t) on [0, infinity) with finite spectral cutoff.
        integral,err=quad(lambda t:t*moments(a,t)[2],0,np.inf,epsabs=2e-10,epsrel=2e-9,limit=150)
        diff=abs(4*integral-np.log(Z))
        check(diff<2e-8,'curvature sum rule')
        z,mean,var,sec=moments(a,.07)
        check(var>=sec/z**2-1e-12,'anchor lower bound')
        G=direct_pair(a,.07,.31,.23)
        target=np.array([[var,0,0],[0,var+mean**2,mean],[0,mean,1]])
        metric_err=float(np.max(np.abs(G-target)))
        check(metric_err<1e-10,'direct pair QGT')
        eps=1e-5
        deriv=(moments(a,.07+eps)[1]-moments(a,.07-eps)[1])/(2*eps)
        check(abs(deriv+2*var)<1e-6*max(1,var),'Berry derivative')
        check(0<=z/Z<=1+1e-12,'filter success probability')
        rows.append(dict(cloud=name,kind=kind,exact_norm=float(exact),truncated_norm=float(Z-1),flux_over_pi=float(4*integral),sum_rule_error=float(diff),quad_error=float(err),pair_metric_error=metric_err,variance_t007=float(var)))
# Single primitive mode: bare normalized ray is a phase-only line; anchor detects it.
a=np.zeros(len(ks),complex);a[0]=1/3
z,m,v,s2=moments(a,.3)
check(v>0 and abs(v-s2/z**2)<1e-14,'anchored single mode')
# Direct rank-one Gram/area lower bound on arbitrary two-plane pullbacks.
rng=np.random.default_rng(87011)
for _ in range(256):
    u,w=rng.normal(size=(2,3))
    metric=np.array([[v,0,0],[0,v+m*m,m],[0,m,1]])
    determinant=(u@metric@u)*(w@metric@w)-(u@metric@w)**2
    bound=v*v*(u[0]*w[1]-u[1]*w[0])**2
    check(determinant>=bound-1e-10,'two-plane curvature inequality')
receipt=dict(status='focused finite numerical and exact rational checks; not root suite or proof',cutoff=L,assertions=checks,rows=rows,max_sum_rule_error=max(r['sum_rule_error'] for r in rows),max_pair_metric_error=max(r['pair_metric_error'] for r in rows))
print(json.dumps(receipt,indent=2))

"""Finite prime-tape and analytic coefficient diagnostics. No zeta zero inputs.
Floating-point diagnostic only; proof of the wavefront is analytic.
"""
import numpy as np
import mpmath as mp
from math import isqrt
import json

# Direct arithmetic finite cutoff, independent sieve of primes and powers.
N = 2**20
sieve = np.ones(N+1, dtype=np.bool_)
sieve[:2] = False
for p in range(2, isqrt(N)+1):
    if sieve[p]:
        sieve[p*p::p] = False
addr=[]; weights=[]
for p0 in np.nonzero(sieve)[0]:
    p=int(p0); z=p
    while z<=N:
        addr.append(z); weights.append(np.log(p)/z**2/3)
        z*=p
order=np.argsort(addr)
addr=np.array(addr, dtype=np.int64)[order]
weights=np.array(weights)[order]
x=np.log(addr.astype(float)); X=1.5*x
# Reverse Bessel coefficients c_n: recurrence of the reverse Bessel polynomials
# theta_0=1, theta_1=x+1, theta_(n+1)=(2n+1)theta_n+x² theta_(n-1).
# Normalize by 2^n n!, so c_(n+1)=(2n+1)/(2(n+1))c_n+x²/[4n(n+1)]c_(n-1).
cprev=np.ones_like(X); c=(X+1)/2
rows=[]
for n in range(1,33):
    if n in (1,2,4,8,12,16,24,32):
        w=weights*c; mass=float(np.sum(w)); pole=0.5*(9/8)**n
        rows.append(dict(n=n,cutoff=N,partial_mass=mass,pole_mass=pole,
                         partial_to_pole=mass/pole,conditional_log_address_mean=float(np.sum(x*w)/mass),
                         below_exp_half_order_fraction_of_pole=float(np.sum(w[x<=n/2])/pole),
                         predicted_full_mean=(n+1)/2))
    cprev,c=c,(2*n+1)*c/(2*(n+1)) + X*X*cprev/(4*n*(n+1))

# Analytic Cauchy coefficient extraction from the original zeta log derivative
# on a disk where Re(s)>1, including tilt. This numerical method uses no zeros.
# Sample radius .72, sufficiently below the pole for all three real tilts.
# Finite DFT alias and floating point not interval certified.
mp.mp.dps=36
radius=mp.mpf('0.72'); M=192
orders=[0,1,2,4,8,12,16,24,32,48]
coeff=[]
for tilt in [mp.mpf('-0.05'),mp.mpf('0'),mp.mpf('0.05')]:
    vals=[]
    # Conjugate reflection reduces the independent evaluations to M/2+1.
    for j in range(M//2+1):
        v=radius*mp.exp(2j*mp.pi*j/M)
        z=mp.mpf('1.5')*mp.sqrt(1-v); s=mp.mpf('0.5')+z-tilt
        assert mp.re(s)>1
        vals.append(-mp.zeta(s,derivative=1)/mp.zeta(s)/(2*z))
    r0=1-(mp.mpf('0.5')+tilt)**2/mp.mpf('2.25')
    for n in orders:
        total=mp.re(vals[0]+(-1)**n*vals[-1])+2*sum(mp.re(vals[j]*mp.exp(-2j*mp.pi*j*n/M)) for j in range(1,M//2))
        b=total/(M*radius**n)
        pred=1/(mp.mpf('2.25')*r0**(n+1))
        coeff.append(dict(tilt=str(tilt),n=n,coefficient=mp.nstr(b,18),pole_prediction=mp.nstr(pred,18),ratio=mp.nstr(b/pred,18)))
print(json.dumps(dict(tape_cutoff=N,prime_power_addresses=len(addr),partial_diagnostics=rows,cauchy_radius=str(radius),cauchy_samples=M,precision_dps=mp.mp.dps,analytic_coefficient_diagnostics=coeff,scope='Numerical diagnostics only; no zero inputs; direct finite tape is truncated and normalized separately.'),indent=2))

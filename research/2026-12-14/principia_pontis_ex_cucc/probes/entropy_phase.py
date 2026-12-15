#!/usr/bin/env python3
"""Float/high precision diagnostics, not interval certification.
Independent finite Schmidt enumeration vs factorization vs phase derivative;
asymptotic zeta family and bit-stiffness (analytic prime-tail bound)."""
from itertools import product
import json, math
import mpmath as mp
import numpy as np

def prime_sieve(n):
    s=bytearray(b'\x01')*(n+1);s[:2]=b'\x00\x00'
    for k in range(2,math.isqrt(n)+1):
        if s[k]:s[k*k::k]=b'\x00'*((n-k*k)//k+1)
    return np.flatnonzero(np.frombuffer(s,dtype=np.uint8))
def h(p):
    if p==0 or p==1:return mp.mpf(0)
    return -p*mp.log(p)-(1-p)*mp.log1p(-p)

def finite(bank,beta):
    mp.mp.dps=50
    b=mp.mpf(beta)
    gs=[(2**j)*mp.log(p) for p in bank for j in range(3)]
    rs=[1/(1+mp.exp(b*g)) for g in gs]
    expected=sum(h(r) for r in rs)
    X=[]; W=[]
    for bits in product([0,1],repeat=len(gs)):
        E=sum(k*g for k,g in zip(bits,gs))
        X.append(E);W.append(mp.exp(-b*E))
    Z=sum(W);ws=[v/Z for v in W]
    independent=-sum(w*mp.log(w) for w in ws)
    mean=sum(w*x for w,x in zip(ws,X))
    var=sum(w*(x-mean)**2 for w,x in zip(ws,X))
    susceptibility=sum(g*g*r*(1-r) for g,r in zip(gs,rs))
    def chi(x):
        return sum(g*g*mp.exp(-x*g)/(1+mp.exp(-x*g))**2 for g in gs)
    integral=mp.quad(lambda t:t*chi(t),[b,b+1,b+5,b+25,mp.inf])
    assert abs(independent-expected)<mp.mpf('1e-40')
    assert abs(var-susceptibility)<mp.mpf('1e-40')
    assert abs(integral-independent)<mp.mpf('1e-40')
    # A finite one-wing interferometer at small phase, compare slope.
    t=mp.mpf('1e-6')
    a=sum(w*mp.exp(1j*t*x) for w,x in zip(ws,X))
    variance_from_phase=(1-abs(a)**2)/t**2
    assert abs(variance_from_phase-var)<mp.mpf('1e-8')
    dial=[]
    e=mp.mpf(b)*mean
    K=sum(b*g*r*(1-r)/(1-2*r) for g,r in zip(gs,rs))
    for lam in [mp.mpf('0'),mp.mpf('.01'),mp.mpf('.3'),mp.mpf('.7'),mp.mpf('1')]:
        x=lam*lam
        cap=sum(h(r)-h((1+mp.sqrt((1-2*r)**2+4*r*(1-r)*x))/2) for r in rs)
        assert x*e-mp.mpf('1e-45')<=cap<=x*expected+mp.mpf('1e-45')
        assert x*K-mp.mpf('1e-45')<=cap
        dial.append(dict(lambda_value=float(lam),capacity=float(cap),lower=float(x*e),upper=float(x*expected),tangent=float(x*K)))
    return dict(primes=bank,beta=str(b),schmidt_rank=len(ws),entropy=float(independent),
                same_marginal_coherence_dial=dial,coherence_second_order=float(K),
                summed_bond_entropy=float(expected),integrated_phase_susceptibility=float(integral),
                weighted_susceptibility=float(var),phase_finite_difference=float(variance_from_phase),
                entropy_error=float(abs(independent-integral)),
                variance_error=float(abs(var-susceptibility)))

def full_family():
    # Numerically evaluate the O(1) correction to 4 log zeta using primes <=P,
    # not a poorly converging direct prime sum near beta=1.
    P=100000; ps=prime_sieve(P); lp=np.log(ps.astype(float)); rows=[]
    for b0 in ["1.01","1.05","1.1","1.25","1.5","2","3","5","10"]:
        b=mp.mpf(b0); Z=mp.zeta(b); E=-mp.diff(mp.zeta,b)/Z
        chi=mp.diff(lambda x:mp.log(mp.zeta(x)),b,2)
        S=mp.log(Z)+b*E
        xf=np.exp(-float(b)*lp)
        corr=4*xf/(1+xf)**2+4*np.log1p(-xf)
        for j in range(1,8):
            y=xf**(2**j);corr+=4*y/(1+y)**2
        G=4*float(mp.log(Z))+float(np.sum(corr))
        # For x<=1/2, |whole correction per p|<=20x². 8th binary level tail.
        prime_tail_bound=20*P**(1-2*float(b))/(2*float(b)-1)
        bit_tail_bound=4*len(ps)*2**(-float(b)*256)/(1-2**(-float(b)*256))
        rows.append(dict(beta=b0,S=float(S),mean_log_n=float(E),clock_susceptibility=float(chi),
                         unweighted_bit_stiffness=G,analytic_truncation_bound=prime_tail_bound+bit_tail_bound,
                         S_over_bit_stiffness=float(S)/G,
                         pole_constant_rescaled=float((b-1)*S)))
    assert all(rows[i]['S']>rows[i+1]['S'] for i in range(len(rows)-1))
    return rows

def scaling_bounds():
    rows=[]
    for eps0 in ["0.1","0.01","0.001","0.0001"]:
        eps=mp.mpf(eps0);b=1+eps
        Z=mp.zeta(b);E=-mp.diff(mp.zeta,b)/Z
        # lambda² = epsilon * 2, so limit 2 nats; exact theorem provides brackets.
        x=2*eps
        rows.append(dict(epsilon=eps0,lambda_sq=float(x),
                        theory_lower=float(x*b*E),theory_upper=float(x*(b*E+mp.log(Z)))))
    return rows

def mixed_controls():
    # Independent block pinching on a finite positive mixed code.
    v=np.array([1,2,3,4],float);v/=np.linalg.norm(v)
    w=np.array([1,-2,0,1],float);w/=np.linalg.norm(w)
    A=.6*np.outer(v,v)+.4*np.outer(w,w)
    def entropy(A):
        l=np.linalg.eigvalsh(A);return -sum(x*math.log(x) for x in l if x>1e-14)
    coarse=A.copy();coarse[:2,2:]=0;coarse[2:,:2]=0
    fine=np.diag(np.diag(A))
    S0,S1,S2=map(entropy,[A,coarse,fine])
    drops=[S1-S0,S2-S1];assert min(drops)>0 and abs(sum(drops)-(S2-S0))<1e-14
    controls=[]
    for C in [0,.1,.25,.5,.75,1]:
        cap=float(mp.log(2)-h(mp.mpf((1+C)/2)))
        assert C*C/2-1e-14<=cap<=math.log(2)*C*C+1e-14
        controls.append(dict(C=C,phase_stiffness=C*C,entropic_cut=cap,teleportation_avg_fidelity=(2+C)/3))
    return dict(mixed_matrix=A.tolist(),pinch_increments=drops,total=S2-S0,balanced_controls=controls)

if __name__=='__main__':
    out=dict(status="numerical diagnostics passed; exact theorems separately in manuscript",
             finite_prime_banks=[finite([2,3],"1.3"),finite([2,3,5],"2.1"),finite([7,11],"1.05")],
             full_zeta_family=full_family(),double_scaling_numeric_theorem_bounds=scaling_bounds(),mixed_and_balanced=mixed_controls(),
             disclaimer="50-digit working precision and float prime-tail corrections; analytic truncation bound does not enclose machine rounding; no native metric response computed")
    print(json.dumps(out,indent=2))

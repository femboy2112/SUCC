#!/usr/bin/env python3
"""Exact finite-slot controls and finite precision completed-source activation diagnostic."""
import json
from fractions import Fraction as F
from math import factorial
import mpmath as mp
from theta_memory import Xi, K_n
mp.mp.dps=40

def distribution(qs):
    p=[F(1)]
    for q in qs:
        nxt=[F(0)]*(len(p)+1)
        for k,r in enumerate(p):
            nxt[k]+=r*(1-q);nxt[k+1]+=r*q
        p=nxt
    return p

def eval_poly(p,z): return sum(a*z**k for k,a in enumerate(p))
def main():
    # Exact finite independent-slot Palm/log-derivative identity.
    # Mutation: omitting one slot from the log derivative must be detected.
    qs=[F(1,7),F(2,9),F(3,11),F(5,13),F(7,19),F(11,23)]
    p=distribution(qs)
    assert sum(p)==1
    assert sum(k*a for k,a in enumerate(p))==sum(qs)
    for j in range(-6,7):
        z=F(j,10)
        den=eval_poly(p,z)
        num=sum(k*a*z**(k-1) for k,a in enumerate(p) if k)
        rhs=sum(q/(1-q+q*z) for q in qs)
        assert num==den*rhs
        assert num!=den*(rhs-qs[-1]/(1-qs[-1]+qs[-1]*z))
    # Two individually independent count laws can fail to glue even in finite degree.
    # Mixture of empty tape and two certain activations -> (1+z²)/2;
    # its adjacent degree-two discriminant is negative.
    a,b,c=F(1,2),F(0),F(1,2)
    assert b*b-4*a*c<0
    # Authentic source count coefficients, directly from positive moments.
    A=mp.mpf(9)/4
    denominator=Xi(mp.sqrt(A))
    def kernel(u): return sum(K_n(u,n) for n in range(1,7))
    coeff=[]
    for j in range(13):
        moment=mp.quad(lambda u:2*kernel(u)*u**(2*j),[0,mp.mpf('.5'),1,2,3])
        coeff.append(A**j*moment/(factorial(2*j)*denominator))
    assert all(p>0 for p in coeff)
    assert abs(sum(coeff)-1)<mp.mpf('1e-24')
    cmp=[]
    for z in [mp.mpf('0'),mp.mpf('.25'),mp.mpf('.8'),mp.mpf('1'),mp.mpf('-.75')]:
        expected=Xi(mp.sqrt(A*z))/denominator
        discrepancy=abs(sum(p*z**j for j,p in enumerate(coeff))-expected)
        assert discrepancy<mp.mpf('1e-24')
        cmp.append({"z":str(z),"pgf_residual":mp.nstr(discrepancy,10)})
    mean=sum(j*p for j,p in enumerate(coeff))
    target=mp.sqrt(A)/2*mp.diff(Xi,mp.sqrt(A))/denominator
    assert abs(mean-target)<mp.mpf('1e-23')
    # Analytical two-clock mixture control: compare actual value at explicit
    # fake nonreal root (not a zeta zero).
    w=mp.acosh(2)+1j*mp.pi
    fake_z=(w/mp.log(2))**2
    assert mp.im(fake_z)!=0
    assert abs((8+4*mp.cosh(mp.log(2)*mp.sqrt(fake_z)))/13)<mp.mpf('1e-35')
    return {"exact_finite_palm_checks":13,"omitted_slot_mutations_detected":13,
            "finite_mixture_discriminant":str(b*b-4*a*c),
            "source_working_digits":mp.mp.dps,"source_n_max":6,"source_u_max":3,
            "source_j_max":12,"coefficients":[mp.nstr(p,26) for p in coeff],
            "sum_residual":mp.nstr(abs(sum(coeff)-1),10),
            "mean":mp.nstr(mean,26),"mean_residual":mp.nstr(abs(mean-target),10),
            "pgf_checks":cmp,
            "scope":"Exact toy checks plus nonrigorous truncated theta quadrature. No zeta zero inputs."}
if __name__=="__main__": print(json.dumps(main(),indent=2))

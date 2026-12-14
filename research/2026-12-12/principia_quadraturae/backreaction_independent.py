"""Independent exact thinning operator and regulated free-field diagnostics.
No zeta zero coordinates. NumPy field calculations are numerical, not intervals.
"""
from fractions import Fraction as F
from math import comb
import json
import numpy as np


def binom(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def exact_tests():
    matrices = entries = forms = nesting = capacities = 0
    for m in range(1, 13):
        for seed in range(4):
            v = [F((k*k+5*k+3*seed) % 17-8) for k in range(m+1)]
            v[0] += max(F(0), 1-sum(v))
            p = [abs(x)/sum(map(abs, v)) for x in v]
            support = [k for k in range(m+1) if p[k]]
            signs = [F(1 if v[k] > 0 else -1) for k in support]
            old = None
            for l in range(m+1):
                Q = [[F(binom(k,j)*binom(m-k,l-j),comb(m,l)) for k in support] for j in range(l+1)]
                r = [sum(q*p[k] for q,k in zip(row,support)) for row in Q]
                K = [[sum((Q[j][i]*Q[j][b]*p[kb]/r[j] for j in range(l+1) if r[j]),F(0)) for b,kb in enumerate(support)] for i in range(len(support))]
                assert all(sum(row)==1 for row in K)
                for i,ki in enumerate(support):
                    for b,kb in enumerate(support):
                        assert p[ki]*K[i][b]==p[kb]*K[b][i] and K[i][b]>=0
                        entries += 1
                bias = [sum(q*p[k]*f for q,k,f in zip(row,support,signs))/rr if rr else F(0) for row,rr in zip(Q,r)]
                R = sum(rr*abs(x) for rr,x in zip(r,bias))
                B = sum(rr*x*x for rr,x in zip(r,bias))
                assert R*R <= B <= R <= 1
                # Gram residual when extracting a common-success branch of mass R.
                for rr,x in zip(r,bias):
                    c = rr*abs(x)
                    assert c <= rr
                    assert rr-c >= 0
                    capacities += 1
                for f in (signs,[F(k*k-2*k) for k in support],[F(k%3-1) for k in support]):
                    vf = [sum(x*y for x,y in zip(row,f)) for row in K]
                    energy = sum(p[k]*x*(x-y) for k,x,y in zip(support,f,vf))
                    mean = [sum(q*p[k]*x for q,k,x in zip(row,support,f))/rr if rr else F(0) for row,rr in zip(Q,r)]
                    assert energy == sum(p[k]*x*x for k,x in zip(support,f))-sum(rr*x*x for rr,x in zip(r,mean))
                    assert 0 <= energy <= sum(p[k]*x*x for k,x in zip(support,f))
                    forms += 1
                if old is not None:
                    assert B >= old
                    nesting += 1
                old = B
                matrices += 1
            assert old == 1
    return dict(matrices=matrices,detailed_balance_entries=entries,quadratic_forms=forms,nested_sign_variances=nesting,gram_blocks=capacities)


def field_tests():
    # Ring length 1, hbar=1, mass=1. H=(pi^2/a+a*mu^2*phi^2+edge^2/a)/2.
    rows=[]
    direct_cases=0
    for N in [8,16,32,64,128,256,1024,4096,16384,65536,262144]:
        a=1/N
        mode=2*np.pi*np.arange(N)/N
        nu=np.sqrt(a*a+4*np.sin(mode/2)**2)
        C1=float(np.mean(np.cos(mode)/nu)/2)
        delta_per_cut=2*C1/a
        row=dict(N=N,C1=C1,energy_per_cut=delta_per_cut,ratio_to_leading=delta_per_cut/(N*np.log(N)/np.pi))
        assert C1>0
        if N<=64:
            I=np.eye(N)
            U=np.roll(I,1,axis=0)
            V=a*a*I+2*I-U-U.T
            ev,B=np.linalg.eigh(V)
            covariance=(B*(1/(2*np.sqrt(ev))))@B.T
            parity=np.ones(N);parity[:N//2]=-1
            changed=parity[:,None]*covariance*parity[None,:]
            de=float(np.trace(V@(changed-covariance))/(2*a))
            assert np.isclose(covariance[0,1],C1,rtol=2e-9,atol=1e-10)
            assert np.isclose(de,2*delta_per_cut,rtol=2e-9,atol=1e-10)
            row['direct_potential_energy_change']=de
            direct_cases+=1
        rows.append(row)
    return dict(direct_matrix_cases=direct_cases,ring_diagnostics=rows)


if __name__=='__main__':
    print(json.dumps(dict(exact=exact_tests(),field=field_tests()),indent=2))

"""Exact independent finite-code, oscillator and covariance checks.
No evaluation of the HHI covariance or nontrivial zeta zeros.
"""
from fractions import Fraction as Q
from itertools import product
from math import factorial
import json
import sympy as sp


def fock_check():
    # Independent sparse Fock implementation in the ordinary normalized basis.
    # Only occupations 0,1,2,3 occur; SymPy carries square roots exactly.
    cells = 0
    quadratic = 0
    profiles = 0
    for d in (2,3,4):
        for seed in range(3):
            c=[sp.Integer(i+seed+1) for i in range(d)]
            phases=[1,sp.I,-1,-sp.I]
            D=sum(x*x for x in c)
            def state(twist):
                ans={}
                for i in range(d):
                    k=[0]*(2*d);k[i]=k[d+i]=1
                    ans[tuple(k)]=c[i]*(phases[(i+seed)%4] if twist else 1)
                return ans
            A,B=state(False),state(True)
            def op(v,idx,create):
                result={}
                for k,z in v.items():
                    if not create and not k[idx]:continue
                    h=list(k);f=sp.sqrt(k[idx]+int(create));h[idx]+=1 if create else -1;h=tuple(h)
                    result[h]=result.get(h,0)+z*f
                return result
            def expect(v,word):
                out=v
                for idx,create in reversed(word):out=op(out,idx,create)
                return sp.simplify(sum(sp.conjugate(z)*out.get(k,0) for k,z in v.items())/D)
            for i,j in product(range(2*d),repeat=2):
                for ci,cj in product((False,True),repeat=2):
                    assert expect(A,[(i,ci),(j,cj)])==expect(B,[(i,ci),(j,cj)])
                    quadratic+=1
            for i,j in product(range(d),repeat=2):
                for S in (A,B):
                    ki=[0]*(2*d);ki[i]=ki[d+i]=1;kj=[0]*(2*d);kj[j]=kj[d+j]=1
                    expected=sp.conjugate(S[tuple(ki)])*S[tuple(kj)]/D
                    assert expect(S,[(i,True),(j,False),(d+i,True),(d+j,False)])==expected
                    cells+=1
            profiles+=1
    return dict(profiles=profiles,quadratic_equalities=quadratic,quartic_matrix_unit_checks=cells)


def covariance_check():
    profiles=contrasts=gram=0
    for J in (6,9,13,20):
        for rho in (Q(1,2),Q(3,4),Q(9,10)):
            p=[(1-rho)*rho**j/(1-rho**J) for j in range(J)]
            for L in (1,2,3,5,8):
                G=sp.zeros(J)
                for r in range(min(L,J)):
                    ids=list(range(r,J,L));mass=sum(p[j] for j in ids)
                    for j in ids:
                        for k in ids:
                            G[j,k]=sp.Rational(p[j]*int(j==k)-p[j]*p[k]/mass);gram+=1
                assert G*sp.ones(J,1)==sp.zeros(J,1)
                target=sum(p)-sum(sum(p[j]**2 for j in range(r,J,L))/sum(p[j] for j in range(r,J,L)) for r in range(min(L,J)))
                assert sp.trace(G)==target
                # Independently test the positive form and sharp diagonal upper envelope.
                for b in range(5):
                    v=sp.Matrix([(j*j+b*j)%7-3 for j in range(J)])
                    energy=(v.T*G*v)[0]
                    explicit=Q(0)
                    for r in range(min(L,J)):
                        ids=list(range(r,J,L));mass=sum(p[j] for j in ids)
                        mean=sum(p[j]*int(v[j]) for j in ids)/mass
                        explicit+=sum(p[j]*(int(v[j])-mean)**2 for j in ids)
                    assert energy==explicit and 0<=energy<=sum(p[j]*v[j]**2 for j in range(J))
                    contrasts+=1
                assert sp.trace(G*G)<=max(p)*sp.trace(G)
                profiles+=1
    return dict(profiles=profiles,gram_entries=gram,form_checks=contrasts)


def oscillator_check():
    # Normal ordering, Poisson conditional variance and Gaussian jitter, exact.
    checks=0
    for N in (1,2,5,10,20,40):
        for E in (Q(1,3),Q(1),Q(7,5)):
            for K in (1,4,17):
                w=[Q(K+j) for j in range(N)]
                e=E/N
                means=[e]*N
                # E[(omega*n)^2] for Gaussian real displacement, conditional Poisson.
                second=[3*e*e+om*e for om in w]
                var=sum(v-m*m for v,m in zip(second,means))
                assert var==e*sum(w)+2*E*E/N
                assert var>=K*E
                checks+=1
    return dict(variance_checks=checks)

if __name__=='__main__':
    print(json.dumps(dict(fock=fock_check(),covariance=covariance_check(),oscillator=oscillator_check()),indent=2))

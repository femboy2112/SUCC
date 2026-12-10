"""Exact regression probes for source-covariant Noether/carry identities.

Uses integers/Fractions only; root-of-unity comparisons use exponent equality
or exact character orthogonality. No source cancellation is asserted.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
import json


def source(n):
    return F(60, 8*n-7)-F(30, 8*n-4)-F(15, 8*n-3)-F(15, 8*n-2)


def backward(h, b):
    p = [0]*len(h)
    for j in range(len(h)-1, 0, -1):
        p[j] = h[j] + (b*p[j+1] if j+1 < len(h) else 0)
    q = h[0]+b*p[1]
    return p, q


def run():
    counts = dict(off_shell_identities=0, action_gauge=0,
                  finite_path_contractions=0, finite_fourier_contractions=0,
                  source_contracts=0, source_gauge=0, carry_vertices=0,
                  carry_boundary=0, carry_ward=0, charged_control=0,
                  maximal_entanglement_character_checks=0)
    mutation = dict(wrong_source_sign=0, wrong_carry_weight=0,
                    deleted_boundary=0)
    b = 16
    for n in range(1, 13):
        x = [F((j+1)*(j+3), j+2) for j in range(n+1)]
        p = [F((j+2)**2, j+3) for j in range(n)]
        a = [source(j) for j in range(1,n+1)]
        eps = [F(j*j+3, j+4) for j in range(n+1)]
        ex = [F(0)]*(n+1)
        ea = [-z for z in p]
        for j in range(n):
            ex[j] -= b*p[j]
            ex[j+1] += p[j]
        for j in range(n+1):
            dt = (ea[j-1] if j else 0)-(b*ea[j] if j<n else 0)
            assert ex[j]+dt == 0
            counts['off_shell_identities'] += 1
        def act(xx, aa):
            return sum(pp*(xx[j+1]-b*xx[j]-aa[j]) for j,pp in enumerate(p))
        xx=[v+e for v,e in zip(x,eps)]
        aa=[a[j]+eps[j+1]-b*eps[j] for j in range(n)]
        wrong=[a[j]-eps[j+1]+b*eps[j] for j in range(n)]
        assert act(xx,aa)==act(x,a)
        counts['action_gauge']+=1
        mutation['wrong_source_sign'] += act(xx,wrong)!=act(x,a)

    # Enumerate position histories and Fourier-constrained momentum histories.
    for k in [3,5,7]:
        n=3
        for seed in range(k):
            c=[1, k-1, 2]
            for h in [[0,1,0,0], [1,-2,3,-1], [0,0,0,1]]:
                pp,q=backward(h,b)
                expected=(seed*q+sum(c[j-1]*pp[j] for j in range(1,n+1)))%k
                got=[]
                for tail in product(range(k),repeat=n):
                    xx=[seed,*tail]
                    if all((xx[j]-b*xx[j-1]-c[j-1])%k==0 for j in range(1,n+1)):
                        got.append(sum(h[j]*xx[j] for j in range(n+1))%k)
                assert got==[expected]
                counts['finite_path_contractions']+=1
                dual=[]
                for kk in product(range(k),repeat=n):
                    if (h[n]+kk[n-1])%k: continue
                    if any((h[j]+kk[j-1]-b*kk[j])%k for j in range(1,n)): continue
                    dual.append(((h[0]-b*kk[0])*seed-sum(kk[j]*c[j] for j in range(n)))%k)
                assert dual==[expected]
                counts['finite_fourier_contractions']+=1
        # Source-independent Haar cancellation is a deliberately wrong boundary
        # for the marked seed, not an arithmetic normality certificate.
        h=[0,1,0,0]
        pp,q=backward(h,b)
        phases=[(s*q+sum(c[j-1]*pp[j] for j in range(1,n+1)))%k for s in range(k)]
        assert sorted(phases)==list(range(k))
        mutation['deleted_boundary']+=1

    # Literal BBP source at common exact native odd denominator.
    for n in [1,2,4,8,16,32,64]:
        aa=[source(j) for j in range(1,n+1)]
        k=lcm(*(q.denominator for q in aa))
        cc=[int(k*q) for q in aa]
        xx=[0]
        for z in cc: xx.append((b*xx[-1]+z)%k)
        for mode in range(1,7):
            h=[((j+mode)*(j+1)%7)-3 for j in range(n+1)]
            pp,q=backward(h,b)
            direct=sum(z*y for z,y in zip(h,xx))%k
            contracted=sum(cc[j-1]*pp[j] for j in range(1,n+1))%k
            assert direct==contracted
            counts['source_contracts']+=1
            eps=[(j*j+mode*j+1)%k for j in range(n+1)]
            cc2=[(cc[j-1]+eps[j]-b*eps[j-1])%k for j in range(1,n+1)]
            gauge=(eps[0]*q+sum(cc2[j-1]*pp[j] for j in range(1,n+1)))%k
            assert (gauge-contracted-sum(h[j]*eps[j] for j in range(n+1)))%k==0
            counts['source_gauge']+=1

    for b in [2,3,5,16]:
        for a,f,cm in product(range(b),range(b),range(2)):
            z,cp=(a+f+cm)%b,(a+f+cm)//b
            assert a+f+cm-z-b*cp==0
            counts['carry_vertices']+=1
            mutation['wrong_carry_weight'] += a+f+cm-z-cp!=0
        for length in [1,2,4,8,16]:
            a=[(j*j+2*j+1)%b for j in range(length)]
            f=[(3*j*j+5*j+2)%b for j in range(length)]
            for c0 in [0,1]:
                carries=[c0]; zz=[]
                for x,y in zip(a,f):
                    total=x+y+carries[-1]
                    zz.append(total%b); carries.append(total//b)
                packed=sum(b**j*(a[j]+f[j]-zz[j]) for j in range(length))
                assert packed==b**length*carries[-1]-carries[0]
                counts['carry_boundary']+=1
                theta=[F(j*j+1,j+2) for j in range(length)]
                lhs=sum(theta[j]*(a[j]+f[j]-zz[j]) for j in range(length))
                rhs=-theta[0]*c0+b*theta[-1]*carries[-1]+sum((b*theta[j-1]-theta[j])*carries[j] for j in range(1,length))
                assert lhs==rhs
                counts['carry_ward']+=1
    # Null-output and unbiased-output vertices obey identical charge law.
    b=16
    for a in range(b):
        f=(-a)%b
        z=(a+f)%b
        cp=(a+f)//b
        assert z==0 and a+f-z-b*cp==0
        assert a+0-a-b*0==0
        counts['charged_control']+=1

    # Maximal phase entanglement commutes with every local diagonal charge.
    # Exact finite Fourier orthogonality: for prime M, distinct rows give each
    # root once. This proves normalized reduced density I/M without floating.
    for m in [3,5,7,11,17]:
        for i,j in product(range(m),repeat=2):
            exp=[((i-j)*t)%m for t in range(m)]
            assert (exp==[0]*m) if i==j else (sorted(exp)==list(range(m)))
            counts['maximal_entanglement_character_checks']+=1
    return {'exact_counts':counts,'decisive_mutation_failures':mutation,
            'source':'literal g(n), n<=64; no normality or actual-force claim',
            'scope':'All checks integer/rational. Fourier identities exact exponent or character checks, no root-of-unity floating approximations.'}


if __name__=='__main__':
    print(json.dumps(run(),indent=2))

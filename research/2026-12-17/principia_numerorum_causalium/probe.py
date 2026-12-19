"""Exact finite checks of causal cover arithmetic; stdlib only, no zeros."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
import json

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def mobius(n):
    # independent of prime enumeration: inverse incidence recursion
    m={1:1}
    for k in range(2,n+1):
        m[k]=-sum(m[d] for d in divisors(k) if d<k)
    return m[n]

def s(n,k):
    return n*k if k is not None else None

def adj(n,k):
    return k//n if k is not None and k%n==0 else None

def phase(r,k):
    return (r*k)%1

def cover_checks():
    count=0
    for m,n in product(range(1,17),repeat=2):
        g,l=gcd(m,n),lcm(m,n)
        # finite model of the toroidal fiber product in Z/LZ^2:
        # choose modulus mn, guaranteed to contain kernels and all samples.
        L=m*n
        # sample each component at L cyclic points using exact rational shifts
        pairs={(x,y) for x in range(L) for y in range(L) if (m*x-n*y)%L==0}
        # Use common orbit under (n/g,m/g); count orbits and projection.
        unseen=set(pairs); orbits=0
        while unseen:
            x,y=next(iter(unseen))
            orbit={((x+(n//g)*t)%L,(y+(m//g)*t)%L) for t in range(L)}
            assert len(orbit)==L and orbit<=unseen
            # image f_l on samples has cardinality L/gcd(L,l).
            assert len({m*a%L for a,b in orbit})==L//gcd(L,l)
            unseen-=orbit; orbits+=1
        assert orbits==g
        count+=1
    # integer degree laws vs independent iterated rational circle map
    laws=0
    for m,n,j in product(range(-6,7),range(-6,7),range(19)):
        x=F(j,19)
        assert ((m*x)%1+(n*x)%1)%1==((m+n)*x)%1
        assert (m*((n*x)%1))%1==(m*n*x)%1
        laws+=1
    return {"fiber_product_cases":count,"degree_law_cases":laws}

def transport_checks():
    count=0
    for m,n,k in product(range(1,19),range(1,19),range(1,97)):
        g=gcd(m,n)
        assert adj(m,s(n,k))==s(n//g,adj(m//g,k))
        assert adj(n,s(n,k))==k
        assert (k%m==0 and k%n==0)==(k%lcm(m,n)==0)
        count+=1
    phase_cases=0
    for n,k,b,a in product(range(1,11),range(1,40),range(1,9),range(8)):
        r=F(a,b)%1
        # root-sum grouping: a full coset of subgroup of phases.
        exponents=Counter(phase((r+j)/n,k) for j in range(n))
        left=phase(r,k//n) if k%n==0 else None
        if left is not None:
            assert exponents=={left:n}
        else:
            # if uniform on a nontrivial finite subgroup coset, the phase sum cancels.
            d=n//gcd(n,k); start=phase(r/n,k)
            assert d>1
            assert exponents=={(start+F(j,d))%1:n//d for j in range(d)}
        assert phase(r,s(n,k))==phase(n*r,k)
        phase_cases+=1
    return {"adjoint_cases":count,"phase_transfer_cases":phase_cases}

def finite_clock_checks():
    count=0; inversion=0; cofinal=0; crt=0; mutants=0; root_cases=0
    for N in range(1,65):
        ds=divisors(N)
        for m,n in product(ds,repeat=2):
            a=sum(k%m==0 for k in range(N)); b=sum(k%n==0 for k in range(N))
            c=sum(k%m==0 and k%n==0 for k in range(N))
            assert F(c,N)-F(a*b,N*N)==F(gcd(m,n)-1,m*n)
            count+=1
        M=N*5
        assert Counter(k%N for k in range(M))=={k:5 for k in range(N)}
        cofinal+=1
        for k in range(N):
            vals=[sum(mobius(t//d)*(k%(N//d)==0) for d in divisors(t)) for t in ds]
            assert sum(vals)==1
            assert all(j==int(t==N//gcd(k,N)) for j,t in zip(vals,ds))
            inversion+=len(vals)
    # CRT phases: direct integer angle versus separately transported residues.
    for m,n in product(range(2,15),repeat=2):
        if gcd(m,n)!=1: continue
        u=pow(n,-1,m); v=pow(m,-1,n)
        for k,h in product(range(m*n),range(1,5)):
            x=F(h*(k%m)*u,m)+F(h*(k%n)*v,n)
            assert (x-F(h*k,m*n))%1==0
            crt+=1
            if (F(h*(k%m),m)+F(h*(k%n),n)-F(h*k,m*n))%1!=0:
                mutants+=1
    # independently compute primitive root arithmetic via polynomial group
    # ring identity sum_{order|d} exp(...). Reduce phase sums by full subgroups.
    for t,h in product(range(1,51),range(35)):
        # complete sum for each subgroup d and its image exponents
        total=0
        for d in divisors(t):
            cnt=Counter(F(k*h,d)%1 for k in range(d))
            v=d//gcd(d,h)
            assert cnt=={F(j,v):d//v for j in range(v)}
            total+=mobius(t//d)*(d if v==1 else 0)
        # Direct primitive sum as formal exponent polynomial mod x^t-1.
        # Partition all roots by order, compare its exponent multiset to Mobius.
        actual=Counter(h*k%t for k in range(t) if gcd(k,t)==1)
        expected=Counter()
        for d in divisors(t):
            for k in range(d):
                expected[(h*k*(t//d))%t]+=mobius(t//d)
        assert all(actual[i]==expected[i] for i in range(t))
        assert total==sum(d*mobius(t//d) for d in divisors(gcd(t,h)))
        root_cases+=1
    biased=F(1,2)-F(1,2)**2
    assert biased==F(1,4)
    return {"covariance_cases":count,"primitive_projection_cases":inversion,
            "cofinal_cases":cofinal,"crt_phase_cases":crt,
            "untwisted_crt_mutant_failures":mutants,
            "primitive_root_cases":root_cases,"biased_covariance":str(biased)}

def dilation_checks():
    cases=0; overlaps=0; phase_cases=0; lost=0
    for a,b,n in product(range(1,16),range(1,16),range(1,13)):
        q=F(a,b)
        assert (q*n)/n==q
        if q.denominator==1:
            k=int(q)
            val=q/n
            assert (int(val) if val.denominator==1 else None)==adj(n,k)
        for t in (F(0),F(1,2),F(2,3),F(5,7)):
            assert phase(t,n*q)==phase(n*t,q)
            phase_cases+=1
        cases+=1
    for a,b,c,d in product(range(1,10),repeat=4):
        assert (F(a,b)==F(c,d))==(a*d==b*c)
        overlaps+=1
    for n in range(2,65):
        # If U_n unitary + unchanged torsion labels held, covariance would
        # imply E_{1/n}=I, contradicted by exact nonzero angle at |1>.
        assert phase(F(1,n)*n,1)==0 and phase(F(1,n),1)!=0
        # Full label lift fails old periodic identification on |1/n>.
        assert phase(F(1),F(1,n))!=phase(F(0),F(1,n))
        lost+=1
    return {"unitary_refinement_cases":cases,"minimal_overlap_cases":overlaps,
            "lifted_phase_cases":phase_cases,"torsion_no_go_cases":lost}

def localization_checks():
    scalar_cases=0; quotient_cases=0; multiplication_cases=0
    for primes in ((),(2,),(3,),(2,3),(2,5)):
        def strip(n):
            for p in primes:
                while n%p==0: n//=p
            return n
        dens=[n for n in range(1,41) if strip(n)==1]
        for a,b in product(range(1,61),dens):
            q=F(a,b); d=strip(q.numerator); u=q/d
            assert strip(u.numerator)==strip(u.denominator)==1
            assert q==u*d and strip(d)==d
            scalar_cases+=1
        for m,n in product(range(1,41),repeat=2):
            assert strip(m*n)==strip(m)*strip(n)
            multiplication_cases+=1
        for d in range(2,32):
            if strip(d)!=d: continue
            for b in dens:
                inv=pow(b,-1,d)
                assert {a*inv%d for a in range(d)}==set(range(d))
                for a in range(1,16):
                    q=F(a,b)
                    r=q.numerator*pow(q.denominator,-1,d)%d
                    assert r==a*inv%d
                    quotient_cases+=1
    return {"normal_form_cases":scalar_cases,"quotient_reduction_cases":quotient_cases,
            "degree_product_cases":multiplication_cases,
            "inverted_prime_example":{"S":[2],"degree_2":1,"degree_12":3}}

def gibbs_checks():
    # Exact rational cutoff weights, not approximations to the infinite
    # covariance claimed without a tail estimate.
    cutoff_cases=0; projection_cases=0; phase_cases=0; hostile=0
    for beta in (1,2,3):
        for X in (7,24,65,101,200):
            w=[F(0)]+[F(1,k**beta) for k in range(1,X+1)]
            Z=sum(w)
            for N in range(1,2*X+4):
                p=[F(0) for _ in range(N)]
                for k in range(1,X+1): p[k%N]+=w[k]/Z
                TV=sum(abs(x-F(1,N)) for x in p)/2
                assert TV<=min(F(1),F(N,2)/Z)
                if N>X:
                    assert TV>=1-F(X,N)
                    hostile+=1
                cutoff_cases+=1
            for d in range(1,16):
                assert sum(w[j] for j in range(d,X+1,d))==F(1,d**beta)*sum(w[:X//d+1])
                # test phase law at cutoff via equality as group-ring
                # coefficients on common denominator rden.
                for rden in range(1,10):
                    left=Counter(); right=Counter()
                    for k in range(d,X+1,d):
                        left[k%rden]+=w[k]
                    for j in range(1,X//d+1):
                        right[(d*j)%rden]+=F(1,d**beta)*w[j]
                    assert left==right
                    phase_cases+=1
                projection_cases+=1
    # mixed selector and its own phase: harmonic case has phase 2P2-1
    # -> covariance exactly 2 Var(P2); nonzero despite coprime reference.
    weights=[F(1,k) for k in range(1,31)]
    even=sum(x for k,x in enumerate(weights,1) if k%2==0)/sum(weights)
    assert 2*even*(1-even)>0
    return {"cutoff_tv_cases":cutoff_cases,"hostile_aperture_cases":hostile,
            "weighted_projection_cases":projection_cases,
            "weighted_phase_cases":phase_cases,
            "harmonic_even_phase_covariance":str(2*even*(1-even))}

def report():
    return {"status":"exact finite controls, not a universal computation proof",
            "cover":cover_checks(),"transport":transport_checks(),
            "clocks":finite_clock_checks(),"dilation":dilation_checks(),
            "localization":localization_checks(),"gibbs":gibbs_checks()}

if __name__=="__main__":
    print(json.dumps(report(),indent=2,sort_keys=True))

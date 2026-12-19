"""Exact arithmetic controls for PC-01--07. No floating spectral certificates."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from collections import Counter
import json

def periods(D):
    L=1
    for d in range(1,D+1):
        L=lcm(L,d)
        yield d,L

def primitive_birth(d):
    """Independent trial division: p at prime power d, else 1."""
    p=next((j for j in range(2,d) if d%j==0),d)
    x=d
    while x%p==0: x//=p
    return p if x==1 else 1

def report(h,D):
    return tuple(tuple(int((h+t)%d==0) for t in range(d)) for d in range(2,D+1))

def quotient_checks():
    closure=0; stationary=0; transport=0; phase=0; renorm_mutants=0
    pairs=[(2,4),(3,6),(6,12),(6,18),(12,60),(20,60),(60,420)]
    for D,L in periods(8):
        if D<2: continue
        data={report(h,D) for h in range(L)}
        assert len(data)==L
        for h in range(L):
            assert report(h,D)==report(h+L,D)
            closure+=1
        # one successor orbit is transitive and hence only constant stationary weights
        seen={0}; h=1%L
        while h not in seen:
            seen.add(h); h=(h+1)%L
        assert len(seen)==L and h==0
        stationary+=1
    assert tuple(int(1%d==0) for d in (2,3))==tuple(int(5%d==0) for d in (2,3))
    assert report(1,3)!=report(5,3)
    for L,M in pairs:
        b=M//L
        for h in range(M):
            assert (h+1)%M%L==(h%L+1)%L
            transport+=1
        for a,k in product(range(L),repeat=2):
            # normalized position embeddings; pulled phases are bk;
            # equal Fourier labels generally do NOT retain historical angle
            assert F(b*a,M)==F(a,L)
            assert (F(b*k*a,M)-F(k*a,L))%1==0
            phase+=1
            if (F(k*a,M)-F(k*a,L))%1!=0: renorm_mutants+=1
        for a in range(L):
            assert b*((a+1)%L)%M==(b*a+b)%M
            assert b*((a+1)%L)%M!=(b*a+1)%M
    return {"translated_report_cases":closure,"stationary_orbits":stationary,
            "reduction_successor_cases":transport,"phase_transport_cases":phase,
            "same_label_phase_mutant_mismatches":renorm_mutants,
            "current_only_alias":[1,5]}

def stress_trace(L):
    return F(L*L-1,12)

def green(L,j):
    j%=L
    return F(L*L-1,12*L)-F(j*(L-j),2*L)

def birth_checks():
    old=1; cases=0; births=[]; mutant=0; factorial_mutant=0
    for d,L in periods(256):
        if d==1: continue
        b=L//old
        expected=primitive_birth(d)
        assert b==expected
        assert stress_trace(L)+F(1,12)==b*b*(stress_trace(old)+F(1,12))
        assert stress_trace(L)-stress_trace(old)==F(L*L-old*old,12)
        if b>1: births.append([d,b])
        if b!=(d if expected>1 else 1): mutant+=1
        if b!=d: factorial_mutant+=1
        old=L; cases+=1
    return {"tested_apertures":cases,"prime_power_births":births,
            "unreduced_power_mutant_mismatches":mutant,
            "all_divisor_factor_mutant_mismatches":factorial_mutant,
            "L_16":next(L for d,L in periods(16) if d==16)}

def cycle_checks():
    poisson=0; seam=0; transport=0; rescaled=0; mutant=0
    for L in sorted(set(range(1,65))|{L for d,L in periods(8)}):
        vals=[green(L,j) for j in range(L)]
        assert sum(vals)==0
        assert L*vals[0]==stress_trace(L)
        assert stress_trace(L)/L**2==F(1,12)-F(1,12*L**2)
        for j in range(L):
            assert 2*vals[j]-vals[(j-1)%L]-vals[(j+1)%L]==int(j==0)-F(1,L)
            assert vals[j]==vals[(-j)%L]
            poisson+=1
        # interpolation error exact at endpoint and interior rational points
        for j,u in product(range(L),[F(0),F(1,4),F(1,2),F(3,4),F(1)]):
            x=(j+u)/L
            expected=F(1,12)-x*(1-x)/2
            interp=((1-u)*vals[j]+u*vals[(j+1)%L])/L
            assert interp-expected==u*(1-u)/(2*L**2)-F(1,12*L**2)
            assert abs(interp-expected)<=F(1,12*L**2)
            seam+=1
    for L,b in product(range(2,13),range(2,7)):
        M=L*b
        for a,c in product(range(M),range(L)):
            # raw matrix kernel acts on pullback vector J delta_c
            v=sum(green(M,a-(c+j*L)) for j in range(b))
            assert v==green(L,a-c)
            transport+=1
            assert v/M**2==green(L,a-c)/(L**2*b**2)
            rescaled+=1
            if v/M**2!=green(L,a-c)/L**2: mutant+=1
    return {"exact_poisson_cases":poisson,"kernel_interpolation_cases":seam,
            "green_pullback_cases":transport,"rescaled_pullback_cases":rescaled,
            "unchanged_rescale_mutant_mismatches":mutant}

def pairing_checks():
    def mean_dot(x,y):
        return sum(a*b for a,b in zip(x,y))/len(x)
    def B(x):
        L=len(x)
        return [L*L*(2*x[j]-x[(j-1)%L]-x[(j+1)%L]) for j in range(L)]
    def R(x):
        L=len(x)
        return [sum(green(L,j-k)*x[k] for k in range(L))/L**2 for j in range(L)]
    pairing=0; packet=0; composite=0; deck=0
    for L,b in product(range(2,10),range(2,7)):
        M=L*b
        x=[F(j)-F(L-1,2) for j in range(L)]
        y=[F((j*j)%5) for j in range(L)]
        avg=sum(y)/L
        y=[v-avg for v in y]
        sx=[x[j%L]/b for j in range(M)]
        fy=[y[j%L]*b for j in range(M)]
        assert mean_dot(sx,fy)==mean_dot(x,y)
        assert mean_dot(sx,B(sx))==mean_dot(x,B(x))
        assert mean_dot(fy,R(fy))==mean_dot(y,R(y))
        assert B(sx)==[B(x)[j%L]*b for j in range(M)]
        pairing+=1
        rL=stress_trace(L)/L**2; rM=stress_trace(M)/M**2
        assert rM-rL/b**2==F(1,12)*(1-F(1,b**2))
        def C(a,M,L):
            b=M//L
            return green(M,a)/M - green(L,a)/(L*b*b)
        def bernoulli(x):
            return F(1,12)-x*(1-x)/2
        for a in range(M):
            assert C(a,M,L)==bernoulli(F(a,M))-bernoulli(F(a%L,L))/b**2
            packet+=1
        for t in range(b):
            assert C(L*t,M,L)==green(b,t)/b
            deck+=1
        for c in (2,3):
            N=M*c
            for a in range(N):
                assert C(a,N,L)==C(a,N,M)+C(a,M,L)/c**2
                composite+=1
    return {"reciprocal_pairing_cases":pairing,"chronological_packet_cases":packet,
            "deck_packet_cases":deck,"associative_phase_cases":composite}

def aperture_checks():
    count=0; hostile=0; exact=0
    for L in range(1,81):
        for N in range(1,161):
            masses=Counter(h%L for h in range(N))
            tv=sum(abs(F(masses[k],N)-F(1,L)) for k in range(L))/2
            r=N%L
            assert tv==F(r*(L-r),N*L)
            assert tv<=F(L,4*N)
            if N<L:
                assert tv==1-F(N,L)
                hostile+=1
            if r==0:
                assert tv==0
                exact+=1
            count+=1
    return {"exact_TV_cases":count,"undersampled_apertures":hostile,
            "complete_period_apertures":exact}

def refinement_checks():
    cases=0
    for a,b in product(range(-30,31),range(1,31)):
        x=F(a,b)
        # Generate the additive subgroup of R from 1 and a/b by
        # computing integer gcd on common denominator.
        k=gcd(x.numerator,x.denominator)
        assert k==1
        denom=x.denominator
        # search actual Bezout certificate by integer coefficients
        cert=next(((m,n) for n in range(denom) for m in [(1-n*x.numerator)//denom]
                   if m*denom+n*x.numerator==1),None)
        assert cert is not None
        m,n=cert
        assert m+n*x==F(1,denom)
        assert F(1,12)/F(1,denom)**2==F(denom**2,12)
        cases+=1
    # Pell sequence verifies genuine nonzero irrational beats algebraically.
    p,q=1,1; old=0; pell=[]
    for j in range(1,28):
        assert abs(p*p-2*q*q)==1 and p+q>old
        # |p-q sqrt2| < 1/(p+q) since sqrt2>1.
        pell.append({"height":p+q,"norm":p*p-2*q*q,
                     "strict_gap_upper_bound":str(F(1,p+q))})
        old=p+q
        p,q=p+2*q,p+q
    return {"rational_certificates":cases,"pell_cases":len(pell),
            "pell_last":pell[-1]}

def jet_checks():
    cases=0; moment_cases=0; hostile=[]
    for r in range(1,16):
        nodes=[i*i for i in range(1,r+2)]
        coeffs=[]
        for x in nodes:
            c=F(1)
            for y in nodes:
                if y!=x: c*=F(2-y,x-y)
            coeffs.append(c)
        w=F(1,r+1)
        # independently choose strict positive weights using max correction
        eps=min(F(1,1000),w/(2*(1+sum(abs(c) for c in coeffs))))
        weights=[w-eps*c for c in coeffs]
        assert all(v>0 for v in weights) and sum(weights)+eps==1
        for m in range(r+1):
            lhs=sum(w*x**m for x in nodes)
            rhs=sum(v*x**m for v,x in zip(weights,nodes))+eps*2**m
            assert rhs==lhs
            moment_cases+=1
        # first unmatched even moment: nonzero product of differences
        m=r+1
        diff=sum(v*x**m for v,x in zip(weights,nodes))+eps*2**m-sum(w*x**m for x in nodes)
        prod=F(1)
        for x in nodes: prod*=2-x
        assert diff==eps*prod!=0
        assert eps*(1+sum(abs(c) for c in coeffs))<=w/2
        cases+=1
        if r<=3: hostile.append({"matched_order":2*r+1,"first_unmatched_even_moment":str(diff),"added_weight":str(eps)})
    return {"positive_jet_countermodels":cases,"exact_moment_matches":moment_cases,
            "first_controls":hostile}

def run():
    return {"status":"exact finite receipts; topology and limit statements are proved conditionally in manuscript",
            "quotient":quotient_checks(),"birth":birth_checks(),
            "green":cycle_checks(),"pairing":pairing_checks(),"aperture":aperture_checks(),
            "refinement":refinement_checks(),"jet":jet_checks()}

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))

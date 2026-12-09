"""Finite charged-projector diagnostic for the authentic reverse digit word.

Source and truncation identities use Fraction/integer arithmetic. Complex
measures, total variation norms and means use double precision and are
explicitly diagnostics. Exact root-of-unity coefficient tests separately
verify the orientation and character selection of the projector.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from math import gcd
from pathlib import Path
import cmath
import json
import math

from finite_replay import forcing, vp

BASE = 16
SHELLS = (64,128,256,512,1024)
HARMONICS = (1,7)
LENGTHS = (1,2,3)


def e(x):
    return cmath.exp(2j*math.pi*float(x % 1))


def root_polynomial(exponents):
    """Exact sum of powers of zeta_16 in Q[x]/(x^8+1)."""
    out=[0]*8
    for exponent in exponents:
        exponent %= BASE
        out[exponent%8] += 1 if exponent<8 else -1
    return out


def projector_coefficients():
    count=0
    for h in range(BASE):
        for nu in range(BASE):
            got=root_polynomial((nu-h)*a for a in range(BASE))
            want=[BASE if nu==h else 0]+[0]*7
            assert got==want
            count+=1
    controls=[]
    for h in HARMONICS:
        # mu(d)=e(-h d/16)/16 has the wanted charged component one.
        correct=root_polynomial((-h+h)*d for d in range(BASE))
        wrong=root_polynomial((-h-h)*d for d in range(BASE))
        null=root_polynomial(h*d for d in range(BASE))
        assert correct==[BASE]+[0]*7 and wrong==[0]*8 and null==[0]*8
        a=8//gcd(h,BASE)
        assert (h*a)%BASE==8
        controls.append({'h':h,'anti_shift':a,'positive_correct_component':1,
                         'wrong_sign_component':0,'uniform_null_component':0})
    return count,controls


def diagnose(B,h,L,P,word,counts):
    mu=defaultdict(complex)
    S=defaultdict(complex)
    raw=0j
    truncated=0j
    context_count=Counter()
    max_exact_error=Fraction(0)
    for t in range(1,B+1):
        digits=tuple((word//BASE**(t-r-1))%BASE if t-r>=1 else 0
                     for r in range(L))
        old=digits[1:]
        A=e(h*P[t])
        mu[digits]+=A/B
        S[old]+=A*e(Fraction(h*digits[0],BASE))/B
        context_count[old]+=1
        F=Fraction(word%BASE**t,BASE**t)
        cut=sum((Fraction(d,BASE**(r+1)) for r,d in enumerate(digits)),Fraction(0))
        residual=F-cut
        if t>=L:
            assert residual==Fraction(word%BASE**(t-L),BASE**t)
        else:
            assert residual==0
        assert 0<=residual<Fraction(1,BASE**L)
        max_exact_error=max(max_exact_error,residual)
        raw+=A*e(h*F)/B
        truncated+=A*e(h*cut)/B
        counts['exact_truncation_and_padding']+=1
        # Direct and factored coordinate exponents, checked before evaluating.
        if B==64 and L<=2:
            for v0 in range(BASE):
                shift=(v0-digits[0])%BASE
                direct_exponent=h*P[t]-Fraction(h*shift,BASE)
                factored_exponent=h*P[t]+Fraction(h*(digits[0]-v0),BASE)
                assert (direct_exponent-factored_exponent).denominator==1
                counts['exact_coordinate_reindexing']+=1
    projected={}
    for old,s in S.items():
        for d in range(BASE):
            projected[(d,*old)]=e(Fraction(-h*d,BASE))*s/BASE
    K=sum(abs(s) for s in S.values())
    projected_norm=sum(abs(v) for v in projected.values())
    factored=sum(e(sum((Fraction(h*d,BASE**(r+2)) for r,d in enumerate(old)),
                      Fraction(0)))*s for old,s in S.items())
    assert abs(factored-truncated)<3e-13
    assert abs(projected_norm-K)<3e-13
    assert K<=1+3e-13
    assert abs(truncated)<=K+3e-13
    assert abs(raw)<=K+2*math.pi*abs(h)/BASE**L+3e-13
    a=8//gcd(h,BASE)
    anti=defaultdict(complex,mu)
    for (d,*old),v in mu.items():
        anti[((d+a)%BASE,*old)]-=v
    half_defect=.5*sum(abs(v) for v in anti.values())
    assert abs(truncated)<=half_defect+3e-13
    assert K<=half_defect+3e-13
    counts['floating_norm_and_signed_bounds']+=7
    if B==64 and L<=2:
        direct=defaultdict(complex)
        for (d,*old),v in mu.items():
            for a0 in range(BASE):
                direct[((d+a0)%BASE,*old)]+=e(Fraction(-h*a0,BASE))*v/BASE
        err=sum(abs(direct.get(k,0)-projected.get(k,0))
                for k in direct.keys()|projected.keys())
        assert err<2e-12
        counts['floating_direct_projector_vs_grouped']+=1
    return {'L':L,'K':K,'half_antishift_defect':half_defect,
            'actual_measure_TV':sum(abs(v) for v in mu.values()),
            'raw_grouped_mean_abs':abs(raw),'truncated_mean_abs':abs(truncated),
            'actual_truncation_difference_abs':abs(raw-truncated),
            'universal_phase_error_bound':2*math.pi*abs(h)/BASE**L,
            'max_coordinate_error_exact':str(max_exact_error),
            'older_contexts':len(context_count),
            'singleton_older_contexts':sum(n==1 for n in context_count.values())}


def main():
    counts=Counter()
    orthogonality,controls=projector_coefficients()
    counts['exact_character_selection_coefficients']=orthogonality
    states=[Fraction(0)]
    for n in range(1,2*max(SHELLS)+2):
        states.append(BASE*states[-1]+forcing(n))
        counts['source_steps']+=1
    results=[]
    for B in SHELLS:
        N=2*B+1
        a,q=states[N].numerator,states[N].denominator
        Q=3**vp(q,3)*5**vp(q,5)
        E=q//Q
        c=a*pow(E,-1,Q)%Q
        u=a*pow(Q,-1,E)%E
        z=(a-c*E-u*Q)//q
        assert states[N]==z+Fraction(c,Q)+Fraction(u,E)
        modulus=BASE**B
        word=(z+c*pow(Q,-1,modulus))%modulus
        lock=c*pow(Q,-1,modulus)%modulus
        shift=(lock-word)%modulus
        assert (z+shift)%modulus==0
        assert (states[N]+shift).denominator==q
        P=[Fraction(c,Q)]+[Fraction(c*pow(BASE**t,-1,Q)%Q,Q) for t in range(1,B+1)]
        for tag,w in (('actual',word),('binary_boundary_lock',lock)):
            for h in HARMONICS:
                rows=[diagnose(B,h,L,P,w,counts) for L in LENGTHS]
                assert all(rows[i]['K']<=rows[i+1]['K']+3e-13 for i in range(len(rows)-1))
                counts['floating_context_refinement_monotonicity']+=1
                results.append({'B':B,'case':tag,'h':h,'primary_modulus':Q,
                                'word_sha256':sha256(str(w).encode()).hexdigest(),
                                'rows':rows})
    # Finite failure of necessity: two old contexts cancel their signed
    # contractions although K=1. This is a measure control, not a BBP path.
    h=1
    mu={(0,0):.5,(0,1):-.5*e(Fraction(-h,BASE**2))}
    D=sum(e(Fraction(h*d0,BASE)+Fraction(h*d1,BASE**2))*v for (d0,d1),v in mu.items())
    K=sum(abs(v) for v in mu.values())
    assert abs(D)<1e-15 and abs(K-1)<1e-15
    result={'parent_commit':'64c01df4be0608e41989d6b3e8d4a0913256282a',
            'convention':'T_a mu(v0,old)=mu(v0-a,old); characters use exp(+2pi i dot).',
            'counts':dict(counts),'exact_orientation_controls':controls,
            'sufficiency_not_necessity_control':{'L':2,'K':K,'truncated_pairing_abs':abs(D)},
            'results':results,
            'scope':'Source, truncation and algebraic coefficient checks exact; all displayed TV norms and complex means floating diagnostics. No asymptotic selected estimate.'}
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()

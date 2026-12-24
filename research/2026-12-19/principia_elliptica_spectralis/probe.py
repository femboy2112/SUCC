"""Exact, standalone regression for the elliptic spectral quotient packet.

No pi digits, no fitted coefficients, no third-party packages. Run from repository
root with PYTHONPATH=. python research/2026-12-19/principia_elliptica_spectralis/probe.py.
Finite arithmetic probes corroborate the paper; they are not universal certificates.
"""
from fractions import Fraction as Q
from itertools import product
import json

ZERO = (Q(0), Q(0))
ONE = (Q(1), Q(0))
I = (Q(0), Q(1))
PI = (Q(1), Q(1))
BETA = (Q(1, 2), Q(1, 2))


def plus(z, w):
    return z[0] + w[0], z[1] + w[1]


def scale(k, z):
    return k * z[0], k * z[1]


def mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c


def conj(z):
    return z[0], -z[1]


def norm(z):
    return z[0]**2 + z[1]**2


def cstep(z):
    return mul(BETA, conj(z))


def dstep(z):
    return mul(BETA, z)


def coordinates(z, reflected):
    # reflected basis (1,beta); holomorphic basis (1,i).
    a, b = z
    return (a-b, 2*b) if reflected else (a, b)


def output(z, w):
    return -coordinates(z, True)[1]/8 + coordinates(w, False)[0]/4


def coeffs(n, reflected=True):
    z = w = ONE
    out = []
    for _ in range(n):
        out.append(output(z, w))
        z, w = (cstep(z) if reflected else dstep(z)), dstep(w)
    return out


def assert_eq(a, b):
    if a != b:
        raise AssertionError((a, b))


def add_ec(P, R, p, a=-1):
    if P is None:
        return R
    if R is None:
        return P
    x, y = P
    u, v = R
    if x == u and (y+v) % p == 0:
        return None
    if x == u:
        slope = (3*x*x+a)*pow(2*y, -1, p) % p
    else:
        slope = (v-y)*pow(u-x, -1, p) % p
    X = (slope*slope-x-u) % p
    return X, (slope*(x-X)-y) % p


def points(p, a):
    return [None] + [(x, y) for x in range(p) for y in range(p)
                     if (y*y-x*x*x-a*x) % p == 0]


def quotient(P, p):
    if P is None or P == (0, 0):
        return None
    x, y = P
    inv = pow(x, -1, p)
    return (x-inv) % p, y*(1+inv**2) % p


def normalize(P, i, p):
    if P is None:
        return None
    x, y = P
    return x*pow((1+i)**2, -1, p)%p, y*pow((1+i)**3, -1, p)%p


def ec_checks():
    receipt = []
    for p in (3, 5, 7, 13, 17, 19, 29, 37, 41, 43, 61, 73):
        domain, target = points(p, -1), set(points(p, 4))
        fibers = {}
        roots_i = [i for i in range(p) if (i*i+1)%p == 0]
        for P in domain:
            image = quotient(P,p)
            assert image in target
            partner = add_ec(P,(0,0),p)
            assert partner != P
            assert_eq(quotient(partner,p),image)
            fibers.setdefault(image,set()).add(P)
            for i in roots_i:
                cm = None if P is None else ((-P[0])%p, i*P[1]%p)
                assert_eq(normalize(image,i,p),add_ec(P,cm,p))
            for R in domain:
                assert_eq(quotient(add_ec(P,R,p),p),
                          add_ec(image,quotient(R,p),p,a=4))
        assert all(len(f)==2 for f in fibers.values())
        assert_eq(len(domain),len(target))
        # Surjectivity on algebraic closure is not surjectivity on F_p.
        assert_eq(2*len(fibers),len(target))
        receipt.append({"p":p,"points":len(domain),"image":len(fibers),
                        "homomorphism_pairs":len(domain)**2,
                        "cm_orientations":len(roots_i)})
    return receipt


def digits(r):
    """Gaussian integers sum d_j*pi^j, d_j in {0,1}."""
    reps=[ZERO]
    power=ONE
    for _ in range(r):
        reps += [plus(z,power) for z in reps]
        power=mul(power,PI)
    return reps,power


def residue(z,power):
    """Key and character arguments for Z[i]/power Z[i]."""
    n=norm(power)
    a,b=mul(z,conj(power))
    assert n.denominator == a.denominator == b.denominator == 1
    return int(a%n), int(b%n)


def spectral_checks():
    # Pairing exp(2pi i Re(t*z/power)); t,z Gaussian residues.
    # Exact roots-of-unity histograms certify orthogonality without floats.
    receipt=[]
    for r in range(1,9):
        R, power=digits(r)
        N=2**r
        assert_eq(norm(power),N)
        assert_eq(len({residue(z,power) for z in R}),N)
        # Character order distribution via image denominators.
        from math import gcd
        orders={}
        for t in R:
            a,b=residue(t,power)
            order=N//gcd(N,a,b)
            orders[order]=orders.get(order,0)+1
            h=[0]*N
            for z in R:
                h[residue(mul(t,z),power)[0]]+=1
            for j, count in enumerate(h):
                assert_eq(count,N//order if j%(N//order)==0 else 0)
        assert_eq(orders[1],1)
        # For r>=2 the group is not cyclic (including depth 8).
        assert_eq(max(orders),2**((r+1)//2))
        receipt.append({"depth":r,"kernel":N,"character_orders":orders})
    return receipt


def packet_checks(depth=12):
    # Two runs 0^k1 0^l1 in uniform Gaussian-adic digits. Use fresh
    # prefixes, not the same sample twice; exact finite-cylinder test.
    counts={}
    censored=0
    for bits in product((0,1),repeat=depth):
        ones=[i for i,b in enumerate(bits) if b]
        if len(ones)<2:
            censored+=1
            continue
        k,l=ones[0],ones[1]-ones[0]-1
        counts[k,l]=counts.get((k,l),0)+1
    for k in range(depth-1):
        for l in range(depth-1-k):
            assert_eq(counts[k,l],2**(depth-k-l-2))
    assert_eq(censored,depth+1)
    assert_eq(sum(counts.values())+censored,2**depth)
    # Positive source layer compiler, exact rational check at points,
    # including the limiting endpoint via the normalized layer factors.
    for j in range(33):
        x=Q(j,32)
        u=x-x*x/2
        v=x*x/2
        assert_eq((1-u)*(1-v), (2-x*x)*(x*x-2*x+2)/4)
        if j!=32:
            R=(1-x)/(4*(1-u)*(1-v))
            assert_eq(R,(4-2*x**3-x**4-x**5)/(16-x**8))
            for M in (1,2,4,8):
                partial=(1-x)/4*sum(u**k*v**(n-k)
                       for n in range(M) for k in range(n+1))
                assert 0 <= R-partial <= Q(M+2,2**(M+1))*R
    # Criticality from the geometric expectation E 2^-a = 1/3.
    # Finite affine controls with exactly two valuations <= 4, over
    # all odd residue classes modulo 2^10.
    controls=[]
    for m in (1,3,5,7,11):
        def step(x):
            v=m*x+1
            a=(v&-v).bit_length()-1
            return v>>a,a
        hist={}
        for x in range(1,2**10,2):
            y,a=step(x)
            _,b=step(y)
            hist[a,b]=hist.get((a,b),0)+1
        for a,b in product(range(1,5),repeat=2):
            assert_eq(hist[a,b],2**(9-a-b))
        controls.append({"multiplier":m,"checked_pairs":16,
                         "mean_scale":str(Q(m,3))})
    return {"prefix_depth":depth,"prefixes":2**depth,
            "complete_run_pairs":len(counts),"censored_prefixes":censored,
            "affine_controls":controls}


def carry(digits_in, impulse):
    """Gaussian radix pi=1+i ripple carry; signed complex carries matter."""
    c=impulse
    out=[]
    history=[]
    for d in digits_in:
        a,b=plus((d,0),c)
        e=int((a+b)%2)
        numerator=(a-e,b)
        c=scale(Q(1,2),mul(numerator,conj(PI)))
        assert all(v.denominator==1 for v in c)
        out.append(e)
        history.append(c)
    return out,c,history


def carry_checks():
    receipt=[]
    for r in range(1,9):
        reps,power=digits(r)
        N=2**r
        orbit_counts=[]
        for impulse in (ONE,I,PI,(Q(2),Q(1))):
            orbit={residue(scale(m,impulse),power) for m in range(N)}
            orbit_counts.append(len(orbit))
        # A single lattice seam cannot exhaust the two-dimensional kernels.
        assert_eq(orbit_counts[0],2**((r+1)//2))
        assert_eq(orbit_counts[1],orbit_counts[0])
        assert_eq(len({residue(plus(scale(a,ONE),scale(b,I)),power)
                       for a,b in product(range(orbit_counts[0]),repeat=2)}),N)
        for bits in product((0,1),repeat=r):
            z=ZERO
            P=ONE
            for b in bits:
                z=plus(z,scale(b,P))
                P=mul(P,PI)
            for impulse in (ONE,I,PI,(Q(2),Q(1))):
                out,c,hist=carry(bits,impulse)
                value=ZERO
                P=ONE
                for d in out:
                    value=plus(value,scale(d,P))
                    P=mul(P,PI)
                assert_eq(plus(value,mul(c,power)),plus(z,impulse))
                # Independent residue oracle and phase transport for every character.
                assert_eq(residue(value,power),residue(plus(z,impulse),power))
                for t in (ONE,I,PI):
                    phase=residue(mul(t,impulse),power)[0]
                    before=residue(mul(t,z),power)[0]
                    after=residue(mul(t,value),power)[0]
                    assert_eq(after,(before+phase)%N)
        receipt.append({"depth":r,"states":N,"single_seam_orbit":orbit_counts[0],
                        "joint_seams_orbit":N,"impulse_orbits":orbit_counts,
                        "carry_comparisons":4*N,"phase_comparisons":12*N})
    # Mutant: ordinary one-bit carry instead of Gaussian carry. 1+1 is
    # NOT represented by digits (0,1) in base 1+i, modulo pi^3.
    _,power=digits(3)
    assert residue((Q(2),Q(0)),power)!=residue(PI,power)
    out,c,history=carry((1,0,0),ONE)
    assert_eq(out,[0,0,1])
    return {"depths":receipt,"binary_carry_mutation_rejected":True,
            "one_plus_one_depth_3":out,
            "signed_carry_trace":[list(map(str,x)) for x in history]}


def source_solenoid_checks():
    """Exact authentic two-lane arithmetic recurrence plus depth-eight transport."""
    from observational_succ.bbp_atomic_substrate import exact_forcing
    from observational_succ.bbp_natural_carrier import orbit_state
    from observational_succ.succ_internal_matrix_walk import original_state
    from math import floor
    z=w=ONE
    left,right=[],[]
    for m in range(8):
        left.append(-coordinates(z,True)[1]/8)
        right.append(coordinates(w,False)[0]/4)
        z,w=cstep(z),dstep(w)
    assert_eq([a+b for a,b in zip(left,right)],coeffs(8))
    states=[ZERO]
    selected=Q()
    forcing=[]
    seam_checks=0
    phase_checks=0
    # Exact all rational coordinates and independent original source oracle.
    for n in range(1,65):
        R=tuple(16*sum(c[m]/(8*(n-1)+m+1) for m in range(8))
                for c in (left,right))
        forcing.append(R)
        assert_eq(sum(R),exact_forcing(n))
        previous=states[-1]
        state=plus(scale(16,previous),R)
        states.append(state)
        selected=16*selected+exact_forcing(n)
        assert_eq(sum(state),selected)
        assert_eq(selected,orbit_state(n).rational)
        assert_eq(selected,original_state(n))
        # Deliberate sign mutation: its first state is the negative.
        if n==1:
            assert -selected != orbit_state(n).rational
        # Signed winding in each real lane; carries are the actual source marks.
        old_wind=tuple(floor(k) for k in previous)
        phase=tuple(k-floor(k) for k in previous)
        signed_impulse=tuple(floor(16*a+b) for a,b in zip(phase,R))
        wind=tuple(floor(k) for k in state)
        assert_eq(wind,tuple(16*a+b for a,b in zip(old_wind,signed_impulse)))
        for r in (1,2,3,8):
            _,power=digits(r)
            bits=[]
            m=tuple(map(Q,wind))
            for _ in range(r):
                a,b=m
                d=int((a+b)%2)
                bits.append(d)
                m=scale(Q(1,2),mul((a-d,b),conj(PI)))
            # Carry from 16*old winding, then actual two-lane source impulse.
            old=scale(16,tuple(map(Q,old_wind)))
            d_old=[]
            for _ in range(r):
                a,b=old
                d=int((a+b)%2)
                d_old.append(d)
                old=scale(Q(1,2),mul((a-d,b),conj(PI)))
            out,_,_=carry(d_old,tuple(map(Q,signed_impulse)))
            assert_eq(out,bits)
            seam_checks+=1
            # Compare selected characters through phase numerator mod 1.
            for t in (ONE,I,PI,(Q(1),Q(-1))):
                q=scale(Q(1,norm(power)),mul(t,conj(power)))
                phase_new=mul(q,state)[0]%1
                phase_affine=(16*mul(q,previous)[0]+mul(q,R)[0])%1
                assert_eq(phase_new,phase_affine)
                phase_checks+=1
        for k in range(1,min(n,4)+1):
            expected=plus(states[n-k],
                tuple(sum(forcing[n-j-1][i]/16**(k-j) for j in range(k))
                      for i in (0,1)))
            assert_eq(scale(Q(1,16**k),state),expected)
    det=forcing[0][0]*forcing[1][1]-forcing[0][1]*forcing[1][0]
    assert det!=0
    return {"source_steps":64,"selected_identity":True,
            "canonical_orbit_comparisons":128,"minus_sign_control_rejected_at":1,
            "carry_checks":seam_checks,"phase_checks":phase_checks,
            "first_two_forcing_vectors":[list(map(str,R)) for R in forcing[:2]],
            "forcing_vector_determinant":str(det),
            "noncollinear_forcing":True,
            "limit":"Algebraic transport only; no actual dense orbit certificate."}


def main():
    from observational_succ.bbp_atomic_substrate import (
        atomic_coefficient, compiled_forcing, exact_forcing, QUADRATIC_BLOCK,
        COMPLEX_BLOCK, INPUT_VECTOR, OUTPUT_ROW)
    from observational_succ.farey_gauss_defect import oily_defect_interval
    # Compare exact reflected and holomorphic linear lifts with inherited
    # immutable BBP implementation, not coefficients fitted to this experiment.
    C=tuple(zip(*(coordinates(cstep(z),True) for z in (ONE,BETA))))
    D=tuple(zip(*(coordinates(dstep(z),False) for z in (ONE,I))))
    assert_eq(C,QUADRATIC_BLOCK)
    assert_eq(D,COMPLEX_BLOCK)
    assert_eq((*coordinates(ONE,True),*coordinates(ONE,False)),INPUT_VECTOR)
    assert_eq(OUTPUT_ROW,(0,Q(-1,8),Q(1,4),0))
    c=coeffs(128)
    assert_eq(c,[atomic_coefficient(m) for m in range(128)])
    assert_eq(c[:8],[Q(1,4),0,0,Q(-1,8),Q(-1,16),Q(-1,16),0,0])
    bad=coeffs(128,reflected=False)
    # Orientation deletion must fail at a concrete coefficient.
    mismatch=next(m for m in range(128) if c[m]!=bad[m])
    assert_eq(mismatch,2)
    for m in range(8,128):
        assert_eq(c[m],c[m-8]/16)
    for n in range(1,129):
        observed=16*sum(c[m]/(8*(n-1)+m+1) for m in range(8))
        assert_eq(observed,compiled_forcing(n))
        assert_eq(observed,exact_forcing(n))
    z=w=ONE
    returns=[]
    for r in range(1,9):
        z,w=cstep(z),dstep(w)
        returns.append([r,list(map(str,z)),list(map(str,w))])
        assert_eq(norm(z),Q(1,2**r))
        assert_eq(norm(w),Q(1,2**r))
    assert_eq(z,(Q(1,16),0))
    assert_eq(w,(Q(1,16),0))
    lo,hi=oily_defect_interval(64)
    assert lo>Q(7,16*11)>0
    # Proof of dyadic tower semantics, modular map, actual source weighting.
    result={"status":"PASS","coefficient_comparisons":128,
            "forcing_comparisons":128,"orientation_mutation_first_mismatch":mismatch,
            "orientation_mutation_values":[str(c[mismatch]),str(bad[mismatch])],
            "atom_lifts":returns,"finite_field_checks":ec_checks(),
            "gaussian_character_checks":spectral_checks(),
            "packet_checks":packet_checks(),"solenoid_carry_checks":carry_checks(),
            "actual_source_solenoid":source_solenoid_checks(),"omega_64_certifies_positive_steps_from":11,
            "limits":"finite exact assertions; no normality, RH, Collatz convergence, or novelty certification"}
    print(json.dumps(result,indent=2,sort_keys=True))


if __name__ == "__main__":
    main()

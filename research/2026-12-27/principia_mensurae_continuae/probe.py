"""Reproducible exact and labelled numerical controls for MC-01–08."""
from continuum import *
from itertools import product
from math import isclose
import json

def reject(fn):
    try:fn()
    except ValueError:return True
    raise AssertionError("mutated or unpaid input accepted")

def run_probe(max_depth=12):
    words=lifts=cuts=0
    for n in range(11):
        seen=set()
        for w in product((0,1),repeat=n):
            c=Cylinder.word(w);words+=1;seen.add(c.r)
            assert c.C==P_word(w,3)
            if w:
                assert Cylinder.word(w[:-1]).extend(w[-1])==c
                for i in range(n+1):
                    assert Cylinder.word(w[:i]).then(Cylinder.word(w[i:]))==c
                    cuts+=1
            for k in (-2,0,3):
                x=c.r+c.L*k
                assert parity_word(x,n)==w and orbit(x,n)[-1]==c.replay(x)
                assert c.weight(x)==1 and c.extend(1-orbit(x,n)[-1]%2).weight(x)==0
                lifts+=1
        assert len(seen)==2**n

    acceler=0
    for V in range(1,11):
        for internal in product((0,1),repeat=V-1):
            cuts0=[i for i,b in enumerate((1,)+internal) if b]+[V]
            w=tuple(b-a for a,b in zip(cuts0,cuts0[1:]))
            R=OddCylinder.from_word(w)
            for k in (0,1,3):
                x=R.r+R.L*k; y=x
                for a in w:
                    v=3*y+1
                    assert (v&-v)==2**a
                    y=v//2**a
                assert y==R.s+R.H*k
                acceler+=1

    # Independent numerical sums with explicit omitted-tail bound (roundoff
    # is diagnostic only; the analytic identity and rational controls prove).
    max_error=0.;max_phase_error=0.;phase_checks=0;mask_checks=0
    M=2048
    for L in (1,2,3,4,8,16,32):
        for t in (Q(-17,7), Q(1,2),Q(27)+Q(1,100),Q(11)):
            parts=[]
            for r in range(L):
                a=mask(t,r,L);parts.append(a)
                # Center sum at a nearby lift so |u/L|<=1/2.
                u=(t-r+Q(L,2))%L-Q(L,2)
                expect=sum(kernel(u-L*k) for k in range(-M,M+1))
                err=abs(a-expect);max_error=max(err,max_error)
                assert err<=2/(9*L*L*(M-0.5))+1e-10
                # Distinct finite Fourier implementation, with exact terms.
                v=complex_terms((A,(f*t+p)%1) for f,A,p in coefficients(L,r))
                assert abs(v-a)<2e-12
                assert abs(a-mask(t,r,L*2)-mask(t,r+L,L*2))<2e-12
                mask_checks+=1
            assert abs(sum(parts)-1)<2e-12
    for u in (Q(-3,7),Q(0),Q(1,2),Q(23,11)):
        for theta in (Q(0),Q(1,9),Q(1,2),Q(5,7)):
            terms=phase_terms(u,theta);v=complex_terms(terms)
            expected=sum(kernel(u-k)*cmath.exp(2j*pi*float(theta*k%1))
                         for k in range(-M,M+1))
            err=abs(v-expected);max_phase_error=max(err,max_phase_error)
            assert err<=2/(9*(M-float(abs(u))))+1e-10
            assert abs(abs(v)**2-visibility_sq(u,theta))<2e-12
            direct=sum(mask(u,d,2)*cmath.exp(2j*pi*float(theta*d))*
                       complex_terms(phase_terms((u-d)/2,2*theta)) for d in (0,1))
            assert abs(v-direct)<2e-12
            phase_checks+=1
    # Joint cancellation: two nontrivial marginal phases are attenuated,
    # yet their joint phase has unit modulus. No independence assumption.
    R=Cylinder.word((1,0,1))
    t=Q(R.r)+Q(R.L,3);alpha=Q(1,2*R.L);beta=-Q(1,2*R.H)
    joint=rail_character(t,R,alpha,beta)
    assert abs(abs(complex_terms(joint))-1)<1e-12
    assert abs(abs(complex_terms(rail_character(t,R,alpha,0)))-.5)<1e-12
    assert abs(abs(complex_terms(rail_character(t,R,0,beta)))-.5)<1e-12
    assert reject(lambda:rail_character(R.r+1,R))

    # Actual native paid masks at their historical first birth, not an assumed
    # free binary or deep ternary observer.
    paid=[]
    for d in (1,2,3):
        paid+=paid_turns(d,[R.s+R.H*k for k in (0,1,2,-1)])
        assert reject(lambda:paid_turns(d,[R.s],first_birth(3,d)-1))
    assert len({row["turn"] for row in paid if row["depth"]==1})==1
    assert len({row["turn"] for row in paid if row["depth"]==3})==3
    # Compare quotient and raw endpoint characters. Endpoint rail has H=9.
    assert R.H==9
    assert paid_turns(1,[0,1])[1]["turn"]=="1/3"

    # Finite native Gamma: carry, ranks and full chronological word survive
    # inversion separately. For t=1/2 first branch weights are exactly 1/2.
    a=gamma_lanes((0,));b=gamma_lanes((1,))
    assert abs(mask(Q(1,2),0,2)-.5)<1e-14
    assert abs(mask(Q(1,2),1,2)-.5)<1e-14
    for key in a:
        raw=tuple((x+y)/Q(2) for x,y in zip(a[key]["raw"],b[key]["raw"]))
        mix=tuple((x+y)/2 for x,y in zip(a[key]["dressed"],b[key]["dressed"]))
        assert gamma(raw,Q(3,2),3)==mix
        assert gamma(mix,-Q(3,2),3)==raw
    for w in ((1,1,0,1,1,1),(1,0)*12,(0,1)*12,(1,)*16):
        gamma_lanes(w)
    assert reject(lambda:Cylinder(R.bits,R.r,R.s,R.L,R.H,R.C+1))
    assert reject(lambda:R.replay(R.r+1))
    for x,exact in ((1,Q(3,4)),(2,Q(1,4)),(0,Q(0)),(-1,Q(1))):
        v=address_prefix(x,32)
        assert v<=exact<=v+Q(1,3**32)

    # Independent literal finite seed census and exact rational quadrature.
    # Direct finite sum controls integral test, including empty/finite cells.
    quadrature=0
    for first,stride,count,p in product((1,13,27),(1,2,16,128),range(16),(2,3,5)):
        L,U=reciprocal_bounds(first,stride,count,terms=3,power=p)
        M0=sum((Q(1,(2*(first+stride*j)-1)**p) for j in range(count)),Q())
        assert L<=M0<=U
        quadrature+=1
    census=[];cap=4095;previous=set(range(13,cap+1,2))
    for n in range(max_depth+1):
        cells=list(survivor_cells(n));xs=points_through(cells,cap)
        direct={x for x in previous if safe_extremal(x,n)}
        assert xs==direct and xs<=previous
        previous=xs
        lo,hi=survivor_mass(cells,terms=16)
        # Independent dyadic sum on actual finite census and a global
        # integral majorant for ALL integers beyond cap.
        G=2**64;terms=[Q(G,(2*x-1)**2) for x in xs]
        local_lo=Q(sum(v.__floor__() for v in terms),G)
        local_hi=Q(sum(ceil(v) for v in terms),G)+Q(1,2*(2*cap-1))
        assert lo<=local_hi and local_lo<=hi
        minimum=min(I["first"] for _,I in cells)
        assert minimum in xs and lo<=hi
        if census:assert lo<=Q(census[-1]["upper"])
        p=32
        moment_lo,moment_hi=survivor_mass(cells,terms=4,bits=512,power=p)
        decoded=pin_minimum(moment_lo,moment_hi,p)
        assert decoded==minimum
        assert pin_minimum(Q(),moment_hi,p) is None
        census.append(dict(depth=n,cells=len(cells),minimum=minimum,
                           census_cap=cap,census_count=len(xs),lower=str(lo),
                           upper=str(hi),lower_decimal=float(lo),upper_decimal=float(hi),
                           cap_excluded=cap_excluded(hi,cap),moment_power=p,
                           moment_lower=str(moment_lo),moment_upper=str(moment_hi),
                           spectral_minimum=decoded))
    # Independent high-order aperture holdout: arbitrary odd subset,
    # not fitted to or claimed to be a Collatz survivor family.
    holdout_m=703;holdout_p=2*holdout_m
    h0=Q(1,(2*holdout_m-1)**holdout_p)
    # Exact enclosure for all odd >=703, widened by a quarter atom.
    low,high=reciprocal_bounds(holdout_m,2,None,terms=3,power=holdout_p)
    assert pin_minimum(low-h0/4,high+h0/8,holdout_p,cap=holdout_m)==holdout_m
    # Density is no detector of fixed-source survival: nested cylinders.
    for n in (1,4,16,32,50):
        L=2**n;assert mask(27,27%L,L)==1
        assert mask(Q(1,2),27%L,L)>0
    assert abs(mask(Q(1,2),27,2**50)-kernel(Q(1,2)-27))<1e-15
    return dict(status="PASS: exact arithmetic and bounded diagnostic sums",
                shortened_words=words,signed_source_lifts=lifts,cuts=cuts,
                accelerated_lifts=acceler,numerical_mask_checks=mask_checks,
                numerical_phase_checks=phase_checks,
                numerical_max_mask_tail_error=max_error,
                numerical_max_phase_tail_error=max_phase_error,
                paid=paid,joint_cancel=[(str(a),str(p)) for a,p in joint],
                exact_quadrature_controls=quadrature,pascal=census,
                synthetic_aperture=dict(minimum=holdout_m,power=holdout_p),
                controls=["wrong carry and wrong source rejected",
                          "unborn Talisman rejected",
                          "attenuated marginals, unit joint visibility",
                          "vanishing Haar density, persistent integer atom"])

if __name__=="__main__":
    print(json.dumps(run_probe(),indent=2,sort_keys=True))

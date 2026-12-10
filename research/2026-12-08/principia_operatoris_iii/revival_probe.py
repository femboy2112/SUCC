"""Finite controls for REVIVAL_AND_READOUT.md and PASSBAND.md (standard library)."""

import cmath
import json
import math
from fractions import Fraction as F


def e(turn):
    return cmath.exp(-2j*math.pi*float(turn % 1))


def b(turn):
    t = turn % 1
    return t*t - t + F(1,6)


def bernoulli(first, second=None):
    """The omitted second cloud denotes Haar; b has mean zero."""
    atoms = [(x, F(1,len(first))) for x in first]
    if second:
        atoms += [(x, -F(1,len(second))) for x in second]
    return sum(w*v*b(x-y) for x,w in atoms for y,v in atoms)


def arctan(inv, count):
    return sum(F((-1)**j, (2*j+1)*inv**(2*j+1)) for j in range(count))


def native(size, extra):
    end = 2*size + extra
    kicks = [F(0)] + [F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
                        for n in range(1,end+25)]
    phases = [F(0)]
    for j in range(1,end+1):
        phases.append((16*phases[-1]+kicks[j]) % 1)
    # Independent BBP completion from Machin's identity and alternating series.
    count = 80
    pi_ref = 16*arctan(5,count) - 4*arctan(239,count)
    pi_error = F(16, (2*count+1)*5**(2*count+1)) + F(4, (2*count+1)*239**(2*count+1))
    z = [(16**n*pi_ref/16) % 1 for n in range(end+1)]
    angular_error = 16**end*pi_error/16
    assert angular_error < F(1,10**23)
    def tail(n):
        return sum(kicks[n+j]/16**j for j in range(1,23))
    shift = [32*size**3*(tail(n)-tail(n+1)) for n in range(size,2*size)]
    # At each clock n>=B the discarded portion of either tail is bounded
    # by kicks[B+23] /(15 * 16^22). The difference of two omitted tails
    # also obeys this bound by positivity and monotonicity.
    shift_error = 32*size**3*kicks[size+23]/(15*16**22)
    return phases,z,angular_error,shift,shift_error


def wave_revival():
    modes = {-3: 0.4j, -2: 0.5, 0: 1, 1: 0.8, 4: -0.3j}
    def wave(x, time):
        return sum(v*e(h*h*time-h*x) for h,v in modes.items())
    quarter_errors, mixture_gaps, reverse_errors = [], [], []
    for j in range(23):
        x=F(j,23)
        original, translated=wave(x,0),wave(x-F(1,2),0)
        direct=wave(x,F(1,4))
        recovered=((1-1j)*original+(1+1j)*translated)/2
        quarter_errors.append(abs(direct-recovered))
        reverse_errors.append(abs(direct-((1+1j)*original+(1-1j)*translated)/2))
        mixture_gaps.append(abs(abs(direct)**2-(abs(original)**2+abs(translated)**2)/2))
        assert abs(wave(x,F(1,2))-translated)<1e-12 and abs(wave(x,1)-original)<1e-12
    assert max(quarter_errors)<1e-12 and max(mixture_gaps)>0.3 and max(reverse_errors)>0.5
    matching = [q for q in range(2,301)
                if all((h*h%q==0)==(h%16==0) for h in range(math.lcm(q,16)))]
    assert matching==[128,256] and (4*4)%16==0
    return {"quarter_error":max(quarter_errors),"incoherent_max_density_gap":max(mixture_gaps),
            "complex_conjugate_coefficients_error":max(reverse_errors),
            "tested_denominators_through":300,"matching_denominators":matching}


def mean_mode(h, atoms):
    return sum(e(h*x) for x in atoms)/len(atoms)


def shell_revival(size, p, z, error):
    indices=range(size,2*size)
    raw=[p[n] for n in indices]
    complete=[z[n] for n in indices]
    eps=F(1,(8*size+1)*(8*size+2))
    max_dev=max(min((u-v)%1,(v-u)%1) for u,v in zip(raw,complete))
    assert max_dev+error<=eps
    after=[16*x%1 for x in raw]
    j0, j16=bernoulli(raw),bernoulli(after)
    average=j0-j16/256
    assert average>=0
    inv=math.sqrt(float(bernoulli(raw,after)))
    complete_after=[16*x%1 for x in complete]
    assert bernoulli(complete,complete_after)==bernoulli([z[size]],[z[2*size]])/size**2
    d_bound=17*math.sqrt(2*float(eps))+1/(math.sqrt(2)*size)
    assert inv<=d_bound
    cutoff=1024
    weights=[abs(mean_mode(h,raw))**2/(math.pi*h)**2 for h in range(1,cutoff+1)]
    timed=[sum(w*abs(1-e(F((h*h*j)%128,128)))**2 for h,w in enumerate(weights,1))
           for j in range(128)]
    truncated=sum(timed)/(2*128)
    from_modes=sum(w for h,w in enumerate(weights,1) if h%16)
    assert abs(truncated-from_modes)<1e-12
    gap=float(average)-truncated
    tail_budget=1/(math.pi**2*cutoff)
    assert -1e-14<=gap<=tail_budget
    assert 4*math.sin(math.pi/128)**2*from_modes<=timed[1]+1e-15
    assert timed[1]<=4*from_modes+1e-15
    # Equal finite grids include off-diagonal contributions. A point locked
    # at zero is invariant; uniform n-grid is a separate finite, non-Haar case.
    assert bernoulli([F(0)])*F(255,256)==F(255,1536)
    uniform=[F(i,13) for i in range(13)]
    assert bernoulli(uniform)==F(1,6*13**2)
    return {"B":size,"raw_energy_exact":str(j0),"projected_energy_exact":str(average),
            "truncation_cutoff":cutoff,"averaged_revival":truncated,"spectral_tail_observed":gap,
            "spectral_tail_bound":tail_budget,"radix_defect_measured":inv,"radix_defect_upper":d_bound,
            "raw_completed_max_distance":float(max_dev),"raw_completed_distance_upper":float(eps),
            "completion_precision_turns":float(error)}


def helstrom(j):
    """Brute-force all real projectors in the two-dimensional real density block."""
    s=math.sqrt(j*(1-j))
    def success(angle, offdiag):
        a,b=math.cos(angle),math.sin(angle)
        return (1+j*(b*b-a*a)+2*offdiag*a*b)/2
    angles=[math.pi*k/4096 for k in range(4097)]
    measured=max(success(t,s) for t in angles)
    dephased=max(success(t,0) for t in angles)
    target=(1+math.sqrt(j))/2
    assert -1e-14<=target-measured<2e-7 and abs(dephased-(1+j)/2)<1e-14
    assert abs(success(math.pi/2,s)-dephased)<1e-14
    return {"J":j,"coherent_projector_grid":measured,"coherent_exact":target,
            "dephased_projector_grid":dephased}


def passband(size,p,z,error,shift,shift_error,h,m):
    ns=range(size,2*size)
    raw=[p[n] for n in ns]
    f=[F(size,n)**3 for n in ns]
    jx=bernoulli(raw,[(v+u)%1 for v,u in zip(raw,f)])
    eps=F(1,(8*size+1)*(8*size+2))
    w=[e(h*z[n]) for n in ns]
    target=sum(w)/size
    budget=31/15
    coeffs=[]
    cells=[]
    exact_chronology=max(abs(e(h*16*z[n])-e(h*z[n+1])) for n in ns)
    permuted=list(reversed([z[n] for n in ns]))
    wrong=max(abs(e(16*h*x)-e(h*y)) for x,y in zip(permuted,permuted[1:]))
    assert exact_chronology<1e-14 and wrong>0.1
    for j in range(m):
        k=h*16**j
        unshifted=mean_mode(k,[z[n] for n in ns])
        assert abs(unshifted-target)<=2*j/size+1e-12
        signed=mean_mode(k,raw)-mean_mode(k,[(v+u)%1 for v,u in zip(raw,f)])
        assert abs(signed)<=math.pi*abs(k)*math.sqrt(float(jx))+1e-12
        cshift=sum(e(k*(z[n]+u)) for n,u in zip(ns,f))/size
        assert abs(unshifted-cshift-signed)<=4*math.pi*abs(k)*float(eps)+1e-12
        left=sum(v*e(k*u) for v,u in zip(w,f))/size
        assert abs(cshift-left)<=(2*j+6*math.pi*abs(k)*j)/size+1e-12
        # Midpoint quadrature per whole clock cell. For exp(-2pi i k t^-3)
        # sup |second derivative| <= 24 pi |k| + 36 pi^2 k^2.
        curvature=24*math.pi*abs(k)+36*(math.pi*k)**2
        per_cell=math.ceil(math.sqrt(curvature/(24*0.0008))/size)
        panels=size*per_cell
        quad_error=curvature/(24*panels**2)
        c=0j
        for n,v in zip(ns,w):
            c+=v*sum(e(k*(size/(n+(i+0.5)/per_cell))**3) for i in range(per_cell))/panels
        c_bound=quad_error
        assert abs(left-c)<=3*math.pi*abs(k)/size+c_bound
        price=math.pi*abs(k)*math.sqrt(float(jx))+4*math.pi*abs(k)*float(eps)
        cost=(4*j+(6*j+3)*math.pi*abs(k))/size
        assert abs(target-c)<=price+cost+c_bound+1e-12
        cells.append({"k":k,"raw_signed_mode":abs(signed),"common_clock_coefficient_abs":abs(c),
                      "reindex_gap":abs(cshift-left),"cell_integral_gap":abs(left-c),
                      "midpoint_error_bound":quad_error})
        coeffs.append(abs(c)+quad_error)
    assert sum(x*x for x in coeffs)<=budget
    assert m>budget  # wrong constant shift and locked w=1 yields sum m.
    proxy_native_gap=max(abs(t-s) for t,s in zip(f,shift))
    assert proxy_native_gap+shift_error<=F(45,16*size)
    native_j=bernoulli(raw,[(v+u)%1 for v,u in zip(raw,shift)])
    K=abs(h)*16**(m-1)
    final=math.sqrt(budget/m)+math.pi*K*math.sqrt(float(jx))+4*math.pi*K*float(eps)
    final+=(4*(m-1)+(6*(m-1)+3)*math.pi*K)/size
    assert abs(target)<=final+1e-12
    return {"h":h,"M":m,"B":size,"observed_mode":abs(target),"bound":final,
            "Bessel_sum_with_quadrature_allowance":sum(x*x for x in coeffs),
            "Bessel_budget":budget,"constant_shift_locked_sum":m,"chronology_error":exact_chronology,
            "permuted_chronology_error":wrong,"transport":cells,
            "native_shift_vs_surrogate":float(proxy_native_gap),"shift_approximation_radius":float(shift_error),
            "max_orbit_phase_error_for_measured_modes":float(2*math.pi*K*error),
            "native_truncated_energy":float(native_j),"native_energy_error_upper":float(4*shift_error),
            "Helstrom_on_native_approximation":helstrom(float(native_j))}


def main():
    size=11
    p,z,error,shift,shift_error=native(size,3)
    result={"revivals":wave_revival(),"actual_raw_shell":shell_revival(size,p,z,error),
            "known_preparations":[helstrom(float(j)) for j in (0,F(7,32),F(1,2))],
            "passband":[passband(size,p,z,error,shift,shift_error,h,3) for h in (1,-2)]}
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    main()

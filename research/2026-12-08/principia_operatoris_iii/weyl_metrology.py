"""Ordinary Python 3 replay for WEYL_METROLOGY.md. No external packages."""

import cmath
import json
import math


def mean_integral(values, step):
    values = list(values)
    return step * complex(math.fsum(v.real for v in values),
                          math.fsum(v.imag for v in values))


def log_gamma(z):
    """Stirling expansion after a right shift, independently of packet quadrature."""
    correction = 0j
    while z.real < 30:
        correction += cmath.log(z)
        z += 1
    tail = 1 / (12*z) - 1 / (360*z**3) + 1 / (1260*z**5) - 1 / (1680*z**7)
    return (z - 0.5)*cmath.log(z) - z + math.log(2*math.pi)/2 + tail - correction


def packet(x, rank, chirp=0):
    y = math.exp(x)
    return cmath.exp((rank*x - y - math.lgamma(rank))/2 + 1j*chirp*y)


def packet_check():
    step = 1/64
    grid = [-42 + (k+0.5)*step for k in range(50*64)]

    def overlap(rank, a, b):
        return mean_integral((packet(x, rank).conjugate() * cmath.exp(1j*b*x)
                              * packet(x-a, rank) for x in grid), step)

    def analytic(rank, a, b):
        log_sech = -math.log(math.cosh(a/2))
        return cmath.exp(1j*a*b/2 + (rank+1j*b)*log_sech
                         + log_gamma(rank+1j*b) - math.lgamma(rank))

    rows = []
    for rank, a, b in [(2, 0, 0), (2, 0.73, 1.4), (3, -0.47, 2.1),
                       (7, 1.12, -0.82), (2.375, -0.27, -1.8)]:
        measured, predicted = overlap(rank, a, b), analytic(rank, a, b)
        rows.append({"rank": rank, "a": a, "b": b,
                     "complex_overlap": [measured.real, measured.imag],
                     "error": abs(measured-predicted)})
    assert max(row["error"] for row in rows) < 2e-12
    a, b = 0.73, 1.4
    sign_error = abs(overlap(2, a, b) - cmath.exp(-1j*a*b)*analytic(2, a, b))
    assert sign_error > 0.1
    return {"cases": rows, "reversed_midpoint_phase_error": sign_error}


def metrology_check():
    step, delta = 1/64, 1e-5
    grid = [-42 + (k+0.5)*step for k in range(50*64)]
    rows = []
    for rank, lam, chirp in [(2, 1, 0), (3, 1.7, 0), (7, 0.3, 0),
                             (3, 1.7, 0.5), (4.5, 0.73, -0.75)]:
        a = math.log(lam)
        states = [packet(x-a, rank, chirp) for x in grid]
        derivs = [(packet(x-a-delta, rank, chirp) - packet(x-a+delta, rank, chirp))
                  / (2*delta) for x in grid]
        tangency = mean_integral((s.conjugate()*d for s,d in zip(states, derivs)), step)
        qfi = 4*(mean_integral((abs(d)**2 for d in derivs), step).real - abs(tangency)**2)
        estimator = [math.exp(x)/rank for x in grid]
        variance = mean_integral(((e-lam)**2*abs(s)**2 for e,s in zip(estimator,states)), step).real
        mean = mean_integral((e*abs(s)**2 for e,s in zip(estimator,states)), step).real
        # Differentiate probabilities, including the phase-mutant family, before squaring.
        cfi_terms = []
        for x, s in zip(grid, states):
            if abs(s)**2 > 1e-280:
                dp = (abs(packet(x-a-delta,rank,chirp))**2
                      - abs(packet(x-a+delta,rank,chirp))**2) / (2*delta)
                cfi_terms.append(dp**2/abs(s)**2)
        cfi = mean_integral(cfi_terms, step).real
        expected = rank*(1+4*chirp**2)
        assert abs(qfi-expected) < 5e-7 and abs(cfi-rank) < 5e-7
        assert abs(mean-lam) < 1e-12 and abs(variance/lam**2 - 1/rank) < 1e-12
        if chirp:
            assert qfi-cfi > 1
        rows.append({"rank": rank, "lambda": lam, "chirp": chirp, "measured_log_scale_QFI": qfi,
                     "endpoint_Fisher": cfi, "expected_QFI": expected, "relative_variance": variance/lam**2})
    return rows


def zak_check():
    def pulse(x):
        return max(0, 1-abs(x-0.34)/4.1) * cmath.exp(1j*(0.18*x*x + x))

    def fiber(f, s, q, a, k):
        return [sum(f(s+(q*ell+j)*a)*cmath.exp(-1j*ell*k) for ell in range(-10,11))
                for j in range(q)]

    rows = []
    for q,a,s_fraction,k in [(3, 0.71, 0.4, 1.12), (5, 0.38, 0.71, -1.83),
                             (8, 0.32, 0.16, 1.7), (16, 0.28, 0.83, -0.43)]:
        s, b = a*s_fraction, 2*math.pi/(q*a)
        raw = fiber(pulse,s,q,a,k)
        translated = fiber(lambda x: pulse(x-a),s,q,a,k)
        modulated = fiber(lambda x: cmath.exp(1j*b*x)*pulse(x),s,q,a,k)
        twisted = [cmath.exp(-1j*k)*raw[-1], *raw[:-1]]
        t_err = max(abs(u-v) for u,v in zip(translated,twisted))
        z_err = max(abs(v-cmath.exp(1j*b*(s+j*a))*raw[j]) for j,v in enumerate(modulated))
        wrong = abs(translated[0]-raw[-1])
        assert max(t_err,z_err) < 2e-13 and wrong > 0.04
        rows.append({"q": q, "kappa": k, "shift_error": t_err, "clock_error": z_err,
                     "omitted_holonomy_error": wrong})
    return rows


def inverse_trace(matrix):
    """Trace of a dense inverse by row-pivoted Gauss–Jordan elimination."""
    n = len(matrix)
    work = [row[:] + [int(i==j) for j in range(n)] for i,row in enumerate(matrix)]
    for j in range(n):
        pivot = max(range(j,n), key=lambda i: abs(work[i][j]))
        work[j], work[pivot] = work[pivot], work[j]
        unit = work[j][j]
        assert abs(unit) > 1e-13
        work[j] = [v/unit for v in work[j]]
        for i in range(n):
            if i != j:
                factor = work[i][j]
                work[i] = [v-factor*p for v,p in zip(work[i], work[j])]
    return sum(work[i][n+i] for i in range(n))


def trace_check():
    rows = []
    for q in (2,3,5,8,13):
        for k in (0,0.48,-1.33,math.pi):
            shift = [[0j]*q for _ in range(q)]
            for j in range(q):
                shift[j][(j-1)%q] = cmath.exp(-1j*k) if j==0 else 1
            h = [[q*q*(int(i==j)-(shift[i][j]+shift[j][i].conjugate())/2)
                  for j in range(q)] for i in range(q)]
            if k:
                trace, predicted = inverse_trace(h), 0.5/math.sin(k/2)**2
            else:
                lifted = [[v+1/q for v in row] for row in h]
                trace = inverse_trace(lifted)-1
                predicted = (1-1/q**2)/6
            assert abs(trace-predicted) < 4e-11
            rows.append({"q": q, "kappa": k, "computed_trace": trace.real,
                         "formula_error": abs(trace-predicted)})
    return rows


def unitary_uncertainty():
    step = 1/64
    grid = [-42 + (k+0.5)*step for k in range(50*64)]
    rows = []
    for q, a, rank in [(2, 0.81, 3),(3, 1.27, 2),(5, 0.68, 7),(16, 0.4, 3)]:
        b = 2*math.pi/(q*a)
        z = mean_integral((abs(packet(x,rank))**2*cmath.exp(1j*b*x) for x in grid),step)
        t = mean_integral((packet(x,rank).conjugate()*packet(x-a,rank) for x in grid),step)
        u,v = 1-abs(z)**2, 1-abs(t)**2
        # Divide theorem (19) by A^2 to retain the q=2 limit.
        cot = 0.0 if q==2 else 1/math.tan(math.pi/q)
        gap = (cot*cot+2*cot)*u*v + u+v-1
        assert gap >= -1e-12
        rows.append({"q": q, "rank": rank, "a": a, "gap": gap})
    # q=2, Z and X Pauli matrices. Eigenstate (1,0) is equality.
    # With X replaced by identity this same state violates the claimed inequality.
    psi = [1,0]
    def variance(out):
        return 1-abs(sum(v*w for v,w in zip(psi,out)))**2
    clock = [psi[0], -psi[1]]
    flip = list(reversed(psi))
    identity = psi[:]
    good, bad = variance(clock)+variance(flip)-1, variance(clock)+variance(identity)-1
    assert good==0 and bad==-1
    return {"packet_cases":rows,"Pauli_eigenstate_gap":good,"commuting_mutant_gap":bad}


def marked_clock_check():
    """Integrate the original four-lane kernel, changing only the native clock."""
    def observed(N, other, b, lags):
        totals = [0.0,0.0,0j]
        step = 1/64
        for j in range(50*64):
            log_y = -42 + (j+0.5)*step
            y = math.exp(log_y)
            t = math.exp(-y/N)
            prefactor = (4+4*t+4*t*t+2*t**3+t**4)/(16-t**8)
            # y dy/y converts the equally spaced log coordinates to dy.
            common = y*t*N*(-math.expm1(-y/N))*prefactor
            for lag in lags:
                k=8*lag
                common *= -math.expm1(-k*y/N)*N/k
            rho = other/N
            totals[0] += common*math.exp(-y)
            totals[1] += common*math.exp(-rho*y)
            totals[2] += common*math.exp(-(1+rho)*y/2)*cmath.exp(1j*b*log_y)
        return totals[2]/math.sqrt(totals[0]*totals[1])

    rows = []
    for lags,rho,b in [((),2.0,1.3),((1,),0.75,-2.2),((1,3),1.5,0.0)]:
        rank=2+len(lags)
        norm=2*math.sqrt(rho)/(1+rho)
        predicted=norm**rank*cmath.exp(1j*b*math.log(2/(1+rho))
                                        + log_gamma(rank+1j*b)-math.lgamma(rank))
        errors=[]
        for n in [8,64,1024]:
            N,other=8*n,int(8*n*rho)
            forward=observed(N,other,b,lags)
            reverse=observed(other,N,b,lags)
            swap_error=abs(reverse-cmath.exp(1j*b*math.log(rho))*forward)
            assert swap_error<8e-14
            errors.append(abs(forward-predicted))
            rows.append({"n":n,"lags":list(lags),"clock_ratio":rho,"b":b,
                         "oriented_overlap":[forward.real,forward.imag],
                         "native_swap_error": swap_error,"endpoint_limit_error":errors[-1]})
        assert errors[2]<errors[1]<errors[0] and errors[2]<0.005
    return rows


def adjacent_decisions():
    """Compare optimal coherent and endpoint-only decisions on the same native pair."""
    rows = []
    for lags in [(), (2,), (1,3)]:
        rank = 2+len(lags)
        coherent_limit = math.sqrt(rank)/4
        endpoint_limit = math.exp(rank*math.log(rank)-rank-math.lgamma(rank))/2
        for n in [32, 256, 2048]:
            N = n*8
            # Integrate in log y, evaluating both native clock laws at common t.
            weights = []
            for j in range(50*128):
                y = math.exp(-42 + (j+0.5)/128)
                t = math.exp(-y/N)
                prefactor = (4+4*t+4*t*t+2*t**3+t**4)/(16-t**8)
                w = y*math.exp(-y-y/N)*N*(-math.expm1(-y/N))*prefactor
                for lag in lags:
                    k = lag*8
                    w *= -math.expm1(-k*y/N)*N/k
                weights.append((w,math.exp(-y/n)))
            z = math.fsum(w for w,_ in weights)
            z2 = math.fsum(w*ratio for w,ratio in weights)
            # Hellinger difference is stable when p and q are close.
            one_minus_H = math.fsum((math.sqrt(w/z)-math.sqrt(w*t/z2))**2
                                    for w,t in weights)/2
            coherent = n*math.sqrt(one_minus_H*(2-one_minus_H))/2
            endpoint = n*math.fsum(abs(w/z-w*t/z2) for w,t in weights)/4
            assert endpoint < coherent
            if n==2048:
                assert abs(coherent-coherent_limit)<0.001 and abs(endpoint-endpoint_limit)<0.001
            rows.append({"lags":list(lags),"n":n,"n_times_coherent_advantage":coherent,
                         "coherent_limit":coherent_limit,"n_times_endpoint_advantage":endpoint,
                         "endpoint_limit":endpoint_limit})
    return rows


def main():
    result = {"complex_overlap": packet_check(), "dilation_metrology": metrology_check(),
              "direct_integral": zak_check(), "twisted_trace": trace_check(),
              "Massar_Spindel": unitary_uncertainty(), "marked_native_clocks": marked_clock_check(),
              "adjacent_native_decisions": adjacent_decisions()}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

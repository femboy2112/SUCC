"""Independent finite port, commutator, sparse stress and optical checks."""
from fractions import Fraction as F
from itertools import product
from math import pi
import json
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp

from interior_probe import source
from geometry_probe import paired_terms


def labels():
    n = 0
    for q in [15, 17, 51, 255, 257]:
        pairs = set()
        for y in range(q):
            a, b = 15*y % q, 17*y % q
            assert (8*b-9*a) % q == y
            pairs.add((a,b))
            for k in [1, -15, 17, 255]:
                assert (-8*k*b+9*k*a+k*y) % q == 0
                n += 1
        assert len(pairs) == q
        if q == 255:
            assert len(set(b for a,b in pairs)) == 15
            assert len(set(a for a,b in pairs)) == 17
            assert len(set((8*a-9*b) % q for a,b in pairs)) < q
    return n


def commutator():
    # Direct complex matrices on the matched-label subspace, includes failures.
    rows = list(paired_terms(source(4, True), 6))
    w = sum(1/(pi*k)**2 for k in range(1,7))
    d1 = sum(1/(pi*pi*k) for k in range(1,7))
    q = np.array([np.sqrt(1-w)]+[c/(np.sqrt(2)*pi*k) for _,k,_,c in rows])
    assert abs(np.vdot(q,q)-1)<1e-13
    k = np.array([0]+[k for _,k,_,_ in rows])
    signed = np.array([0]+[s*(l == 0) for s,_,l,_ in rows])
    p = abs(q)**2
    mark = p*abs(signed)
    beta = mark@k / mark.sum()
    M = mark@((k-beta)**2)
    A = np.diag([-d1/(1-w)]+[k for _,k,_,_ in rows])
    rho = np.outer(q,q.conj())
    G = -1j*(A@rho-rho@A)
    assert np.max(abs(G-G.conj().T))<1e-13
    assert abs(np.vdot(q,G@q))<1e-13
    W = np.vdot(G@q,G@q).real
    assert W >= M > 0
    results = {}
    for name, sign, target in [('odd',signed,0),('even',abs(signed),2*M)]:
        C = np.diag(sign*(k-beta))
        assert abs(np.vdot(q,C@q))<1e-13
        assert abs(np.vdot(C@q,C@q)-M)<1e-13
        assert abs(np.vdot(q,(G@C-C@G)@q)-1j*target)<1e-12
        eps = 1e-4
        # After division by eps² the one-sided truncation error is O(eps).
        # Keep both raw readings and cancel the odd Taylor term.
        readings = []
        for step in (eps, -eps):
            U,V = expm(1j*step*G), expm(1j*step*C)
            loop = U@V@U.conj().T@V.conj().T
            readings.append([float(np.vdot(q,D@q).imag/eps**2)
                             for D in (loop,loop.conj().T)])
        val, reverse = np.mean(readings,axis=0)
        assert abs(val+target)<2e-6 and abs(reverse-target)<2e-6
        results[name] = dict(expected=[-target,target], raw=readings,
                             centered=[float(val),float(reverse)])
    return {'M':float(M), 'W':float(W), 'phase_divided_by_step_squared':results}


def bank(j, y):
    B, L = 2**j,j//2
    assert len(y)==B
    total = 0.
    kinetic = 0.
    missing = 0.
    seed_mean = F()
    modes = 0
    minus = [15*r % 1 for r in y]
    plus = [17*r % 1 for r in y]
    for h in range(1,j+1):
        if h % 16 == 0:
            continue
        for d in range(1,L):
            for digits in product((-1,0,1), repeat=d):
                if digits[-1] == 0:
                    continue
                k = h*(1+sum(c*16**i for i,c in enumerate(digits,1)))
                assert k % 16 and abs(k) <= j*B*B
                w = 2.**(-h)/(pi*k)**2
                # Separate 15/17 phase arms on the same source index.
                phase = np.exp(2j*pi*np.array([float((9*k*r) % 1) for r in minus]))
                phase *= np.exp(-2j*pi*np.array([float((8*k*r) % 1) for r in plus]))
                ports = np.fft.fft(phase)/B
                assert abs(np.linalg.norm(ports)-1)<1e-12
                kinetic += k*k*w*abs(ports[0])**2
                missing += w*abs(ports[0])**2
                direct = np.exp(-2j*pi*np.array([float((k*r) % 1) for r in y])).mean()
                assert abs(direct-ports[0])<1e-12
                total += 2.**(-h)*abs(direct)**2
                seed_mean += F(1,2**h*B)
                modes += 1
    assert seed_mean <= F(3**(L-1),B)
    assert abs(total/pi**2-kinetic)<1e-12
    return dict(B=B,modes=modes,score=total,rate=kinetic,unit_rate_mutation=missing,
                retained_index_mutation=str(seed_mean))


def optical():
    # Constant log-time pulses are comparison profiles. The smooth
    # characteristic proof does not rely on this discretization.
    out=[]
    for c in [F(3,16),F(1,4),F(5,4)]:
        duration = 6.
        grid = np.linspace(0,duration,301)
        def jacobi(t,v):
            return [v[1],v[1]-float(c)*v[0]]
        R = solve_ivp(jacobi,(0,duration),[1,1],t_eval=grid,rtol=1e-11,atol=1e-13).y[0]
        if c==F(3,16):
            ref = 1.5*np.exp(.75*grid)-.5*np.exp(.25*grid)
        elif c==F(1,4):
            ref = np.exp(.5*grid)*(1+.5*grid)
        else:
            ref = np.exp(.5*grid)*(np.cos(grid)+.5*np.sin(grid))
        err = float(max(abs(R-ref)))
        assert err < 1e-7
        assert bool(min(R)<0) == (c>F(1,4))
        out.append(dict(potential=str(c),crossed=bool(min(R)<0),max_residual=err))
    return out


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    results=[]
    for j in (4,6,8):
        raw = bank(j,source(2**j,False))
        snapped = bank(j,source(2**j,True))
        lock = bank(j,[F()]*2**j)
        assert abs(lock['score']-2**j*float(F(lock['retained_index_mutation'])))<1e-11
        assert lock['rate'] > raw['rate'] and lock['rate'] > 100*lock['unit_rate_mutation']
        results.append({'raw':raw,'snapped':snapped,'point_lock':lock})
    print(json.dumps({'exact_label_checks':labels(), 'numerical_banks':results,
                      'numerical_commutator':commutator(),'numerical_optics':optical()},
                     sort_keys=True,indent=2,allow_nan=False))

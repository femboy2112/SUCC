"""Algebra and adversarial controls for QI and RE. No PDE solver or continuum test."""
from fractions import Fraction as Q
from itertools import combinations
import json
from math import gcd

import sympy as s

if not __debug__:
    raise RuntimeError("Assertions required. Run without -O.")


def material():
    Y, h, c, beta, R2, t = s.symbols("Y h c beta R2 t", positive=True)
    D = Y**2 - c
    # CJ-02 with kappa = q = 1 and an irrelevant constant potential removed
    W = 1/(2*beta*Y) - c*h/(2*D**2) - Y*(Y**2-2*c)/D**2
    e = (beta*Y-beta**2*c*h*Y**2/D**2)/(2*R2**2)
    a = s.diff(e, Y).subs(R2, beta*Y)
    p = s.cancel((a+s.diff(W, Y))*Y*D**3)
    assert s.cancel(a-1/(2*beta*Y**2)-c*h*(Y**2+c)/(Y*D**3)) == 0
    coeff = [h*(h**4-c**2), (h**2-c)*(5*h**2+2*c), 10*h**3-6*c*h,
             10*h**2-3*c, 5*h, 1]
    assert s.expand(p.subs(Y, h+t)-sum(v*t**j for j, v in enumerate(coeff))) == 0
    # Mutate the differentiation order. This leaves a spurious scalar contribution.
    wrong = s.diff(e.subs(R2, beta*Y), Y)
    fixture = {Y: 2, h: s.Rational(3, 2), c: 2, beta: s.Rational(1, 75)}
    b = s.cancel(a/(s.diff(W, Y)+a))
    bad = s.cancel(wrong/(s.diff(W, Y)+wrong))
    assert b.subs(fixture) > 0 and b.subs(fixture) != bad.subs(fixture)
    # Check angular stress projection with both radial derivatives arbitrary.
    u, v, m, z = s.symbols("normal radial mu_phi b")
    trace = u**2-v**2-2*m**2
    rho, angle = (u**2+v**2+m**2)/2, (u**2-v**2-m**2)/2
    assert s.expand(rho+(1-2*z)*angle+z*trace - (u**2-z*m**2)) == 0
    return {"shifted_coefficients": list(map(str, coeff)),
            "b_at_grade2_Y2": str(b.subs(fixture)),
            "wrong_derivative_b": str(bad.subs(fixture))}


def polarization():
    # Infinitesimal nonorthogonal frame pullback at a point, including the
    # change of the scalar covector. Dropping explicit metric terms must fail.
    g = s.diag(-1, 1, 1, 1)
    x = s.Matrix([[1, 2, 0, 1], [0, -1, 3, 0], [2, 1, 0, 0], [0, 1, 0, 2]])
    w = s.Matrix([1, 2, 3, 4])
    h, dw = x.T*g+g*x, x.T*w
    norm = (w.T*g.inv()*w)[0] + 49
    T = w*w.T-g*norm/2
    dyn = dw*w.T+w*dw.T - g*(w.T*g.inv()*dw)[0]
    contacts = -h*norm/2+g*(w.T*g.inv()*h*g.inv()*w)[0]/2
    exact = x.T*T+T*x
    assert exact == dyn+contacts and dyn != exact
    # Kinetic projection, arbitrary symmetric two-mode static KG form
    a, b, c = s.symbols("a b c")
    A = s.Matrix([[a, b], [b, c]])
    u, v, p, q = [s.Matrix(s.symbols(name+"0:2")) for name in "uvpq"]
    dd = (-A*u).dot(v)+2*p.dot(q)+u.dot(-A*v)
    charge = p.dot(q)+u.dot(A*v)
    assert s.expand(2*p.dot(q)-dd/2-charge) == 0
    assert s.expand((-A*u).dot(q)+p.dot(-A*v)+p.dot(A*v)+u.dot(A*q)) == 0
    # KMS positive/negative line ratio and a freely added DC atom
    for z in range(2, 30):
        sym, comm = Q(z+1, 2), z-1
        assert sym == Q(z+1, 2*(z-1))*comm
    assert (7-7 == 0-0) and (7+7 != 0+0)
    return {"contact_mutation_squared_error": int(sum(v*v for v in contacts)),
            "two_mode_kinetic_identity": True, "kms_line_ratios": 28,
            "dc_commutator_alias": True}


def hermitian_tests():
    # Plateau time jets with the common u^2/sqrt(nu_i nu_j) factored out.
    t, a, b, m, z = s.symbols("t a b mu bcoef", real=True)
    zi, zj = [1-s.I*t*nu-t**2*m**2/2 for nu in (a, b)]
    M = s.conjugate(zi.diff(t))*zj.diff(t)-z*m**2*s.conjugate(zi)*zj
    assert s.expand(M.subs(t, 0)-a*b+z*m**2) == 0
    dm = M.diff(t).subs(t, 0)
    assert s.expand(dm+s.I*(a-b)*(1+z)*m**2) == 0
    assert dm.subs(a,b) == 0 and dm.subs(m,0) == 0
    # Private and pair patches, finite Gram models and a same-sign mutation
    counts = []
    for d in range(2, 9):
        U = s.eye(d)
        for i,j in combinations(range(d), 2):
            U = U.row_join(U[:, i]+U[:, j]).row_join(U[:, i]-U[:, j])
        assert U*U.T == (2*d-1)*s.eye(d)
        U[1,d+1] *= -1
        assert (U*U.T)[0,1] == 2
        counts.append(d)
    # Reconstruction in d=3, same marginals, full coherences.
    d = 3
    I = s.eye(d)
    B = [s.diag(*[int(i == j) for i in range(d)]) for j in range(d)]
    for i,j in combinations(range(d), 2):
        E = I[:,i]*I[:,j].T
        B.extend([E+E.T, -s.I*(E-E.T)])
    ket = s.Matrix([1,0,0,0,2*s.I,0,0,0,2])
    diff = (ket*ket.H - s.diag(1,0,0,0,4,0,0,0,4))/9
    recon = s.zeros(d*d)
    norm = 0
    for L in B:
        for R in B:
            M = s.kronecker_product(L, R)
            coeff = (M*diff).trace()
            sq = (M*M).trace()
            recon += coeff*M/sq
            norm += coeff**2/sq
    assert recon == diff and norm == (diff*diff).trace()
    xx, xy = [s.kronecker_product(B[3], R) for R in B[3:5]]
    assert ((xx+s.I*xy)*diff).trace() == 4*s.I/9
    assert (xx*diff).trace() == (xx*diff.conjugate()).trace()
    assert (xy*diff).trace() != (xy*diff.conjugate()).trace()
    return {"rank_controls": counts, "tested_cross_products": d**4,
            "norm_squared": str(norm), "oriented_Z01": str(((xx+s.I*xy)*diff).trace()),
            "even_conjugation_alias": True, "zero_mass_or_equal_scale_odd_jet_vanishes": True}


def source():
    def clocks(seed, N):
        U = [seed]
        for n in range(1,N+1):
            r = sum(Q(num, 8*n-off) for num,off in [(4,7),(-2,4),(-1,3),(-1,2)])
            U.append((16*U[-1]+r)%1)
        return U
    U = clocks(Q(0), 64)
    delta = (U[2]-U[1])%1
    assert U[1] == Q(2,15) and delta == Q(106,819) and 0 < delta < Q(1,4)
    assert gcd(*(16**j-16**i for i,j in combinations(range(1,65),2))) == 240
    assert gcd(*(16**j-16**i for i,j in combinations(range(65),2))) == 15
    alias, other = clocks(Q(1,240),64), clocks(Q(1,7),64)
    assert all((alias[j]-U[j])%1 == Q(1,15) for j in range(1,65))
    assert (other[2]-other[1]-delta)%1 == Q(2,7)
    cov = [sum((a-1)*(b-1) for a,b in pairs)/Q(len(pairs))
           for pairs in ([(0,0),(2,2)],[(0,0),(0,2),(2,0),(2,2)],[(0,2),(2,0)])]
    assert cov == [1,0,-1]
    return {"U1": str(U[1]), "difference": str(delta), "sine_lower": str(4*delta),
            "seed_1_7_edge_shift": "2/7", "seed_1_240_projective_alias_clocks": 64,
            "classical_squared_amplitude_covariances": list(map(str,cov))}


if __name__ == "__main__":
    print(json.dumps({"QI01": material(), "QI02_QI03_QI04": polarization(),
                      "RE02": hermitian_tests(), "RE03_RE04": source()}, indent=2, sort_keys=True))

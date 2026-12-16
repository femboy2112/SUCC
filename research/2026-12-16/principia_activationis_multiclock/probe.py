#!/usr/bin/env python3
"""Exact outward dyadic certificate of a two-prime continuum aperture.

NumPy proposes Cholesky factors ONLY; integer residual bounds verify them.
No zeta zero coordinates or digamma floating-point values are inputs.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, isqrt
from pathlib import Path
import importlib.util
import json
import sys

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("multiclock_intervals", HERE.parent / "principia_frobenii_scaling_site/probe.py")
P = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = P
spec.loader.exec_module(P)
I, S = P.I, P.S
PI = 16 * P.atan(Q(1, 5)) - 4 * P.atan(Q(1, 239))
LOG2 = P.logint(2)
PERIOD = Q(12)
LENGTH = Q(111, 100)
ALPHA = Q(3)
ETA = Q(1, 10**11)
GAP = Q(1, 10**9)
N = 2500
K = 64


def log_point(x):
    assert x >= 1
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < 2**k:
        k -= 1
    assert k >= 0
    return P.log_ratio(x / 2**k) + k * LOG2


def log_positive(x):
    return I(log_point(Q(x.lo, S)).lo, log_point(Q(x.hi, S)).hi)


@lru_cache(None)
def constant():
    n = 1 << 20
    hn = I(sum(S // k for k in range(1, n+1)),
           sum(P.ceil(S, k) for k in range(1, n+1)))
    euler = hn - 20 * LOG2 + I.bounds(-Q(1, 2*n), -Q(1, 2*(n+1)))
    return -euler - PI/2 - 3*LOG2 - log_positive(PI)


@lru_cache(None)
def frequency(n):
    return (2*n/PERIOD) * PI


def trig_turn(q):
    # Reduce by a whole integer, retaining the unrounded phase interval.
    q = I.of(q)
    k = (q.lo + q.hi + S) // (2*S)
    x = (q-k)*2*PI
    assert x.absupper() <= 4
    z = -x*x
    co = tc = I.of(1)
    si = ts = x
    for j in range(1, 25):
        tc = tc*z/Q((2*j-1)*(2*j))
        ts = ts*z/Q((2*j)*(2*j+1))
        co += tc
        si += ts
    err = Q(4**50, factorial(50))
    rem = I.bounds(-err, err)
    return si+rem, co+rem


@lru_cache(None)
def theta(n):
    return trig_turn(Q(n)*LENGTH/(2*PERIOD))


@lru_cache(None)
def sinc_integral(n):
    n = abs(n)
    return I.of(LENGTH/2) if n == 0 else theta(n)[0]/frequency(n)


@lru_cache(None)
def gamma(n):
    t = frequency(n)
    t2 = t*t
    acc = constant()
    for j in range(K):
        a = Q(4*j+1, 2)
        acc += (2/a)*t2/(a*a+t2)
    a = Q(4*K+1, 2)
    # Euler-Maclaurin on the tail, spacing 2, through B8.
    f = (2/a)*t2/(a*a+t2)
    acc += log_positive(1+t2/(a*a))/2 if n else I.of(0)
    acc += f/2
    r, im = a/(a*a+t2), t/(a*a+t2)
    pr, pi = r, im
    bern = {2: Q(1,6), 4: -Q(1,30), 6: Q(1,42), 8: -Q(1,30)}
    for m in range(2, 9):
        pr, pi = pr*r-pi*im, pr*im+pi*r
        if m in bern:
            # derivative order m-1 odd: -(m-1)! (2/a^m-2 Re (a+it)^-m)
            acc += bern[m]*Q(2**(m-1),m)*(2/a**m-2*pr)
    rem = Q(1024,1)/a**8
    return acc + I.bounds(-rem, rem)


def marks_for(L, fake6=False, wrong_half=False):
    # Rigorous finite enumeration for the restricted windows used here.
    assert 0 < L < 2
    assert P.logint(11).lo > 2*S and (4*LOG2).lo > 2*S
    marks = []
    for p in [2,3,5,7]+([6] if fake6 else []):
        lp = P.logint(p)
        for k in range(1,4):
            x = k*lp
            if x.hi < I.of(L).lo:
                w = lp*((1/I.of(p)) if wrong_half else P.invsqrt(p))**k
                marks.append((p,k,x,w))
            else:
                assert x.lo > I.of(L).hi
    return marks


def wrap_bound():
    a = Q(5,2)
    return 2*LENGTH*P.exponential(-a*(PERIOD-LENGTH))/(
        (1-P.exponential(-a*PERIOD))*(1-P.exponential(-2*(PERIOD-LENGTH))))


def deficits():
    marks = marks_for(LENGTH)
    W = sum((m[3] for m in marks), I.of(0))
    tail = gamma(N)-2*W
    assert tail.lo > I.of(ALPHA).hi
    bank = []
    for n in range(N):
        g = gamma(n)
        for p,k,x,w in marks:
            g -= 2*w*trig_turn(n*x/PERIOD)[1]
        d = Q(I.of(ALPHA).hi - g.lo, S)
        if d > 0:
            bank.append((n,I.of(d).sqrt()))
    return bank, tail, marks


def mat_entries(bank, even):
    a = Q(1, 2)
    R = LENGTH/2
    eh, em = P.exponential(R/2), P.exponential(-R/2)
    sh, ch = (eh-em)/2, (eh+em)/2
    sR = (P.exponential(R)-P.exponential(-R))/2
    u2, v2 = 2*(sR+R), 2*(sR-R)
    cp = 1/(1-P.exponential(-PERIOD/2))
    A = I.of(ALPHA-ETA-GAP)
    pool = bank if even else [(n,d) for n,d in bank if n > 0]
    norms = [I.of((1 if n==0 else 2)/PERIOD).sqrt() for n,_ in pool]
    sqrt2 = I.of(2).sqrt()
    z = []
    w = []
    for (n,d), B in zip(pool,norms):
        t = frequency(n)
        sn, cs = theta(n)
        r = (a*sh*cs+t*ch*sn) if even else (a*ch*sn-t*sh*cs)
        z.append(2*sqrt2*B*r/(a*a+t*t))
        w.append(d)
    c1 = cp/(A+cp*u2)
    Ai = 1/A
    if not even:
        w.append(cp.sqrt())
    m = len(w)
    G = [[None]*m for _ in range(m)]
    for i in range(m):
        for j in range(i+1):
            if not even and i == m-1:
                val = v2 if j==i else z[j]
            else:
                n, _ = pool[i]
                k, _ = pool[j]
                val = norms[i]*norms[j]*(sinc_integral(n-k) +
                     (1 if even else -1)*sinc_integral(n+k))
                if even:
                    val -= c1*z[i]*z[j]
            G[i][j] = G[j][i] = int(i==j)-Ai*w[i]*w[j]*val
    return G


def verify_cholesky(G, *, mutation=False):
    # A float factor is an untrusted witness; exact interval residual pays
    # the entire error budget. Verify every row, including off-diagonals.
    import numpy as np
    m = len(G)
    mid = np.array([[(x.lo+x.hi)/(2*S) for x in row] for row in G])
    scale = 1 << 46
    # Candidate delta is rounded down by an exact rational choice.
    delta = Q(1, 10**9)
    if mutation:
        # One wrong witness MUST be rejected, not silently repaired.
        C = np.zeros((m,m), dtype=np.int64)
    else:
        C = np.rint(np.linalg.cholesky(mid-float(delta)*np.eye(m))*scale).astype(np.int64)
    B = 1<<23
    lo, hi = C % B, C // B
    max_limb = max(int(np.max(np.abs(lo))),int(np.max(np.abs(hi))))
    assert m*max_limb**2 < 2**63
    G0, G1, G2 = lo@lo.T, hi@lo.T, hi@hi.T
    ds = I.of(delta)
    assert S % (scale*scale) == 0
    mul = S // (scale*scale)
    worst = 0
    for i,row in enumerate(G):
        residual = 0
        for j,g in enumerate(row):
            d = (int(G0[i,j])+B*(int(G1[i,j])+int(G1[j,i]))+
                 B*B*int(G2[i,j]))*mul
            g = g-(ds if i==j else 0)
            residual += max(abs(g.lo-d),abs(g.hi-d))
        worst = max(worst,residual)
    # Independent scalar dot sanity checks for limb reconstruction.
    for i,j in {(0,0),(m-1,0),(m-1,m-1),(m//2,m//3)}:
        direct = sum(int(x)*int(y) for x,y in zip(C[i],C[j]))
        reconstructed = int(G0[i,j])+B*(int(G1[i,j])+int(G1[j,i]))+B*B*int(G2[i,j])
        assert direct == reconstructed
    return {"dimension":m, "witness_scale":str(scale), "delta":str(delta),
            "max_residual_row_sum":str(Q(worst,S)),
            "residual_upper_decimal":float(Q(worst,S)),
            "certified":worst < ds.lo,
            "candidate_min_eigenvalue_float_diagnostic":float(np.linalg.eigvalsh(mid)[0])}



def wavefront_cells():
    # Formal coordinates in (log2,log3,L); equality is symbolic,
    # ordering verified with rational intervals, not rounded locations.
    a,b,l = (1,0,0),(0,1,0),(0,0,1)
    def add(x,y): return tuple(i+j for i,j in zip(x,y))
    def sub(x,y): return tuple(i-j for i,j in zip(x,y))
    def val(x): return x[0]*LOG2+x[1]*P.logint(3)+x[2]*I.of(LENGTH)
    def lt(x,y): return val(sub(y,x)).lo>0
    d,c = sub(l,b),sub(b,a)
    bounds = [(0,0,0),d,c,add(c,d),a,add(a,d),b,l]
    assert all(lt(x,y) for x,y in zip(bounds,bounds[1:]))
    cells = list(zip(bounds,bounds[1:]))
    edges = {}
    for p,t in [(2,a),(3,b)]:
        pairs = []
        for i,(x,y) in enumerate(cells):
            x,y = add(x,t),add(y,t)
            for j,(u,v) in enumerate(cells):
                overlap = not (y==u or lt(y,u) or v==x or lt(v,x))
                if overlap:
                    assert (x,y)==(u,v)
                    pairs.append([i,j])
        edges[p] = pairs
    assert edges == {2:[[0,4],[1,5],[2,6]],3:[[0,6]]}
    w2,w3 = LOG2*P.invsqrt(2),P.logint(3)*P.invsqrt(3)
    root = (w3+(w3*w3+4*w2*w2).sqrt())/2
    assert root.hi < (w2+w3).lo
    # Complete 2x2 activation factorial, tested by independent matrix powers.
    def tr4(A):
        B = [[sum((A[i][k]*A[k][j] for k in range(4)),I.of(0))
              for j in range(4)] for i in range(4)]
        return sum((B[i][j]*B[j][i] for i in range(4) for j in range(4)),I.of(0))
    def matrix(p2,p3):
        M=[[I.of(0) for _ in range(4)] for _ in range(4)]
        for i,w in enumerate([p2*w2,p3*w3,p2*w2]):
            M[i][i+1]=M[i+1][i]=w
        return M
    actual = tr4(matrix(1,1))-tr4(matrix(1,0))-tr4(matrix(0,1))+tr4(matrix(0,0))
    theory = 8*w2*w2*w3*w3
    assert actual.lo<=theory.hi and theory.lo<=actual.hi and actual.lo>0
    return {"formal_cell_edges":edges,"new_strip_width":val(d).display(12),
            "path_norm":root.display(12),"mixed_fourth_fiber_trace":theory.display(12),
            "aperture_integrated_mixed_trace":(val(d)*theory).display(12)}


def factorial_fan(N=12):
    # Prime factor vectors are integer coefficients of log p. Verify
    # lambda(n) reconstructed via strict divisors against the mark list.
    primes = [p for p in range(2,N+1) if all(p%d for d in range(2,isqrt(p)+1))]
    vectors = {}
    for n in range(1,N+1):
        q=n; v=[]
        for p in primes:
            e=0
            while q%p==0: q//=p; e+=1
            v.append(e)
        assert q==1
        for k in range(1,n):
            if n%k==0:
                v=[x-y for x,y in zip(v,vectors[k])]
        vectors[n]=v
        expected=[int(any(p**k==n for k in range(1,N+1))) for p in primes]
        assert v==expected
    return [n for n in vectors if any(vectors[n])]


def matched_non_euler():
    path = HERE.parent/"principia_observatoris_volumetrici/certificate.py"
    spec = importlib.util.spec_from_file_location("multiclock_matched",path)
    V = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = V
    spec.loader.exec_module(V)
    diff,terms=V.matched_delta(V.polynomial(3),Q(1))
    assert diff.hi<0 and terms[6].hi<0 and terms[5].lo==terms[5].hi==0
    return {"difference":diff.display(12),"composite6":terms[6].display(12),
            "contact5_null":True,"scope":"donor cubic radius 1; not the new short aperture"}

def main():
    assert PERIOD > 2*LENGTH
    assert wrap_bound().hi < I.of(ETA).lo
    bank, tail, marks = deficits()
    print("tail",tail.display(12),"active",len(bank),flush=True)
    out = {"length":str(LENGTH),"radius":str(LENGTH/2),"period":str(PERIOD),
           "alpha":str(ALPHA),"gap":str(GAP),"eta":str(ETA),
           "wrap_bound":wrap_bound().display(15),"tail_n":N,
           "tail_lower_interval":tail.interval(),"positive_deficit_modes":len(bank),
           "source_marks":[[p,k] for p,k,_,_ in marks],
           "no_zeros_used":True}
    for even in (True,False):
        G = mat_entries(bank,even)
        name = "even" if even else "odd"
        out[name] = verify_cholesky(G)
        print(name,out[name],flush=True)
        assert out[name]["certified"]
        mut = verify_cholesky(G,mutation=True)
        assert not mut["certified"]
        out[name+"_zero_witness_rejected"] = True
    assert len(marks_for(LENGTH,fake6=True))==len(marks)
    assert [m[:2] for m in marks_for(Q(9,5),fake6=True) if m[0]==6]==[(6,1)]
    assert all(x[3].hi < y[3].lo for x,y in
               zip(marks_for(LENGTH,wrong_half=True),marks))
    out["wavefront"]=wavefront_cells()
    out["factorial_fan_prime_powers_through_12"]=factorial_fan()
    out["matched_non_euler"]=matched_non_euler()
    rounded3=Q(P.round_log(3,Q(1,16)),16)
    assert rounded3==Q(9,8)>LENGTH
    assert P.logint(3).hi<I.of(LENGTH).lo
    true_phase=trig_turn(7*P.logint(3)/PERIOD)[1]
    wrong_phase=trig_turn(7*rounded3/PERIOD)[1]
    assert true_phase.hi<wrong_phase.lo or wrong_phase.hi<true_phase.lo
    out["controls"]={"fake6_outside_here":True,
                     "rounded_log3_false_deactivation":str(rounded3),
                     "rounded_phase7_disjoint":True,"fake6_enters_at_9_over_5":True,
                     "wrong_half_strictly_changes_weights":True}
    (HERE/"probe.json").write_text(json.dumps(out,indent=2)+"\n")
    print("CERTIFIED",json.dumps(out),flush=True)

if __name__=="__main__":
    main()

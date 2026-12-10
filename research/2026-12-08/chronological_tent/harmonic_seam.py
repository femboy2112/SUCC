"""Rational BBP harmonic and cutoff checks; floating quadrature is labeled."""
import json
import math
from fractions import Fraction as Q
from functools import lru_cache

LANES = ((1, 4), (4, -2), (5, -1), (6, -1))


@lru_cache(None)
def row(n):
    return sum(Q(c, 8*n+j) for j, c in LANES)


def tails(end):
    # Taking the terminal tail at end+20 to be zero changes every reported
    # T_n by less than (8/15)*16^-20 for n<=end.
    terminal = end + 20
    table = [Q(0) for _ in range(terminal+1)]
    for n in reversed(range(terminal)):
        table[n] = (row(n)+table[n+1])/16
    return table


def formula_checks():
    examples = 0
    changes = 0
    for start in (1, 8, 19, 43):
        for length in (2, 3, 11, 24):
            stop = start+length
            times = range(start, stop)
            T = tails(stop)
            direct = sum((row(n)-row(l))/15 for n in times for l in range(n+1, stop))
            intervals = sum(c*(start+stop-1+Q(j, 4))
                            * sum(Q(1, 8*n+j) for n in times) for j, c in LANES)
            assert direct == intervals/15
            exact_tail = sum(T[n]-T[l] for n in times for l in range(n+1, stop))
            curvature = sum(i*(length-i)*(T[start+i-1]-2*T[start+i]+T[start+i+1])
                            for i in range(1, length))
            assert (direct-exact_tail)*15 == curvature > 0
            for h in range(1, length):
                chronological = sum(row(n)-row(n+h) for n in range(start, stop-h))
                endpoints = sum(row(n)-row(stop-h+n-start) for n in range(start, start+h))
                assert chronological == endpoints
                changes += int(chronological != -endpoints)
            examples += 1
    return {"pair_harmonic_curvature_identities": examples, "wrong_lag_orientation": changes}


def log_interval(s):
    z = (s-1)/(s+1)
    count = 48
    lower = 2*sum(z**(2*k+1)/(2*k+1) for k in range(count))
    upper = lower + 2*z**(2*count+1)/((2*count+1)*(1-z*z))
    return lower, upper


def integer_interval(lo, hi, scale):
    return [math.floor(lo*scale), math.ceil(hi*scale)]


def shell_checks():
    rows = []
    for B in (32, 96, 256):
        for s in (Q(3, 2), Q(2), Q(5, 2)):
            C = int(s*B)
            T = tails(C)
            w = [B+C-1-2*n for n in range(B,C)]
            D = 512*sum(a*T[n] for n, a in zip(range(B,C), w))
            G = Q(512,15)*sum(a*row(n) for n, a in zip(range(B,C), w))
            D_error = 512*sum(map(abs,w))*Q(8, 15*16**20)
            low_log, high_log = log_interval(s)
            low_base, high_base = (8*(s-1/s-2*v) for v in (high_log,low_log))
            J=(s-1)**3/(2*s*s)
            d_lo, d_hi = (D-D_error-high_base)*B/J, (D+D_error-low_base)*B/J
            g_lo, g_hi = (G-high_base)*B/J, (G-low_base)*B/J
            # A positive separation checks the sign of the finite correction.
            # Small-shell coefficients can still differ visibly from their limits.
            assert 0 < d_lo < d_hi < g_lo < g_hi
            rows.append([B,str(s),integer_interval(d_lo,d_hi,1000),
                         integer_interval(g_lo,g_hi,1000)])
    return rows


def corrected_centers():
    counts = 0
    worst = Q(0)
    for n in (11,41,83,197):
        T = tails(3*n)
        for h in (1,2,8,n//2,n,2*n):
            s=1+Q(h,n)
            mu=2*(s*s+s+1)/(s*(s+1))
            g=(row(n)-row(n+h))/15
            fixed=g/(1+mu/(15*n))
            theta=T[n]-T[n+h]
            err=Q(16,15*16**20)
            assert abs(theta-fixed)+err < (g-theta)-err
            ratio=(abs(theta-fixed)+err)/(theta-err)*n*n
            worst=max(worst,ratio)
            counts+=1
    return {"cases":counts,"max_relative_error_times_n2_upper_millionths":math.ceil(10**6*worst)}


def laplace_checks():
    checked = 0
    for n in (8, 24, 66, 132):
        T = tails(6*n)
        error = Q(16,15*16**20)
        for h in (1, n//2, n, 2*n):
            s = 1+Q(h,n)
            for t in (Q(1, 2), Q(1), Q(3)):
                late = int((1+t)*n)
                actual_lo = (T[late]-T[late+h]-error)/(T[n]-T[n+h]+error)
                fresh = (row(late)-row(late+h))/(row(n)-row(n+h))
                reference = ((1+t)**-2-(s+t)**-2)/(1-s**-2)
                assert actual_lo > fresh > reference
                checked += 1
    return checked


def oily_checks():
    lam=(math.sqrt(5)-1)/2
    gamma = .5772156649015329
    rec = []
    for n,h in ((32,1),(64,32),(256,128),(512,8),(512,512)):
        a=h/n
        s=1+a
        model=1-gamma+math.log1p(a)/(s*s-1)-((1+lam)**-2-(s+lam)**-2)/(1-s**-2)
        # Composite midpoint quadrature in log(Y) on [-16,5], with explicit
        # positive factors and expm1 to retain very small pair differences.
        samples=8192
        mass=total=fresh_mass=fresh_total=0.
        for k in range(samples):
            u=-16+(k+.5)*21/samples
            y=math.exp(u)
            v=y/(8*n)
            top=math.exp(-v)*sum(m*(-math.expm1(-j*v)) for j,m in ((3,2),(4,1),(5,1)))
            den=16-math.exp(-8*v)
            wt=y*math.exp(-y)*(-math.expm1(-a*y))*top/den
            read=u-math.exp(-lam*y)
            mass+=wt
            total+=wt*read
            fresh_mass+=wt*den/15
            fresh_total+=wt*den/15*read
        raw=total/mass
        fresh=fresh_total/fresh_mass
        assert raw < fresh < model and abs(raw-model) < 3/n
        rec.append([n,h,round(raw,8),round(fresh,8),round(model,8)])
    return rec


if __name__ == "__main__":
    print(json.dumps({"exact":formula_checks(),
                      "coefficient_intervals_thousandths_D_G":shell_checks(),
                      "rational_center_refinement":corrected_centers(),
                      "certified_native_laplace_order":laplace_checks(),
                      "oily_midpoint_diagnostics_n_h_true_fresh_limit":oily_checks()},
                     indent=2))

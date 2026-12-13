"""Exact positive lifts and tests for DIAGONAL.md. No infinite test is inferred."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json

counts = Counter()


def check(kind, condition):
    if not condition:
        raise ArithmeticError(kind)
    counts[kind] += 1


def step(n):
    return (3*n+1)//2 if n % 2 else n//2


def data(word):
    c, g = 0, 1
    for i, b in enumerate(word):
        c, g = 3**b*c + b*2**i, g*3**b
    return c, g


def slope_data(word):
    a, total = F(1), F(0)
    for b in word:
        total += a*a
        a *= F(3**b, 2)
    return total, a*a


def j_address(mod_target, depth):
    """Lift the variance clock digit by digit without materializing V_j."""
    j, q = 0, 1
    for _ in range(depth):
        ok = [i for i in (j, j+q, j+2*q)
              if (pow(4, i, 9*q)-1-3*mod_target) % (9*q) == 0]
        check("unique_clock_digit", len(ok) == 1)
        j, q = ok[0], 3*q
    return j, q


def lift(word, residue, r, direct):
    m = len(word)
    c, g = data(word)
    mod = g*3**r
    target = (residue*g+c)*pow(2**m, -1, mod) % mod
    j, q = j_address(target, sum(word)+r)
    j += q*((10*m+40)//q+1)
    check("terminal_class", (pow(4, j, 3*mod)-1-3*target) % (3*mod) == 0)
    if direct:
        V = (4**j-1)//3
        n, rem = divmod(2**m*V-c, g)
        check("source_congruence", rem == 0 and n % 3**r == residue)
        u, cost, bits = n, 0, []
        for b in word:
            bits.append(u % 2)
            cost += u*u
            u = step(u)
        check("literal_prefix", tuple(bits) == word and u == V)
        cost += V*V + (4**(2*j)-16)//3
        check("rail_terminal", step(V) == 2**(2*j-1))
        s, w = slope_data(word)
        check("asymptotic_lift_error", abs(F(cost,n*n)-s-4*w) < F(1, 10**8))
        if m and mod > 1:
            check("wrong_offset_rejected", (2**m*V-c-1-g*residue) % mod != 0)
    return j


def approx(v, precision, x, m):
    """Exact rational enclosure of a cluster target, specialized to a=2."""
    c0 = F(4, 3)
    u, bits = x, []
    for _ in range(m):
        bits.append(u % 2)
        u = step(u)
    s, w = slope_data(bits)
    check("target_above_floor", v >= s+w*c0)
    residual = (v-s)/w
    bound = max(residual, 9*c0)
    for _ in range(2000):
        b = int(residual >= 1+F(9, 4)*c0)
        residual = (residual-1)*F(4, 9**b)
        check("residual_bounds", c0 <= residual <= bound)
        bits.append(b)
        s += w
        w *= F(9**b, 4)
        check("partial_sum", s+w*residual == v)
        if abs(s+4*w-v) <= precision:
            break
    else:
        raise ArithmeticError("insufficient steps")
    j = lift(tuple(bits), x % 3**m, m, False)
    # Bound the finite realization error. For each i<=len(bits), the
    # offset is at most (3/2)^i, as is the slope. n >= V_j / 2^l - 1.
    l = len(bits)
    check("source_large", j > 10*l and 2*j-3-l > 100)
    # n>=2^(2j-3-l), V>=2^(2j-2); bound total normalized error by
    # (3*l+40)*4^l / 2^(2j-3-l). Certify < precision without computing V.
    check("finite_error", 2*j-3-l > 2*l+((3*l+40)*precision.denominator).bit_length())
    return dict(seed=x, digits_each=m, target=str(v), length=l,
                rail_index=str(j), error_bound=str(2*precision))


def inverse_check():
    for y in range(1, 97):
        layer = [(y, F(1))]
        for d in range(9):
            vals = []
            for bits in product((0, 1), repeat=d):
                c, g = data(bits)
                x, rem = divmod(2**d*y-c, g)
                if not rem:
                    check("positive_inverse", x > 0)
                    vals.append((x,F(g, 2**d)))
            check("reverse_BFS", sorted(layer) == sorted(vals))
            check("depth_no_duplicates", len({x for x,_ in vals}) == len(vals))
            later = []
            for x, a in layer:
                check("inverse_slope", a <= F(y,x))
                later.append((2*x,a/2))
                if x % 3 == 2:
                    later.append(((2*x-1)//3,3*a/2))
            layer = later
    check("negative_cycle", step(-1) == -1 and F(3, 2) > 1)
    for v in (F(5,2)**5/F(3,2)**3,F(3)**3,F(3,2)**5):
        check("sparsity_base", v < F(198,100)**5)


def ticks(n, k):
    # The actual coefficient of a normalized incidence transition at a=2.
    # Compute diagonal moments directly, including incoming edges.
    f = {n:F(1)}
    out = [F(1)]
    for _ in range(k):
        g = Counter()
        for y,v in f.items():
            u = step(y)
            g[y] += v
            if u > 2:
                g[u] -= F(u,y)*v
            for z in ([2*y]+([(2*y-1)//3] if y%3 == 2 else [])):
                if z>2:
                    g[y] += F(y,z)**2*v
                    g[z] -= F(y,z)*v
        f = g
        out.append(f[n])
    return out


def loop_and_kernel():
    # True positive recurrence x=1. Solve (I-D*) v=e_1 on the two
    # cycle coordinates by matrix inversion, not by summing the series.
    a, b, c, d = 1, F(-1,2), F(-3,2), 1
    col = (d/(a*d-b*c), -c/(a*d-b*c))
    check("loop_amplification", sum(v*v for v in col) == 52)
    for x in (1,2,3,5,7,27,31,97,871):
        orbit, slope, v, A, increments = [], F(1), x, [], []
        while v not in orbit:
            if len(orbit) > 3000:
                raise ArithmeticError("fixture exceeded finite cap")
            orbit.append(v)
            A.append(slope)
            inc = F(3 if v%2 else 1, 2)
            increments.append(inc)
            slope *= inc
            v = step(v)
        pos = orbit.index(v)
        q = slope/A[pos]
        check("lap_slope", q == F(3,4))
        col = [alpha if i < pos else alpha/(1-q) for i,alpha in enumerate(A)]
        image = list(col)
        for i,w in enumerate(col):
            image[i+1 if i+1 < len(col) else pos] -= w*increments[i]
        check("inverse_column_solution", image == [1]+[0]*(len(col)-1))
        S = sum(v*v for v in A[:pos])
        cycle = sum(v*v for v in A[pos:])/(1-q*q)
        check("coherent_norm", sum(v*v for v in col) == S+(1+q)/(1-q)*cycle)
        check("simple_head_lower", all(A[i] <= F(y,x) for i,y in enumerate(orbit)))
    # A deliberate escaping mutation, powers of 2 now double with slope
    # two. Its k_y(1) survives at all y=2^j. A bounded-depth test misses it.
    for j in (3,9,32,200):
        y = 2**j
        z, A, depth = 1, F(1), 0
        while z != y:
            check("mutant_ray", z & (z-1) == 0)
            A *= 2
            z *= 2
            depth += 1
        check("nonvanishing_mutant", A/y == 1 and depth == j)
        check("depth_cutoff_misses", 2**(j-1) < y)
    for y in (3,9,81,729):
        check("empty_odd_inverse", all((2*(y<<i)-1)%3 for i in range(50)))
        check("first_hit_tail", sum(F(1,(y<<i)**2) for i in range(50)) <
              F(4,3*y*y))


def main():
    loop_and_kernel()
    inverse_check()
    for m in range(6):
        for word in product((0,1), repeat=m):
            for residue in range(9):
                lift(word, residue, 2, True)
    rows = [approx(v,F(1,10**9),1,m) for m in (3,16,37)
            for v in (F(52,7), F(10), F(1000))]
    # First two moments approach from unrelated ordinary lifts
    # in a fixed (2,3) cylinder. Higher moments use the same formula.
    for x in [1, 2, 3, 7, 27, 97]:
        a = ticks(x+6**10,6)
        b = ticks(x+6**16,6)
        c = ticks(x+6**20,6)
        check("moment_lifts", max(map(abs,[j-k for j,k in zip(b,c)])) <
              max(map(abs,[j-k for j,k in zip(a,b)])) < F(1,20))
    check("pin_control", F(52,7) == (1+F(9,4))/(1-F(9,16)))
    print(json.dumps(dict(scope="finite a=2 arithmetic and exact addresses only",
                          checks=dict(counts), targets=rows), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

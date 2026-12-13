"""Finite probes for ROTATIONS U1–U3. Standalone, no infinite inferences."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import factorial
import json
import sympy as sp

counts = Counter()


def check(key, condition):
    if not condition:
        raise ArithmeticError(key)
    counts[key] += 1


def trace(x, n):
    a = [x]
    for _ in range(n):
        a.append((3*x + 1)//2 if x % 2 else x//2)
        x = a[-1]
    return a


def v2(x):
    if not x:
        return 10**9
    a, b = abs(int(x.p)), int(x.q)
    return (a & -a).bit_length() - (b & -b).bit_length()


def chart(X, Y):
    n = len(X)-1
    a, b = [u % 2 for u in X[:-1]], [v % 2 for v in Y[:-1]]
    pieces = []
    t = 0
    while t < n:
        if a[t] != b[t]:
            pieces.append(("X" if a[t] else "Y", t, t+1))
            t += 1
        else:
            e = t+1
            while e < n and a[e] == b[e]:
                e += 1
            if any(a[t:e]):
                pieces.append(("C", t, e))
            else:
                counts["omitted_zero_interval"] += 1
            t = e
    A = [X[0]*3**sum(a), Y[0]*3**sum(b)]
    Z = [[F(1), F(0)], [F(0), F(1)]]
    times = [0, 0]
    common = []
    for j, (kind, t, e) in enumerate(pieces):
        if kind == "C":
            v = a[t:e]
            u = sum(v)
            p = sum(2**i*3**sum(v[i+1:]) for i, c in enumerate(v) if c)
            A.append((1 << t)*3**sum(a[e:])*p)
            Z[0].append(F(1))
            Z[1].append(F(3)**(sum(b[e:])-sum(a[e:])))
            common.append((j+2, u, X[e], Y[e]))
            check("common_divisibility", (X[e]-Y[e]) % (3**u) == 0 and
                  X[e] % 3 and Y[e] % 3)
            check("common_cost", 0 < p <= 2**(e-t-u)*(3**u-2**u))
        else:
            i = int(kind == "Y")
            A.append((1 << t)*3**sum((a, b)[i][e:]))
            Z[i].append(F(1))
            Z[1-i].append(F(0))
        times.append(t)
        for i, target in enumerate((X[e], Y[e])):
            coeff = 3**sum((a, b)[i][e:])
            check("two_prefixes", sum(x*y for x, y in zip(A, Z[i])) ==
                  target*(1 << e)*coeff)
    for i, target in enumerate((X[n], Y[n])):
        check("terminals", sum(x*y for x, y in zip(A, Z[i])) == target << n)
    if any(z not in (0, 1) for z in Z[1]):
        altered = sum(a for a, c in zip(A, Z[1]) if c)
        if altered != Y[n] << n:
            counts["unit_coefficient_mutant_rejected"] += 1
    return ''.join(k for k, _, _ in pieces), A, Z, times + [n,n], common


def greedy(rows, order):
    selected = []
    for i in order:
        if rows[selected+[i], :].rank() > len(selected):
            selected.append(i)
        if len(selected) == rows.cols:
            break
    return selected


def linear_test(same):
    # The first k independent actual vectors give columns, with dates
    # and odd counts taken from one member. No large-scale claim.
    _, basis_idx = sp.Matrix([row[1] for row in same]).T.rref()
    candidates = [same[j] for j in basis_idx[:4]]
    if len(candidates) < 2:
        return
    n = len(candidates[0][1])
    k = len(candidates)
    z = sp.Matrix(candidates[0][2])
    generators = sp.Matrix([r[1] for r in candidates]).T
    rows = generators.col_join(z*generators)
    check("integer_forms", all(x.is_Integer for x in rows))
    E = greedy(rows, range(n))
    F_ = greedy(rows, [n,n+1]+list(reversed(range(n))))
    if len(E) != n:
        counts["proper_subspace"] += 1
    current = candidates[-1]
    ts = current[3]
    G = sum(ts[i] for i in F_) - sum(ts[i] for i in E)
    integral = 0
    for t in range(ts[-1]):
        L = [j for j in range(n) if ts[j] <= t]
        R = [j for j in range(n+2) if ts[j] > t]
        gain = rows[L,:].rank()+rows[R,:].rank()-k
        check("prefix_intersection", gain >= 1)
        integral += gain
    check("greedy_identity", G == integral)
    for j, u, x_e, y_e in current[4]:
        prefix = z[:,:j+1]*generators[:j+1,:]
        if prefix.rank() < 2:
            counts["dependent_pair"] += 1
            for row in candidates[:-1]:
                _, _, x0, y0 = next(v for v in row[4] if v[0] == j)
                check("forced_old_divisor", x_e*y0 == y_e*x0 and
                      (x0-y0) % 3**u == 0)
        else:
            counts["independent_pair"] += 1
    B = rows[E,:]
    M = rows[F_,:]*B.adjugate()
    U = M.copy()
    # An exact ordered binary basis, with no row swaps.
    bound = factorial(k)*max(abs(int(x)) for x in M)**k
    pivots = []
    for i in range(k):
        col = min((j for j in range(k) if j not in pivots),
                  key=lambda j: v2(U[i,j]))
        pivots.append(col)
        U[i,:] = U[i,:] / U[i,col]
        for j in range(i+1, k):
            U[j,:] -= U[j,col]*U[i,:]
        check("minor_bounds", all(abs(u.p) <= bound and u.q <= bound
                                  for u in U[i,:]))
    check("unit_basis", abs(U.det()) == 1 and all(v2(u) >= 0 for u in U))
    test = U*B[:,k-1]
    for i in range(k):
        check("binary_budget", v2(test[i]) >= ts[F_[i]]-bound.bit_length()+1)
    counts["subspace_trials"] += 1


def main():
    groups = defaultdict(list)
    for n in (5, 7, 11):
        for x in range(1, 26):
            for y in range(x+1, 40):
                X, Y = trace(x, n), trace(y, n)
                if X[-1] == Y[-1]:
                    counts["excluded_merger"] += 1
                    continue
                row = chart(X, Y)
                if groups[row[0]]:
                    check("list_controls_forms", groups[row[0]][0][2] == row[2])
                groups[row[0]].append(row)
    for _, rows in sorted(groups.items(),key=lambda p:(-len(p[1]),p[0]))[:48]:
        linear_test(rows)
    # Two independent one-step rows with proportional terminals 2:8, 8:32.
    # This exercises the dependence branch outside the separated-scale regime.
    linear_test([chart(trace(x, 1), trace(y, 1))
                 for x,y in [(1,5), (5,21)]])
    check("nonvacuous", counts["independent_pair"] and counts["proper_subspace"]
          and counts["forced_old_divisor"]
          and counts["unit_coefficient_mutant_rejected"])
    holdout = []
    for n,x,y in [(71,(1<<87)-1,(1<<99)-1),
                  (122,27,97), (213,(1<<219)+87, (1<<219)+179),
                  (117,1<<128,1<<133)]:
        X, Y = trace(x,n), trace(y,n)
        check("holdout_nonmerger", X[-1] != Y[-1])
        word = chart(X,Y)[0]
        holdout.append([n,len(word),word.count("X")+word.count("Y")])
    check("merger_control", trace(3,1)[-1] == trace(10,1)[-1])
    check("height_control", holdout[-1] == [117,0,0])
    check("budget_constants", F(2,5)*F(48,100)-F(1,64)-F(1,32)>F(9,64)
          and F(9,64)-F(1,512)>F(1,8) and 3**5<2**8)
    print(json.dumps(dict(checks=dict(counts), list_count=len(groups),
                          held_out_length_pieces_mismatches=holdout,
                          scope="Finite arithmetic and subspace interfaces, no asymptotic test."),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

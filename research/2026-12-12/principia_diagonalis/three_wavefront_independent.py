"""Independent exact tests: graph components, noncoprime strata, marginal projection."""
from fractions import Fraction as F
from math import gcd, lcm


def component_rank(A, B, N, start):
    adj = [set() for _ in range(A+B)]
    for n in range(start, start+N):
        x, y = n % A, A + n % B
        adj[x].add(y)
        adj[y].add(x)
    seen = set()
    components = 0
    for i in range(A+B):
        if i in seen:
            continue
        components += 1
        todo = [i]
        seen.add(i)
        while todo:
            for j in adj[todo.pop()] - seen:
                seen.add(j)
                todo.append(j)
    return N-A-B+components


rank_checks = 0
for A in range(1, 21):
    for B in range(1, 21):
        g = gcd(A, B)
        L = lcm(A, B)
        for start in (0, 11):
            for N in range(L+1):
                assert component_rank(A, B, N, start) == max(0, N-A-B+g)
                rank_checks += 1

# Marginal-null projection in the fixed 2-by-3 gate chart.
def projection(w):
    row = [sum(w[3*q:3*q+3]) for q in range(2)]
    col = [w[c]+w[3+c] for c in range(3)]
    tot = sum(w)
    return tuple(F(w[i])-F(row[i//3],3)-F(col[i%3],2)+F(tot,6) for i in range(6))


def gate(w):
    out = [0]*6
    for a in range(6):
        d, r = divmod(a,2)
        out[3*r+d] = w[a]
    return tuple(out)

u = (1,0,-1,-1,0,1)
v = (1,-2,1,-1,2,-1)
assert projection(gate(u)) == tuple(F(x,2) for x in u)
assert projection(gate(v)) == tuple(F(x,6) for x in v)
assert gate(gate(gate(gate(u)))) == u
assert gate(gate(gate(gate(v)))) == v
# Exact independent mixed-rail replay using direct endpoint differences.
def T(x):
    return (3*x+1)//2 if x%2 else x//2

row_checks = 0
for m in range(1,9):
    P = 2**m
    for v0 in range(P):
        base = v0
        s = 0
        for _ in range(m):
            s += base%2
            base = T(base)
        G = 3**s
        for h in (1, 7, 29):
            x = v0+P*h
            y = x
            for _ in range(m):
                y = T(y)
            assert y == base+G*h
            row_checks += 1

# Reordered support shows that chronological rank birth is not intrinsic to the graph alone.
# Four edges of a 2x2 rectangle already form a cycle, although the third ternary vertex is absent.
rectangle = [(0,0),(0,1),(1,0),(1,1)]
assert len(rectangle) - len({a for a,b in rectangle}) - len({b for a,b in rectangle}) + 1 == 1
print(dict(graph_rank_checks=rank_checks, affine_row_checks=row_checks,
           exact_relative_eigenvalues=['1/2','1/6'], reordered_cycle_edges=4))

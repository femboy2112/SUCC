from math import gcd
from itertools import product


def sccs(m):
    # Kosaraju, independent of the JavaScript all-pairs BFS.
    g = [((x * pow(2, -1, m)) % m,
          ((3*x+1) * pow(2, -1, m)) % m) for x in range(m)]
    rev = [[] for _ in g]
    for x, ys in enumerate(g):
        for y in ys:
            rev[y].append(x)
    seen, order = set(), []
    def visit(x):
        if x not in seen:
            seen.add(x)
            for y in g[x]:
                visit(y)
            order.append(x)
    for x in range(m):
        visit(x)
    seen.clear()
    parts = []
    def collect(x, part):
        if x not in seen:
            seen.add(x)
            part.add(x)
            for y in rev[x]:
                collect(y, part)
    for x in reversed(order):
        if x not in seen:
            part = set()
            collect(x, part)
            parts.append(part)
    return g, parts


def main():
    graph_count = component_count = 0
    # Disjoint modulus holdout from the JavaScript probe, capped below recursion limit.
    for m in range(153, 302, 2):
        g, parts = sccs(m)
        units = {x for x in range(m) if m % 3 or x % 3}
        assert units in parts
        labels = {x:i for i, part in enumerate(parts) for x in part}
        sink = labels[next(iter(units))]
        edges = {(labels[x], labels[y]) for x, ys in enumerate(g) for y in ys if labels[x] != labels[y]}
        assert edges == {(i,sink) for i in range(len(parts)) if i != sink}
        for part in parts:
            if part != units:
                start = next(iter(part))
                orbit, x = set(), start
                while x not in orbit:
                    orbit.add(x)
                    x = g[x][0]
                assert orbit == part
        graph_count += 1
        component_count += len(parts)
    # Integer Fourier indices: image/intersection and unique joint characters.
    fourier_count = 0
    for a,b in product(range(1,21), repeat=2):
        if gcd(a,b) != 1:
            continue
        for m in range(65,91):
            X = {b*k % m for k in range(m)}
            Y = {a*k % m for k in range(m)}
            d_a,d_b = gcd(a,m),gcd(b,m)
            assert len(X & Y) == m//(d_a*d_b)
            assert {(x+y)%m for x in X for y in Y} == set(range(m))
            fourier_count += 1
    print(dict(graph_holdout_moduli=graph_count, sccs=component_count, fourier_holdout_configurations=fourier_count))


if __name__ == '__main__':
    main()

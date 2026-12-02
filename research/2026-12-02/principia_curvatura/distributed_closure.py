"""Standalone exact distributed-closure probes; not empirical receipts."""
from itertools import product
from random import Random


def canonical(rows):
    labels = {}
    return tuple(labels.setdefault(row, len(labels)) for row in rows)


def joint(*qs):
    return canonical(zip(*qs))


def close(q, actions):
    q = canonical(q)
    while True:
        new = joint(q, *(tuple(q[t[x]] for x in range(len(q))) for t in actions))
        if new == q:
            return q
        q = new


def check(q, a, b):
    q = canonical(q)
    central = close(q, (a, b))
    local = joint(close(q, (a,)), close(q, (b,)))
    gap = local != central
    rounds = 0
    while True:
        new = joint(close(q, (a,)), close(q, (b,)))
        if new == q:
            break
        assert len(set(new)) > len(set(q))
        q = new
        rounds += 1
    assert q == central
    return int(gap), rounds


maps = list(product(range(3), repeat=3))
models = pairs = 0
for a, b in product(maps, repeat=2):
    for q in product(range(2), repeat=3):
        _, rounds = check(q, a, b)
        assert rounds <= 3 - len(set(q))
        models += 1
        for p in product(range(2), repeat=3):
            assert close(joint(q, p), (a, b)) == joint(close(q, (a,b)), close(p, (a,b)))
            pairs += 1
print(f'exhaustive three-state models={models}, joint-closure checks={pairs}')

rng = Random(20261202)
gaps = 0
for i in range(4096):
    n = 4 + i % 5
    q = tuple(rng.randrange(2) for _ in range(n))
    a, b = [tuple(rng.randrange(n) for _ in range(n)) for _ in range(2)]
    gap, rounds = check(q, a, b)
    assert rounds <= n - len(set(q))
    gaps += gap
print(f'fixed-seed larger models=4096, one-shot local closure gaps={gaps}')

# Commuting idempotent actions on four bit pairs plus a fixed dead state.
a = (2, 3, 2, 3, 4)
b = (1, 1, 3, 3, 4)
q = (0, 0, 0, 1, 0)
assert all(a[b[x]] == b[a[x]] for x in range(5))
local = joint(close(q, (a,)), close(q, (b,)))
central = close(q, (a, b))
assert local[0] == local[4] and central[0] != central[4]
assert check(q, a, b) == (1, 2)
print(f'commuting control: one-shot classes={len(set(local))}, joint classes={len(set(central))}, rounds=2')

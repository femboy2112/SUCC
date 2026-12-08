"""Finite countermodels and exhaustive checks for the Law of Inferential Dichotomies."""
from itertools import combinations, product
import json


def observations(size):
    """All set partitions exactly once, with canonical first-appearance labels."""
    for row in product(range(size), repeat=size):
        if row[0] == 0 and all(row[i] <= max(row[:i])+1 for i in range(1, size)):
            yield row


def fiber_loss(a, b, row, weights):
    gap, overlap = 0, 0
    split = [[0, 0] for _ in range(max(row)+1)]
    for i, y in enumerate(row):
        p, q = bool(a >> i & 1), bool(b >> i & 1)
        if p and q:
            overlap += weights[i]
        elif not p and not q:
            gap += weights[i]
        else:
            split[y][int(q)] += weights[i]
    return gap, overlap, sum(min(cell) for cell in split)


def brute_loss(a, b, row, weights):
    def errors(true_outputs):
        risk = 0
        for i, y in enumerate(row):
            p, q = a >> i & 1, b >> i & 1
            selected = (q, p) if true_outputs >> y & 1 else (p, q)
            if selected != (1, 0):
                risk += weights[i]
        return risk
    return min(errors(choice) for choice in range(1 << (max(row)+1)))


def test_errors():
    n = 4
    full = (1 << n) - 1
    rows = list(observations(n))
    refinements = [(u, v) for u in rows for v in rows if u != v and
                   all(v[i] != v[j] or u[i] == u[j] for i, j in combinations(range(n), 2))]
    weighted_checks = refinement_checks = 0
    for a, b in product(range(1 << n), repeat=2):
        gap, overlap = full ^ (a | b), a & b
        assert (b ^ (full ^ a)) == (gap | overlap)
        for weights in [(1, 1, 1, 1), (1, 2, 4, 8), (0, 1, 1, 4)]:
            losses = {}
            for row in rows:
                budget = fiber_loss(a, b, row, weights)
                loss = brute_loss(a, b, row, weights)
                assert sum(budget) == loss
                losses[row] = budget
                if 0 not in weights:
                    separated = all((a >> i & 1) == (a >> j & 1)
                                    for i, j in combinations(range(n), 2) if row[i] == row[j])
                    assert (loss == 0) == (b == full ^ a and separated)
                weighted_checks += 1
            for u, v in refinements:
                before, after = losses[u], losses[v]
                assert before[:2] == after[:2] and after[2] <= before[2]
                refinement_checks += 1
    return dict(predicate_pairs=256, observation_partitions=len(rows),
                exhaustive_minimum_loss_checks=weighted_checks,
                evidence_refinement_checks=refinement_checks)


def test_relations():
    worlds = range(3)
    cases = 0
    for relation in range(1 << 9):
        fibers = [{x for x in worlds if relation >> (3*x+y) & 1} for y in range(3)]
        supported = {y for y, fiber in enumerate(fibers) if fiber}
        for mask in range(8):
            a = {x for x in worlds if mask >> x & 1}
            b = set(worlds) - a
            may_a = {y for y, fiber in enumerate(fibers) if fiber & a}
            may_b = {y for y, fiber in enumerate(fibers) if fiber & b}
            must_a = {y for y in supported if fibers[y] <= a}
            assert must_a == supported - may_b
            assert may_a | may_b == supported
            # Enumerate every actual effect decoder for this relational carrier.
            possible = any(all(((output >> y & 1) == (x in a))
                               for y in supported for x in fibers[y]) for output in range(8))
            assert possible == (not (may_a & may_b))
            cases += 1
    return dict(relations=512, forward_inverse_checks=cases)


def compatible_signs(n, edges):
    graph = [[] for _ in range(n)]
    for i, j, flip in edges:
        graph[i].append((j, flip))
        graph[j].append((i, flip))
    seen = {}
    components = 0
    for i in range(n):
        if i in seen:
            continue
        components += 1
        seen[i] = 0
        pending = [i]
        while pending:
            current = pending.pop()
            for neighbor, flip in graph[current]:
                value = seen[current] ^ flip
                if neighbor in seen:
                    if seen[neighbor] != value:
                        return 0
                else:
                    seen[neighbor] = value
                    pending.append(neighbor)
    return 2**components


def test_gluing():
    possible_edges = list(combinations(range(4), 2))
    compatible = incompatible = 0
    for signs in product((-1, 0, 1), repeat=len(possible_edges)):
        edges = [(i, j, sign) for (i, j), sign in zip(possible_edges, signs) if sign >= 0]
        all_choices = sum(all(bits[i] ^ bits[j] == sign for i, j, sign in edges)
                          for bits in product((0, 1), repeat=4))
        assert compatible_signs(4, edges) == all_choices
        if all_choices:
            compatible += 1
        else:
            incompatible += 1
    assert compatible_signs(3, [(0, 1, 1), (1, 2, 1), (0, 2, 1)]) == 0
    assert compatible_signs(3, [(0, 1, 1), (1, 2, 1), (0, 2, 0)]) == 2
    # A nonconstant overlap already obstructs any pair of exchanges.
    first, second = (0, 0, 1), (0, 1, 0)
    assert set(x ^ y for x, y in zip(first, second)) == {0, 1}
    assert not any(all((x ^ r) == (y ^ s) for x, y in zip(first, second))
                   for r, s in product((0, 1), repeat=2))
    return dict(signed_graphs=3**len(possible_edges), compatible=compatible,
                incompatible=incompatible, triangle_flip_control=True,
                nonconstant_overlap_control=True)


def controls():
    # Two legal worlds share an output, an impossible output has no world.
    assert fiber_loss(1, 2, (0, 0), (1, 1)) == (0, 0, 1)
    assert fiber_loss(1, 2, (0, 1), (1, 1)) == (0, 0, 0)
    # Even a fully revealing observation cannot repair a premise about the taxonomy.
    assert fiber_loss(1, 2, (0, 1, 2), (1, 1, 1)) == (1, 0, 0)
    assert fiber_loss(3, 6, (0, 1, 2), (1, 1, 1)) == (0, 1, 0)
    # Two calibrations work separately; the model identity supplied by an anchor repairs the mixture.
    assert fiber_loss(10, 5, (0, 1, 1, 0), (1, 1, 1, 1)) == (0, 0, 2)
    assert fiber_loss(10, 5, (0, 1, 2, 3), (1, 1, 1, 1)) == (0, 0, 0)
    # Full support matters if the measured error is a proxy for an all-world assertion.
    assert fiber_loss(1, 2, (0, 1, 2), (1, 1, 0)) == (0, 0, 0)


if __name__ == "__main__":
    controls()
    print(json.dumps(dict(binary_inference=test_errors(), causal_reversal=test_relations(),
                          orientation=test_gluing()), indent=2))

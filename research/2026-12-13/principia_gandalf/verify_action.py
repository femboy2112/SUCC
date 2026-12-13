"""Exact finite checks for PRINCIPIA GANDALF II; stdlib only.
Run with python verify_action.py. No selected-source or CI certificate.
"""
from fractions import Fraction as F
from itertools import product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def div(j):
    return tuple(j[k]-j[k-1] for k in range(len(j)))


def current(s):
    assert sum(s) == 0
    acc, prefix = F(0), []
    for value in s:
        acc += value
        prefix.append(acc)
    mean = sum(prefix)/len(s)
    return tuple(x-mean for x in prefix)


def cost(s):
    j = current(s)
    return 2*dot(j, j)


def dipole(m, r):
    return tuple(F(int(k == 0)-int(k == r)) for k in range(m))


def samples(m):
    yield from (dipole(m, r) for r in range(1, m))
    for seed in (2, 3, 5, 11):
        head = [F((seed*(k+1)**2+3*k) % 13-6, seed) for k in range(m-1)]
        yield tuple(head+[-sum(head)])


def main():
    n = 0
    for m in range(2, 33):
        for s in samples(m):
            j = current(s)
            assert div(j) == s and sum(j) == 0
            J = cost(s)
            for k in (F(-3, 2), F(0), F(7, 3)):
                shifted = tuple(x+k for x in j)
                assert div(shifted) == s
                assert 2*dot(shifted, shifted) == J+2*m*k*k
            # Construct dual potential by integrating D^* f = 2 j.
            f = [F(0)]
            for x in j[:-1]:
                f.append(f[-1]-2*x)
            assert tuple(f[k]-f[(k+1)%m] for k in range(m)) == tuple(2*x for x in j)
            assert dot(s, f) == J
            assert dot(tuple(f[k]-f[(k+1)%m] for k in range(m)),
                       tuple(f[k]-f[(k+1)%m] for k in range(m)))/2 == J
            for T in (1, 2, 7):
                per = tuple(x/T for x in j)
                assert tuple(T*x for x in div(per)) == s
                assert 2*T*dot(per, per) == J/T
            n += 1
        for r in range(1, m):
            assert cost(dipole(m, r)) == F(2*r*(m-r), m)
    print(f'PASS {n} signed-flow/dual/deadline cases, m=2..32; all dipoles')

    n = 0
    for m, q in product(range(2, 13), range(2, 6)):
        M = m*q
        for s in samples(M):
            coarse = tuple(sum(s[k] for k in range(a, M, m)) for a in range(m))
            lifted = tuple(coarse[k % m]/q for k in range(M))
            hidden = tuple(a-b for a, b in zip(s, lifted))
            assert all(sum(hidden[k] for k in range(a, M, m)) == 0 for a in range(m))
            assert cost(s) == cost(coarse)/q+cost(hidden)
            assert dot(current(lifted), current(hidden)) == 0
            n += 1
        alias = dipole(M, m)
        assert all(sum(alias[k] for k in range(a, M, m)) == 0 for a in range(m))
        assert cost(alias) == F(2*m*(M-m), M) > 0
    print(f'PASS {n} exact covering decompositions; {44} hidden alias controls')

    # Null and mutation controls: circulation raises cost; nonzero total impossible.
    assert cost((F(0), F(0))) == 0
    try:
        current((F(1), F(0)))
    except AssertionError:
        pass
    else:
        raise AssertionError('nonzero-total discrepancy accepted')
    s = dipole(8, 3)
    j = current(s)
    mutated = tuple(x+1 for x in j)
    assert div(mutated) == s and 2*dot(mutated, mutated) > cost(s)
    print('PASS null, incompatible total, and nonoptimal-current mutation controls')


if __name__ == '__main__':
    main()

"""Directed accelerated Collatz certificates. Integer source x is positive odd.

A right word may outlive the left word by lag. The negative pole is
only a calculation of congruences. Both output paths are positive.
"""
from functools import lru_cache


def _odd(x):
    if type(x) is not int or x < 1 or x % 2 == 0:
        raise ValueError("positive odd source required")


def _natural(n):
    if type(n) is not int or n < 0:
        raise ValueError("nonnegative integer required")


def step(x):
    _odd(x)
    z = 3*x + 1
    a = (z & -z).bit_length() - 1
    return z >> a, a


def mark(word):
    """(P,H,C) on the odd coordinate, then canonical PP index addresses."""
    p = h = 1
    c = 0
    for a in word:
        if type(a) is not int or a < 1:
            raise ValueError("invalid exponent")
        p, h, c = p << a, 3*h, 3*c + p
    u = ((p-c-h)//2 * pow(h, -1, p)) % p
    w = ((h*(2*u+1) + c)//p - 1)//2
    assert 0 <= w < h and p*(2*w+1) == h*(2*u+1)+c
    return p, h, c, u, w


def replay(x, word):
    _odd(x)
    for a in word:
        x, observed = step(x)
        if type(a) is not int or a != observed:
            raise ValueError("false valuation")
    return x


def _record(x, left, z, right):
    if z >= x:
        raise ValueError("no strict saving")
    y = replay(x, left)
    if y != replay(z, right):
        raise ValueError("false merger")
    a, b = mark(left), mark(right)
    q, t = (x-1)//(2*a[0]), (z-1)//(2*b[0])
    for start, k, (p, h, c, u, w) in ((x, q, a), (z, t, b)):
        assert start == 2*(p*k+u)+1 and y == 2*(h*k+w)+1
    common = 0
    for i, j in zip(left, right):
        if i != j:
            break
        common += 1
    d = ((x-z) & (z-x)).bit_length()-1
    assert sum(left[:common]) < d
    if common < min(len(left), len(right)):
        assert d == sum(left[:common]) + min(left[common], right[common])
    return dict(source=x, alternative=z, left=left, right=right, terminal=y,
                left_mark=a, right_mark=b, q=q, alternative_q=t,
                shared=common, departure_depth=d)


def verify(record):
    """Recompute both live paths, marks and signed saving, reject stale metadata."""
    return record == _record(*(record[k] for k in ("source", "left", "alternative", "right")))


def inverse_search(x, y, depth):
    """Any z<x with T^j(z)=y, 0<=j<=depth. Exact, exponential worst case."""
    _odd(x)
    _odd(y)
    _natural(depth)
    todo = [(y, (), depth)]
    while todo:
        end, path, remaining = todo.pop()
        if end < x:
            return end, path
        if remaining == 0 or end % 3 == 0:
            continue
        # At most remaining-1 turns from a source <= x-2 to this predecessor.
        cap = (3**(remaining-1)*(x-1) >> (remaining-1)) - 1
        a = 1 if end % 3 == 2 else 2
        while end << a <= 3*cap+1:
            parent = ((end << a)-1)//3
            todo.append((parent, (a,)+path, remaining-1))
            a += 2
    return None


def shadow_depth(lag):
    _natural(lag)
    return (3**lag).bit_length()-1-lag


def _shadows(b):
    # Complete list with exact excess b, stopping at first hit of -1.
    if b == 0:
        yield 1, ()
        return
    for h in range(3, 2**b, 2):
        v, spent, w = h, 0, []
        while v != 1 and spent <= b and len(w) < 3*b:
            z = 3*v-1
            a = (z & -z).bit_length()-1
            v = z >> a
            w.append(a)
            spent += a-1
        if v == 1 and spent == b:
            yield h, tuple(w)


def _words(n, cap):
    if not n:
        yield ()
    for first in range(1, cap-n+2) if n else ():
        for rest in _words(n-1, cap-first):
            yield (first,) + rest


@lru_cache(maxsize=12)
def shadow_table(lag):
    """All contracting shadow rows, independent of run length and source height.

    Each row encodes extra length, required residue mod 3**length,
    excess b, negative-pole magnitude h, entry word, negative path.
    """
    _natural(lag)
    out = []
    for ell in range(1, lag+1):
        bound = shadow_depth(ell)
        m = 3**ell
        for b in range(bound+1):
            pool = tuple(_shadows(b))
            if not pool:
                continue
            for entry in _words(ell, ell+bound-b):
                p, _, c, _, _ = mark(entry)
                for h, tail in pool:
                    j = ((c*pow(p, -1, m)+h)*pow(2, -b, m)-1) % m
                    out.append((ell, j, b, h, entry, tail))
    return tuple(out)


def _growth(x, n, lag, exit_two):
    if x % (3**lag) == 1 % (3**lag):
        return None
    for ell, j, b, h, entry, tail in shadow_table(lag):
        if len(tail) > n or x % 3**ell != j:
            continue
        p, m, c, _, _ = mark(entry)
        z = (((x+1) << b)-h)*p-c
        assert z % m == 0
        if z//m < x:
            path = entry + tail + (1,)*(n-len(tail))
            return z//m, path + ((2,) if exit_two else ())
    return None


def witness(x, left, lag=0):
    """Exact smaller-source search for an authenticated left cut, including q=0."""
    _natural(lag)
    left = tuple(left)
    y = replay(x, left)
    if x == 1:
        return None
    exit_two = left[-1:] == (2,)
    n = len(left)-int(exit_two)
    fast = (left[:n] == (1,)*n and (x << lag) > 3**lag*(3**lag+1)
            and (not exit_two or n >= max(1, 3*shadow_depth(lag))))
    found = _growth(x, n, lag, exit_two) if fast else inverse_search(x, y, len(left)+lag)
    if found is not None:
        return _record(x, left, *found)
    return None


def first_cut(x, cap, lag=0):
    """First witness on cuts 0..cap, including a possible ancestor at cut zero."""
    _natural(cap)
    _natural(lag)
    _odd(x)
    w, y = (), x
    for i in range(cap+1):
        record = witness(x, w, lag)
        if record is not None:
            return record
        y, a = step(y)
        w += (a,)
    return None


def occupation_bound(x, count, bits=4):
    """Upper bound for rho product^(3M) over count DISTINCT noninitial
    states in the component of a hypothetical least counterexample x.
    Return integer numerator, denominator, exponent, row journal.
    """
    _odd(x)
    if type(bits) is not int or bits < 2:
        raise ValueError("binary depth >=2")
    _natural(count)
    m = 3 << bits
    if x <= m//2:
        raise ValueError("need positive telescope denominators")
    rows, product, total = [], 1, 0
    for j in range(1, m, 2):
        if j % 3 == 0:
            continue
        # Every odd successor is >=x, and so is every odd predecessor.
        a = min(step(j)[1], bits)
        floor = max(x, ((x << a) + 1)//3)
        if j % 3 == 2:
            floor = max(floor, (3*x+1)//2)
        r = ((j+1) & -(j+1)).bit_length()-1
        if 2 <= r <= bits-2 and (3**r*((j+1) >> r)-1) % 4 == 0:
            floor = max(floor, 2*x+1)
        minimum = floor + (j-floor) % m
        d = minimum-m//2
        total += d
        product *= d
        rows.append((j, a, floor, minimum))
    k = len(rows)
    return (total+m*count)**k, product*k**k, 3*m, tuple(rows)


def crossing_obstruction(x, n, bits=4, target=(3, 2)):
    """True excludes a strict P>H crossing with y_n >= target*(x+1/3),
    assuming minimality of x and distinct noninitial states before n.
    """
    if type(n) is not int or n < 1:
        raise ValueError("positive crossing time")
    num, den = target
    if any(type(z) is not int or z <= 0 for z in target):
        raise ValueError("positive ratio")
    top, bottom, exp, _ = occupation_bound(x, n-1, bits)
    return top*den**exp <= bottom*num**exp


def uniform_crossing_bound(bits, multiple, x_min=10**6):
    """For x>=x_min and n-1<=multiple*x. Continuous water filling.
    Each floor is a lower bound in units of x/(6*x_min).
    """
    for z in (bits, multiple, x_min):
        _natural(z)
    if bits < 2 or x_min <= (3 << (bits-1))+1:
        raise ValueError("telescope scale too small")
    m = 3 << bits
    floors = []
    for j in range(1, m, 2):
        if j % 3 == 0:
            continue
        a = min(step(j)[1], bits)
        slope = max(6, 2 << a, 9 if j % 3 == 2 else 0)
        r = ((j+1) & -(j+1)).bit_length()-1
        if 2 <= r <= bits-2 and (3**r*((j+1) >> r)-1) % 4 == 0:
            slope = max(slope, 12)
        floors.append(slope*x_min - 3*m - 2)
    floors.sort()
    total = m*multiple*6*x_min
    den = 1
    for k,d in enumerate(floors, 1):
        total += d
        den *= d
        if k == len(floors) or total <= k*floors[k]:
            break
    return total**k, den*k**k, 3*m, k, floors

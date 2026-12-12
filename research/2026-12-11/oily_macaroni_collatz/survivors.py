"""Finite arithmetic checks for SURVIVORS.md. Python 3.10+, standard library."""
from collections import Counter
from fractions import Fraction
import json
import sys


checks = Counter()


def check(condition, label):
    if not condition:
        raise AssertionError(label)
    checks[label] += 1


def direct(start, m):
    """Literal shortened map. Stop on the next odd input after each odd step."""
    x = start
    steps = []
    actual = True
    for _ in range(m):
        x = (3 * x + 1) // 2
        a = 1
        while x % 2 == 0:
            x //= 2
            a += 1
        steps.append(a)
        actual &= x >= start
    return tuple(steps), x, actual


def recover(m, k, y, carry):
    """Attempt the constructive side-information decoder."""
    P = 3**m
    c = (y * 2**k) % P + carry * P
    times = []
    for i in range(m):
        if c <= 0:
            return None
        t = (c & -c).bit_length() - 1
        times.append(t)
        c -= 3**(m-i-1) * 2**t
    if c or times[0] != 0:
        return None
    times.append(k)
    w = tuple(v-u for u, v in zip(times, times[1:]))
    return w if min(w) > 0 else None


def enumerate_words(m, B):
    """Generator from the affine recursion with the exact prefix test."""
    def walk(i, k, c, w):
        if i == m:
            P = 3**m
            y = c * pow(2**k, -1, P) % P
            h = (2**k-c) * pow(P, -1, 2**(k+1)) % 2**(k+1)
            yield w, k, c, y, h
        else:
            limit = (3**(i+1)).bit_length() - 1 + B
            for a in range(1, limit-k+1):
                yield from walk(i+1, k+a, 3*c + 2**k, w+(a,))
    yield from walk(0, 0, 0, ())


def residue_census(m, B):
    """Independent full odd quotient through the common binary depth."""
    weights, words = Counter(), Counter()
    cap = (3**m).bit_length()-1+B
    for x in range(1, 2**(cap+1), 2):
        w, end, _ = direct(x, m)
        p = 1
        for j, a in enumerate(w, 1):
            p *= 2**a
            if p > (2**B)*3**j:
                break
        else:
            weights[end % 3**m] += 1
            words[w] += 1
    return weights, words


def row(m, B):
    P = 3**m
    cap = P.bit_length()-1+B
    tally, fibres, words, carries = Counter(), Counter(), Counter(), Counter()
    z2 = 0
    for w, k, c, y, h in enumerate_words(m, B):
        v, end, _ = direct(h, m)
        check(w == v and end % P == y and end * 2**k == P*h+c, 'forward')
        check(recover(m, k, y, c//P) == v, 'decode')
        check(recover(m, k, (y+1) % P, c//P) != w, 'target mutation')
        check(recover(m, k, y, c//P+1) != w, 'carry mutation')
        check(3*c <= 2**B * m * P, 'carry aperture')
        check(c < 8*2**B*(k-m+1)*P, 'small-total aperture')
        n = 2**(cap-k)
        tally[y] += n
        fibres[y] += 1
        words[w] += n
        carries[c//P] += 1
        z2 += n*n
    if m <= 10:
        f, g = residue_census(m, B)
        check(f == tally and g == words, 'common aperture census')
    energy = sum(t*t for t in tally.values())
    check(energy >= z2, 'collision lower bound')
    check(tally[P-1] >= 2**(cap-m), 'all-one atom')
    return dict(m=m, B=B, words=len(words), targets=len(fibres),
                max_multiplicity=max(fibres.values()), floor_carry=dict(carries),
                mass=str(Fraction(sum(tally.values()), 2**cap)),
                z2=str(Fraction(z2, 4**cap)),
                projected_energy=str(Fraction(energy, 4**cap)),
                max_atom=str(Fraction(max(tally.values()), 2**cap)))


def box(m, lo, d, N):
    P, predicted, observed = 3**m, Counter(), Counter()
    for w, k, c, y, h in enumerate_words(m, 1):
        modulus = 2**k
        first = ((h-lo)//2) * pow(d, -1, modulus) % modulus
        # Apply the real cap for each prefix, not only the last one.
        a, b, limit = 0, 0, lo + 2*d*(N-1)
        for j, g in enumerate(w, 1):
            b = 3*b + 2**a
            a += g
            if 2**a > 3**j:
                limit = min(limit, b//(2**a-3**j))
        count = max(0, 1+((limit-lo)//(2*d)-first)//modulus)
        check(count*modulus <= N + modulus, 'rounding')
        if count:
            predicted[y] += count
    late = 0
    for i in range(N):
        x = lo + 2*d*i
        w, end, alive = direct(x, m)
        if alive:
            observed[end % P] += 1
            t = 0
            for j, a in enumerate(w, 1):
                t += a
                check(2**t <= 2*3**j, 'actual survival buffer')
            if 2**t > 4*lo and x < 2*lo:
                late += 1
                check(end < P and 0 <= 2**t*end-P*x <= 2*m*P//3,
                      'high-clock shell')
    check(predicted == observed, 'capped AP vs direct')
    if N >= 2**m:
        check(observed[P-1] >= N//2**m, 'negative shadow lifts')
    return dict(m=m, first=lo, stride_parameter=d, N=N, survivors=sum(observed.values()),
                distinct_targets=len(observed), high_clock=late,
                largest_target_count=max(observed.values(), default=0))


def shell(X, m, a):
    """Bucket actual terminal integers in lifted intervals, including wraps."""
    P = 3**m
    buckets = Counter()
    clocks = {}
    windows = {}
    for x in range(X + 1 - X % 2, 2*X, 2):
        w, y, alive = direct(x, m)
        if not alive:
            continue
        k = sum(w)
        # Translate bucket boundaries so the zero residue lies inside a bucket.
        lift, residue = divmod(y+a//2, P)
        cell = lift, residue//a
        buckets[cell] += 1
        clocks.setdefault(cell, set()).add(k)
        windows.setdefault((cell, k), []).append(x)
        check(X <= y < 4*P and 2**k <= 2*P, 'shell transport')
    check(all(len(t) <= 4 for t in clocks.values()), 'lift clocks')
    check(all(3*(max(t)-min(t)) <= 6*a+2*m for t in windows.values()),
          'lift source width')
    return dict(X=X, m=m, width=a, survivors=sum(buckets.values()),
                largest_cell=max(buckets.values(), default=0),
                largest_clock_count=max(map(len, clocks.values()), default=0),
                largest_span=max((max(t)-min(t) for t in windows.values()), default=0))


def replay():
    rows = [row(m, B) for B in [0, 1] for m in range(1, 14)]
    boxes = [box(m, lo, d, N)
             for m in [4, 7, 9, 12]
             for lo, d, N in [(13, 1, 16384), (257, 3**7, 3079),
                              (2**127+3, 3**71, 1555), (91, 1, 45)]]
    a, b = [direct(x, 4) for x in (39, 79)]
    check(a[1:] == b[1:] == (101, True) and a[0] != b[0], 'coarse collision')
    for m in [37, 91, 256, 509]:
        P = 3**m
        t = [(3**i).bit_length()-1 for i in range(m+1)]
        w = tuple(v-u for u, v in zip(t, t[1:]))
        c = sum(3**(m-i-1)*2**t[i] for i in range(m))
        k = t[-1]
        y = (c*pow(2**k, -1, P)) % P
        h = (2**k-c)*pow(P, -1, 2**(k+1)) % 2**(k+1)
        check(6*c > m*P and recover(m, k, y, c//P) == w, 'linear carry holdout')
        for lift in (0, 11, 2**317+1):
            x = h + 2**(k+1)*lift
            v, end, alive = direct(x, m)
            check(w == v and alive and end % P == y, 'large lifts')
            check((P*x+c+1) % 2**k != 0, 'affine mutation')
        check(direct(2**(m+1)-1, m) == ((1,)*m, 2*P-1, True),
              'positive Mersenne control')
    shells = [shell(2**m, m, width) for m in (8, 11, 14, 16)
              for width in (1, m, 2**(m-2))]
    return dict(census=rows, boxes=boxes, shells=shells, collision=[a,b],
                holdout_lengths=[37, 91, 256, 509], checks=dict(checks),
                total=sum(checks.values()))


if __name__ == '__main__':
    json.dump(replay(), sys.stdout, indent=2, sort_keys=True)
    print()

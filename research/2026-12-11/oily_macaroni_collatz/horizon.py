"""Finite integer, matching and residue controls for HORIZON.md."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod
import json


checks = Counter()


def check(key, ok):
    if not ok:
        raise ArithmeticError(key)
    checks[key] += 1


def step(n, z=3):
    return (z*n+1)//2 if n % 2 else n//2


def gaps(n, sums=()):
    if len(sums) == n:
        yield sums
    else:
        j = len(sums)+1
        for u in range((sums[-1] if sums else 0)+1, (3**j).bit_length()):
            yield from gaps(n, sums+(u,))


def paths(m):
    for seq in gaps(m-1):
        yield (1,)+tuple(e+1 for e in seq)


def mark(K):
    q = 3**len(K)
    return sum(3**i*pow(2, -t, q) for i, t in enumerate(K)) % q


def chronological(K):
    return tuple(int(i in K) for i in range(K[-1], 0, -1))


def affine(word):
    c, g = 0, 1
    for i, b in enumerate(word):
        if b:
            c = 3*c+(1 << i)
            g *= 3
    return c, g


def sample(x, word):
    p = [x]
    for b in word:
        check("literal_parity", p[-1] % 2 == b)
        p.append(step(p[-1]))
    return p


def lift(K, future):
    # Fix an actual returning component using T^L x=(2^e-1)/3 at even e.
    word = chronological(K)+future
    c, g = affine(word)
    L = len(word)
    wanted = (1+3*c*pow(2, -L, g)) % (3*g)
    for e in range(2*L+4, 2*L+4+2*g, 2):
        if pow(2, e, 3*g) == wanted:
            break
    else:
        raise ArithmeticError("missing inverse fibre")
    y = ((1 << e)-1)//3
    x, rem = divmod((y << L)-c, g)
    check("termination", x > 0 and rem == 0 and step(y) == 1 << (e-1))
    p = sample(x, word)
    w = p[K[-1]]
    check("fixed_future", p[-1] == y and w > max(p[:K[-1]]) and
          w % 3**len(K) == mark(K))
    return w % (1 << len(future))


def record_codes(m, previous):
    counts = Counter()
    for K in paths(m):
        y = mark(K)
        counts[y] += 1
        word = chronological(K)
        c, g = affine(word)
        mod = 1 << K[-1]
        x = (-c*pow(g, -1, mod)) % mod
        p = sample(x, word)
        check("strict_peak", p[-1] > max(p[:-1]))
        check("convolution", p[-1]*mod == g*x+c and p[-1] % g == y)
        check("mark_extension", mark(K+(K[-1]+1,)) % g == y)
        if m <= 6:
            future = {lift(K, f) for f in product((0, 1), repeat=2)}
            check("four_futures", len(future) == 4)
    if previous is not None:
        check("compatible", {y % 3**(m-1) for y in counts} == set(previous))
    return counts


def decode_test(k):
    by_mark = Counter()
    blocks = {}
    for sums in gaps(k):
        S = sums[-1]
        q = 3**k
        C = sum(3**(k-1-i)*2**v for i, v in enumerate((0,)+sums[:-1]))
        G = tuple(S-u for u in reversed((0,)+sums[:-1]))
        y = mark(G)
        check("forward_decoder", C <= k*3**(k-1) and (y*2**S-C) % q == 0)
        by_mark[y] += 1
        blocks[y] = G
    # Number of totals <=2k and <=1+k/3 possible offsets per total.
    check("multiplicity", max(by_mark.values())*3 <= 2*k*(3+k))
    if k <= 5:
        b = 3*k
        check("buffer", 3**b > 2**b*3**k)
        prefix = tuple(range(1, b+2))
        seen = set()
        for G, H in product(blocks.values(), repeat=2):
            K = prefix+tuple(prefix[-1]+g for g in G)+tuple(prefix[-1]+G[-1]+h for h in H)
            check("strict_blocks", all(2**(u-1) < 3**j for j, u in enumerate(K) if j))
            code = mark(K)
            check("similarity", code not in seen and code % 3**len(prefix) == mark(prefix))
            seen.add(code)
        check("full_branch_count", len(seen) == len(blocks)**2)
    return [sum(by_mark.values()), len(by_mark), max(by_mark.values())]


def matching(vals, c, q):
    # Direct clock-level augmenting paths, independent of the cell formula.
    pairs = {}
    def add(i, used):
        for j, x in enumerate(vals):
            if (x-vals[i]-c) % q or j in used:
                continue
            used.add(j)
            if j not in pairs or add(pairs[j], used):
                pairs[j] = i
                return True
        return False
    return sum(add(i, set()) for i in range(len(vals)))


def transport(m, counts):
    q = 3**m
    out = []
    for values in (list(counts), list(counts.elements()), list(counts)+[0, 0, 1]):
        mass = Counter(values)
        matches = []
        for c in range(q):
            M = matching(values, c, q)
            formula = sum(min(t, mass[(y+c) % q]) for y, t in mass.items())
            check("augmenting_paths", M == formula)
            matches.append(M)
        avg = Fraction(sum(matches), q*len(values))
        eta = Fraction(sum(n for y, n in mass.items() if y not in counts), len(values))
        energy = Fraction(q*sum(v*v for v in mass.values()), len(values)**2)
        check("mean_capacity", avg <= Fraction(len(counts), q)+2*eta)
        check("energy", energy >= Fraction(q, len(counts))*(1-eta)**2)
        out.append([str(eta), str(avg), str(energy)])
    check("saturation", Fraction(out[0][1]) == Fraction(len(counts), q) and
          Fraction(out[0][2]) == Fraction(q, len(counts)))
    return out


def entropy_factor(keys, symbols):
    # For N equally weighted clocks return 2**(N * H(symbols | keys)).
    def powers(counts):
        return prod(n**n for n in counts.values())
    return Fraction(powers(Counter(keys)), powers(Counter(zip(keys, symbols))))


def stationary_tests():
    positive = 0
    for n in range(1, 7):
        for tape in product((0, 1), repeat=n):
            if not any(tape):
                continue
            for m in range(1, 6):
                q = 3**m
                marks, pasts, contexts, bits = [], [], [], []
                for j in range(n):
                    c, g = affine(tape[j:]+tape[:j])
                    y = c*pow((1 << n)-g, -1, q) % q
                    W = tuple(tape[i % n] for i in range(j-m, j))
                    future = tuple(tape[i % n] for i in range(j, j+m))
                    C, G = affine(W)
                    D = max(Fraction(2**t, 3**sum(W[:t])) for t in range(m+1))
                    check("ternary_decoder", (y*2**m-C) % G == 0 and
                          Fraction(C, G) <= m*D)
                    marks.append(y)
                    pasts.append(W)
                    contexts.append((y, future))
                    bits.append(W[-1])
                for j in range(n):
                    check("cyclic_law", (2*marks[(j+1) % n]-
                          3**tape[j]*marks[j]-tape[j]) % q == 0)
                conditional = entropy_factor(contexts, bits)
                positive += int(conditional > 1)
                check("entropy_chain", entropy_factor(marks, pasts) >= conditional**m)
    check("positive_conditional_entropy", positive > 0)
    return positive


def interval_tests():
    n = 23
    for m in range(1, 9):
        q = 3**m
        observed = set()
        for z in (7, 27, 97, 871, 6171, 77031, 837799, (1 << 257)-1):
            labels = [z]
            for _ in range(n+2*m):
                labels.append(step(labels[-1]))
            bits = tuple(x % 2 for x in labels)
            dates = range(1, n+1)
            windows = [bits[i:i+m] for i in dates]
            marks = [labels[i+m] % q for i in dates]
            matches = []
            for j in range(m+1):
                cells = [Counter(), Counter()]
                for i in dates:
                    u = i+j
                    cells[bits[u-1]][labels[u] % q, bits[u:u+m]] += 1
                matches.append(2*sum((cells[0] & cells[1]).values()))
            observed.add(matches[0])
            F = entropy_factor(marks, windows)
            check("shift_loss", all(a >= matches[0]-2*j
                                    for j, a in enumerate(matches)))
            check("interval_chain", F >= 2**sum(matches[1:]))
            drawdowns = prod(max(Fraction(2**t, 3**sum(W[:t]))
                                 for t in range(m+1)) for W in windows)
            check("interval_decoder", F <= (m+1)**(3*n)*2**n*drawdowns)
            # Finite surrogate for the proof: reference frequency 2/3 and
            # maximum excess over suffixes of exactly the observed windows.
            excess3 = max(3*sum(W[t:])-2*(m-t)
                          for t in range(m+1) for W in windows)
            cost3 = n*(excess3+2*m)-3*m*sum(bits[1:n+1])+3*m*(m-1)//2
            check("interval_drawdown", drawdowns**3 <= Fraction(3)**cost3)
        if m == 1:
            check("interval_controls", 0 in observed and max(observed) > 0)


def controls():
    weak = (1, 3, 4)
    p = sample(11, chronological(weak))
    check("earlier_peak", p == [11, 17, 26, 13, 20] and
          all(2**t < 3**(j+1) for j, t in enumerate(weak)) and
          p[-1] % 9 != 8)
    p = [7]
    for _ in range(3):
        p.append(step(p[-1], 5))
    check("multiplier_mutation", p == [7,18,9,23] and p[-1] % 9 != 8)
    check("insufficient_depth", step(3) == 5 and step(3) % 9 != 8)
    for k in (160, 253, 512, 1024):
        z = (1 << k)-1
        w = z
        m = k//2
        for _ in range(k):
            w = step(w)
        check("holdout_record", w == 3**k-1 and
              (w+1)*2**m >= 2400*(2*m)**14*3**m and
              w % (3**m) == mark(tuple(range(1, m+1))))
        check("one_step_can_pass_mark", step(2*w+1) % 9 == 8)
        x = 2*w+3
        y = step(x)
        check("early_exit_tail", y % 9 != 8 and (x+1)*3**m >= (y+1)*2**m)
    for z in range(1, 1025):
        u, odd, peak = z, [], z
        for n in range(1, 101):
            if u % 2:
                odd.append(n-1)
            u = step(u)
            if u > peak:
                m = min(5, len(odd))
                K = tuple(n-i for i in reversed(odd[-m:]))
                check("record_word", u % (3**m) == mark(K))
                for j in range(2, m+1):
                    # Check the exact inhomogeneous rise identity at all small cuts.
                    cut = n-K[j-1]+1
                    v = z
                    for _ in range(cut):
                        v = step(v)
                    slope = Fraction(3**(j-1), 2**(n-cut))
                    check("peak_correction", v < u and v*slope < u)
                peak = u


if __name__ == "__main__":
    census, transport_rows, blocks = {}, {}, {}
    previous = None
    for m in range(1, 13):
        previous = record_codes(m, previous)
        census[m] = [sum(previous.values()), len(previous), max(previous.values())]
        if m <= 6:
            transport_rows[m] = transport(m, previous)
        if m <= 10:
            blocks[m] = decode_test(m)
    controls()
    interval_tests()
    positive = stationary_tests()
    print(json.dumps(dict(scope="exact finite checks only", checks=dict(checks),
                          positive_entropy_cases=positive,
                          counts_columns=["words", "marks", "max_multiplicity"],
                          records=census, forward_blocks=blocks, transport=transport_rows,
                          transport_columns=["leakage", "mean capacity", "energy"]),
                     indent=2, sort_keys=True))

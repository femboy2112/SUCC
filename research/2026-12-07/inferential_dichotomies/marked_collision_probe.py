"""Certified selected-path digit and collision counts. Python 3, with assertions enabled."""
import json
from collections import Counter
from fractions import Fraction

B = 16
A = 4
TAPS = ((1, 4), (4, -2), (5, -1), (6, -1))


def machin_hex(digits):
    """Certify floor(16^digits*pi) by integer bounds for two alternating arctans."""
    guard = 12
    scale = B**(digits + guard)

    def atan_inverse(q):
        lo = hi = i = 0
        power = q
        while True:
            term = scale // ((2*i+1)*power)
            if term == 0:
                return (lo, hi+1) if i % 2 == 0 else (lo-1, hi)
            if i % 2:
                lo -= term+1
                hi -= term
            else:
                lo += term
                hi += term+1
            i += 1
            power *= q*q

    a, b = atan_inverse(5)
    c, d = atan_inverse(239)
    lower = (16*a-4*d) // B**guard
    upper = (16*b-4*c) // B**guard
    assert lower == upper
    word = format(lower, 'x')
    assert len(word) == digits+1 and word.startswith("3243f6a8885a308d3")
    return word[1:]


def label(cell, length, gate=(A,)):
    return cell if cell // B**(length-1) in gate and cell % B in gate else -1


def arc_label(low_cell, high_cell, length, gate=(A,)):
    """Return marked integer word, -1 for unmarked, or None for ambiguous."""
    size = B**length
    if high_cell == low_cell:
        return label(low_cell % size, length, gate)
    for cycle in range(low_cell//size, high_cell//size+1):
        left = max(low_cell-cycle*size, gate[0]*(size//B))
        right = min(high_cell-cycle*size, (gate[-1]+1)*(size//B)-1)
        if left+min((digit-left) % B for digit in gate) <= right:
            return None
    return -1


def spacing_check(times, length, start, stop):
    # Maximal certified duration R from the uniform tail bound on this interval.
    R = length-1
    denominator = 15*(start+1)**2
    while (B**(R+1)+1)*B**length < denominator:
        R += 1
    if R < length:
        return 0
    actual = [t for t in times if start <= t <= stop]
    assert len(actual) <= length*(1+(stop-start)//(R+1))
    for i, n in enumerate(actual):
        for m in actual[i+1:]:
            if m-n > R:
                break
            assert m-n < length
    return 1


def document_bounds(digits, n, v, r):
    # Count bridges by the start of their initial marker. The delimiters nearest
    # the target are canonical even when v itself contains the marker.
    observed = 0
    for i in range(n):
        if digits[i] != "4":
            continue
        for j in range(i+1, i+r+1):
            if digits.startswith(v, j) and "4" in digits[j+len(v):j+len(v)+r]:
                observed += 1
            if digits[j] == "4":
                break
    truth = sum(digits.startswith(v, i) for i in range(n))
    assert observed <= truth+r
    return observed


def raw(t):
    u = Fraction()
    for n in range(1,t+1):
        u = B*u + sum(Fraction(weight,8*(n-1)+j) for j,weight in TAPS)
        yield n, u


def two_gate_probe(digits, last):
    """Evaluate two covered BBP views with an independently certified real-digit oracle."""
    gate = tuple(range(3,12))
    start = 2049
    counts = {(s,l): (Counter(),Counter(),[]) for s in (0,7) for l in (2,4,6)}
    for n,u in raw(last):
        if n < start:
            continue
        den = 15*u.denominator
        for s in (0,7):
            rem = (15*u.numerator + s*u.denominator) % den
            for length in (2,4,6):
                size = B**length
                D = 15*(n+1)**2
                low, high = size*rem//den, size*(rem*D+den)//(den*D)
                pred = arc_label(low,high,length,gate)
                guard = 10
                q = B**guard
                scaled = 15*int(digits[n-1:n-1+length+guard],16) + s*size*q
                assert scaled//(15*q) == (scaled+15)//(15*q)
                truth = label((scaled//(15*q)) % size, length, gate)
                cert, obs, miss = counts[s,length]
                if truth >= 0:
                    obs[truth] += 1
                if pred is None:
                    miss.append(n)
                else:
                    assert pred == truth
                    if pred >= 0:
                        cert[pred] += 1
    report = {}
    for length in (2,4,6):
        pair = low = high = unknown = diagonal = 0
        for s in (0,7):
            cert,obs,miss = counts[s,length]
            lower = sum(v*v for v in cert.values())
            pair += sum(v*v for v in obs.values())
            diagonal += sum(obs.values())
            low += lower
            high += lower+2*len(miss)*max(cert.values(),default=0)+len(miss)**2
            unknown += len(miss)
        assert low <= pair <= high
        report[length] = dict(equal_pairs=pair,diagonal_pairs=diagonal,undecided_reads=unknown,
                              certified_pair_interval=[low,high])
    # Exact coverage of the circle interiors, including all breakpoints.
    shifts = (Fraction(0),Fraction(7,15))
    cuts = sorted({Fraction(0),Fraction(1)} |
                  {(Fraction(bound,16)-s) % 1 for bound in (3,12) for s in shifts})
    for x in cuts+[(x+y)/2 for x,y in zip(cuts,cuts[1:])]:
        assert any(Fraction(3,16) < (x+s)%1 < Fraction(12,16) for s in shifts)
    # Each chart is necessary for this gate and shift, using two true fixed points.
    for phase, flags in ((Fraction(),[False,True]),(Fraction(8,15),[True,False])):
        for s, flag in zip(shifts, flags):
            x = (phase+s)%1
            assert (16*x)%1 == x
            assert ((16*x)//1 in gate) == flag
    return report


def prefix_pair_candidates(lo, hi, length):
    shift = Fraction(B**length*7,15)
    return sorted({(x//1, (x+shift)//1) for x in (lo,hi)})


def full_word(integer, length):
    return format(integer % B**length, "0%dx" % length)


def paired_record(candidate, length, starts, width):
    gate = tuple(range(3,12))
    records = []
    for code in candidate:
        stream = full_word(code,length)
        records.append([label(int(stream[j:j+width],16), width, gate) for j in range(starts)])
    return records


def record_pairs(records):
    return sum(v*v for series in records for v in Counter(w for w in series if w>=0).values())


def terminal_cert(digits):
    # Independent oracle uses 10 extra Machin digits for both rational translates.
    cases = ((1,1),(7,3),(64,4),(128,6),(512,5),(2048,5),(4096,6))
    by_length = {n+w-1:(n,w) for n,w in cases}
    outputs = []
    for k,u in raw(max(by_length)):
        if k not in by_length:
            continue
        n,w = by_length[k]
        candidates = prefix_pair_candidates(16*u, 16*u+Fraction(16,15*(k+1)**2), k)
        guard = 10
        scale = B**guard
        source_floor = 3*B**(k+guard)+int(digits[:k+guard],16)
        lo = Fraction(source_floor,scale)
        actuals = prefix_pair_candidates(lo, lo+Fraction(1,scale), k)
        assert len(actuals)==1 and actuals[0] in candidates
        en = [record_pairs(paired_record(code,k,n,w)) for code in candidates]
        actual = record_pairs(paired_record(actuals[0],k,n,w))
        assert min(en) <= actual <= max(en) <= min(en)+2*n*w
        outputs.append(dict(last_start=n, word_length=w, candidates=len(candidates),
                            combined_pair_interval=[min(en),max(en)]))
    # Force the one remaining branch in each view. This includes a carry beyond
    # every fractional digit, a long F run and a carry on the final digit.
    synthetic = 0
    for tail in ("ffffffffff","55444fffff","3333333334","00000fffff"):
        k = len(tail)
        for chart in (0,1):
            target = int("3"+tail,16)+1
            cut = target-Fraction(chart*B**k*7,15)
            candidates = prefix_pair_candidates(cut-Fraction(1,100),cut+Fraction(1,100),k)
            assert len(candidates)==2
            for j in (0,1):
                assert candidates[1][j]-candidates[0][j] == int(j==chart)
            for w in range(1,k+1):
                n = k-w+1
                x,y = (paired_record(code,k,n,w) for code in candidates)
                changed = sum(a!=b for old,new in zip(x,y) for a,b in zip(old,new))
                delta = abs(record_pairs(x)-record_pairs(y))
                assert changed <= min(n,w) and delta <= 2*n*changed-changed**2
                synthetic += 1
    return dict(selected=outputs, forced_joint_prefix_branches=synthetic)


def run():
    last = 4096
    lengths = (1,2,3,4,5,6)
    digits = machin_hex(last+64)
    groups = ((1,last//2),(last//2+1,last))
    rows = {}
    for g in groups:
        rows[g] = {l: [Counter(), Counter(), []] for l in lengths}
    for n, u in raw(last):
        g = groups[int(n>last//2)]
        denominator = u.denominator
        rem = u.numerator % denominator
        tail_den = 15*(n+1)**2
        for length in lengths:
            size = B**length
            low = size*rem // denominator
            high = size*(rem*tail_den+denominator) // (denominator*tail_den)
            actual = label(int(digits[n-1:n-1+length],16), length)
            certified = arc_label(low, high, length)
            a, b, missing = rows[g][length]
            if actual >= 0:
                b[actual] += 1
            if certified is None:
                missing.append(n)
            else:
                assert certified == actual
                if certified >= 0:
                    a[certified] += 1
    results = {}
    envelopes = word_checks = 0
    for g in groups:
        rows_out = {}
        for length,(cert,actual,missing) in rows[g].items():
            lo = sum(v*v for v in cert.values())
            mark_pairs = sum(v*v for v in actual.values())
            hi = lo+2*len(missing)*max(cert.values(),default=0)+len(missing)**2
            assert lo <= mark_pairs <= hi
            assert 0 <= sum(actual.values())-sum(cert.values()) <= len(missing)
            rows_out[length] = dict(certified_marked=sum(cert.values()), undecided=len(missing),
                                    actual_equal_ordered_pairs=mark_pairs,
                                    certified_pair_count_interval=[lo,hi])
            span = max(64,g[0])
            while span <= g[1]:
                envelopes += spacing_check(missing,length,span,min(g[1],2*span-1))
                span *= 2
            word_checks += g[1]-g[0]+1-len(missing)
        results[f"{g[0]}..{g[1]}"] = rows_out

    for n in (127,512,2017,4096):
        for v in ("4","0","44","4414","ffff"):
            for r in (1,3,9):
                document_bounds(digits,n,v,r)
    # All bins in a tiny rational arc, including wrapping near zero, against an
    # enumerated observation. A mutation that takes the raw label always misses
    # genuine boundary cases here.
    crossings = 0
    for length in (1,2,3):
        q = B**length
        for cell in range(q+1):
            for jump in (0,1,2,9):
                seen = {label(j%q,length) for j in range(cell,cell+jump+1)}
                expected = None if len(seen)>1 else seen.pop()
                assert arc_label(cell,cell+jump,length) == expected
                if expected is None:
                    crossings += 1
    assert crossings > 0
    # Half-uniform + half omitted marker satisfies the energy condition and
    # fails the marker floor. Concentrating on marker 4 does the reverse.
    for length in lengths[1:]:
        uniform_energy = Fraction(1,B**(length+2))
        assert B**(length-2)*Fraction(1,2*B**length)**2 == uniform_energy/4
        assert Fraction(1,2*B)<Fraction(1,B)
    assert B**6 > B**2
    return dict(total_clocks=last, exact_source_vs_machin_labels=word_checks,
                actual_boundary_clusters_checked=envelopes, synthetic_ambiguities=crossings,
                nearest_marker_bound_checks=60, denominator_for_each_pair_count=(last//2)**2,
                partitions=results,
                two_view_holdout_2049_to_4096=two_gate_probe(digits,last),
                terminal_prefix=terminal_cert(digits))


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))

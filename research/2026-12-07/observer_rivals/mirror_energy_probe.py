"""Conditional collision energies for forward and reversed winding observations."""
import argparse
from collections import Counter
from fractions import Fraction
import json
from itertools import product
from pathlib import Path
import sys

BASE = 16


def collision(counts, n):
    return Fraction(sum(count * count for count in counts.values()), n * n)


def defects(words):
    """Compute once using collision counts and again from the actual residuals."""
    n = len(words)
    joint = Counter(words)
    prefix = Counter(word[:-1] for word in words)
    suffix = Counter(word[1:] for word in words)
    center = collision(joint, n)
    pair = [center - collision(marginal, n) / BASE for marginal in (prefix, suffix)]
    for index, marginal in enumerate((prefix, suffix)):
        residuals = []
        for word, count in marginal.items():
            for symbol in range(BASE):
                extension = word + (symbol,) if index == 0 else (symbol,) + word
                residuals.append(BASE * joint[extension] - count)
        assert Fraction(sum(value**2 for value in residuals), (n * BASE)**2) == pair[index]
    return pair


def centered(tape, starts, depth):
    """Compute the bounded score using actual ordered clock pairs in two orientations."""
    n = len(starts)
    sums = []
    history = []
    for forward in (True, False):
        sign = -1 if forward else 1
        weights = [0] * (depth + 1)
        for i in starts:
            for j in starts:
                contrast = BASE * int(tape[i] == tape[j]) - 1
                weights[0] += contrast
                for k in range(1, depth + 1):
                    if tape[i + sign*k] != tape[j + sign*k]:
                        break
                    weights[k] += contrast
        terms = [Fraction(x, BASE * n * n) for x in weights]
        for k, term in enumerate(terms):
            beginnings = [i-k if forward else i for i in starts]
            words = [tuple(tape[s : s+k+1]) for s in beginnings]
            assert term == defects(words)[0 if forward else 1]
        sums.append(sum(term / 2**(k+1) for k, term in enumerate(terms)))
        history.append([str(term) for term in terms[:3]])
    assert abs(sums[0]-sums[1]) <= Fraction(2 * BASE + 4, n * BASE)
    for k in range(depth+1):
        words = [tuple(tape[i:i+k+1]) for i in starts]
        left, right = defects(words)
        assert abs(left-right) <= Fraction(2, n*BASE)
    return {"clocks":n,"pairs":n*n,"depth":depth,
            "means":[str(value) for value in sums],"first_three_terms":history}


def de_bruijn_two():
    """Euler circuit in the complete directed graph with one edge per ordered pair."""
    outgoing = [list(range(BASE)) for _ in range(BASE)]
    trail, circuit = [0], []
    while trail:
        state = trail[-1]
        if outgoing[state]:
            trail.append(outgoing[state].pop())
        else:
            circuit.append(trail.pop())
    return list(reversed(circuit))[:-1]


def cyclic_defects(cycle, depth):
    values = []
    for k in range(depth+1):
        blocks = [tuple(cycle[(i+j) % len(cycle)] for j in range(k+1))
                  for i in range(len(cycle))]
        forward, backward = defects(blocks)
        assert forward == backward
        values.append(forward)
    return values


def periodic_energy(cycle, radix):
    """Sum all depths exactly, including the constant tail after a full period."""
    period = len(cycle)
    previous, energy = Fraction(1), Fraction(0)
    for k in range(period):
        words = Counter(tuple(cycle[(i+j) % period] for j in range(k+1))
                        for i in range(period))
        current = collision(words, period)
        energy += (current - previous/radix) / 2**(k+1)
        previous = current
    return energy + previous * Fraction(radix-1, radix * 2**period)


def arbitrary_period_minimum(period, radix):
    """Floor/ceil histogram lower bound with the exact geometric tail."""
    prefactor = 1-Fraction(1,2*radix)
    total, depth, bins = Fraction(0), 1, radix
    while bins < period:
        r = period % bins
        total += Fraction(r*(bins-r), 2**depth*bins*period**2)
        depth += 1
        bins *= radix
    total += Fraction(2, 2**depth*period)
    return prefactor * total - Fraction(1,2**depth*bins)


def arbitrary_checks(db):
    binary = []
    for period in range(1,10):
        primitive = [w for w in product(range(2),repeat=period)
                     if all(w != w[s:]+w[:s] for s in range(1,period))]
        minimum = min(periodic_energy(w,2) for w in primitive)
        assert minimum == arbitrary_period_minimum(period,2)
        binary.append(str(minimum))
    zero = next(i for i,a in enumerate(db) if (a,db[(i+1)%len(db)]) == (0,0))
    longer = db[:zero]+[0]+db[zero:]
    wrapped = longer+longer[:2]
    hist = [Counter(tuple(wrapped[i:i+k]) for i in range(len(longer))) for k in (1,2,3)]
    assert sorted(hist[0].values()) == [16]*15+[17]
    assert sorted(hist[1].values()) == [1]*255+[2]
    assert len(hist[2]) == 257
    # After depth 3 the phase has been identified, so the tail is constant.
    previous, energy = Fraction(1), Fraction(0)
    for k,counts in enumerate(hist):
        current = collision(counts,257)
        energy += (current-previous/16)/2**(k+1)
        previous = current
    energy += previous*Fraction(15,16*8)
    low = arbitrary_period_minimum(256,16)
    assert energy == arbitrary_period_minimum(257,16) > low
    first_better = next(p for p in range(257,273) if arbitrary_period_minimum(p,16)<low)
    assert first_better == 272
    return {"binary_exact_periods_1_to_9":binary,
            "hex_256":str(low),"hex_257":str(energy),"difference":str(energy-low),
            "first_period_improving_256":first_better}


def extremal_controls():
    rows = []
    for m in (1,2,3):
        bound = 2**m
        predicted = Fraction(1, 2 * 4**m)
        winners, total = [], 0
        for length in range(1,bound+1):
            for word in product(range(2),repeat=length):
                total += 1
                energy = periodic_energy(word,2)
                assert energy >= predicted
                if energy == predicted:
                    winners.append(word)
                    patterns = {tuple(word[(i+j)%length] for j in range(m))
                                for i in range(length)}
                    assert len(patterns) == bound == length
        necklaces = {min(w[i:]+w[:i] for i in range(len(w))) for w in winners}
        assert necklaces
        rows.append({"order":m,"all_marked_candidates":total,
                     "minimizing_phases":len(winners),"cycles":len(necklaces),
                     "minimum_energy":str(predicted)})
    return rows


def run(packet_dir):
    sys.path.insert(0, str(packet_dir))
    from winding_digit_probe import RANGES, model_numerators, winding
    clocks = [n for a,b in RANGES for n in range(a,b)]
    nums = model_numerators(clocks)
    actual = []
    anchors = set()
    for start,end in RANGES:
        digits = []
        for n in range(start,end-1):
            measured = winding(nums[n] % 256, nums[n+1] % 256) % BASE
            assert measured == nums[n+1] // 256 % BASE
            digits.append(measured)
        anchors.update(zip(digits,digits[1:]))
        depth = 4
        actual.append({"source_clocks":[start,end-2],
                       **centered(digits,range(depth,len(digits)-depth),depth)})
    cycle = list(range(BASE))
    pairs = {(a,cycle[(i+1) % BASE]) for i,a in enumerate(cycle)}
    assert not (pairs & {(b,a) for a,b in pairs})
    directed = cyclic_defects(cycle,2)
    assert directed[:2] == [0,Fraction(15,256)]
    db = de_bruijn_two()
    assert len(db) == BASE**2
    rotations = {(a,db[(i+1)%len(db)]):i for i,a in enumerate(db)}
    assert len(rotations) == BASE**2 and anchors <= rotations.keys()
    delayed = cyclic_defects(db,3)
    assert delayed[:3] == [0,0,Fraction(BASE-1,BASE**3)]
    # An exactly uniform population of triples calibrates the k=2 null in both directions.
    assert defects([(a,b,c) for a in cycle for b in cycle for c in cycle]) == [0,0]
    return {"authentic":actual,"directed_cycle":[str(v) for v in directed],
            "de_bruijn_order_two":[str(v) for v in delayed],
            "uniform_triple_population":BASE**3,"genuine_anchor_words":len(anchors),
            "exhaustive_binary_extrema":extremal_controls(),
            "arbitrary_periods":arbitrary_checks(db)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--packet-dir",type=Path,
                        default=Path(__file__).resolve().parents[1] / "ordinal_disclosure")
    print(json.dumps(run(parser.parse_args().packet_dir.resolve()),indent=2))

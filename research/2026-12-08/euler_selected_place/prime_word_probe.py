"""Recover genuine BBP raw carry differences through 37 and 73 and test their collision law."""
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations, product

BASE = 16
PERIOD = 9
MODULI = (37, 73)


def raw_source(last):
    x = Fraction(0)
    winding = 0
    windings = [0]
    carries = []
    for j in range(1, last + 1):
        k = 8 * (j - 1)
        r = Fraction(4, k+1)-Fraction(2, k+4)-Fraction(1, k+5)-Fraction(1, k+6)
        total = BASE*x+r
        carry = total.__floor__()
        x = total-carry
        winding = BASE*winding+carry
        carries.append(carry)
        windings.append(winding)
    return carries, windings


def anchored(p, y, prefix):
    carry = list(prefix)
    for a, b in zip(y, y[1:]):
        diff = (b - BASE*a + p//2) % p - p//2
        assert -16 <= diff <= 16
        carry.append(carry[len(carry)-PERIOD]+diff)
    return carry


def collisions(seq, B, length):
    counts = Counter(tuple(seq[n:n+length]) for n in range(B, 2*B))
    return sum(c*(c-1)//2 for c in counts.values())


def unit_relations(p):
    matches = []
    for indices in combinations(range(PERIOD), 3):
        for signs in product((1,-1), repeat=3):
            if sum(s*BASE**i for s, i in zip(signs, indices)) % p == 0:
                matches.append((indices, signs))
    return matches


def leading_cycles(matches):
    bank=set()
    for indices,signs in matches:
        word=[0]*PERIOD
        for index,sign in zip(indices,signs):
            word[index]=sign
        bank.add(tuple(word))
    cycles = Counter()
    while bank:
        start=min(bank)
        word=start
        weight=Fraction(1)
        length=0
        while word in bank:
            bank.remove(word)
            weight *= Fraction(16-abs(word[0]),16)
            length += 1
            word=word[1:]+word[:1]
        assert word==start and PERIOD%length==0
        cycles[f"{length} ticks, weight {weight}"]+=1
    return dict(sorted(cycles.items()))


def kernel_count(p, k):
    weights = [(u,(16-abs(u))**k) for u in range(-15,16)]
    counts = [1] + [0]*(p-1)
    for i in range(PERIOD):
        w = pow(BASE, i, p)
        updated = [0]*p
        for r, c in enumerate(counts):
            for u, g in weights:
                updated[(r+w*u)%p] += c*g
        counts = updated
    return counts[0]


def small_alphabet_control():
    # Test the kernel product against all pairs of overlapping binary words.
    base, period, p, length = 2, 3, 7, 4
    m = length + period-1
    raw = list(product(range(base), repeat=m))
    observed = Counter()
    for word in raw:
        y = tuple(sum(base**(period-j-1)*v for j,v in enumerate(word[i:i+period]))%p
                  for i in range(length))
        observed[y]+=1
    exact = sum(c*c for c in observed.values())
    via_differences = 0
    for u in product((-1,0,1),repeat=period):
        if sum(base**(period-j-1)*v for j,v in enumerate(u))%p == 0:
            c = 1
            for j,v in enumerate(u):
                c *= (base-abs(v))**len(range(j,m,period))
            via_differences += c
    assert exact == via_differences
    return exact


def main():
    carries, wind = raw_source(2065)
    assert max(carries) <= 16 and min(carries) >= 0
    ys = {}
    relation_counts = {}
    for p in MODULI:
        assert pow(16,9,p)==1 and pow(16,3,p)!=1
        y = [(b-a)%p for a,b in zip(wind,wind[PERIOD:])]
        assert anchored(p,y,carries[:PERIOD])==carries
        for n,v in enumerate(y):
            assert v == sum(d*16**(8-j) for j,d in enumerate(carries[n:n+9]))%p
        ys[p] = y
        matches = unit_relations(p)
        geometric = sum(len(set(signs))==1 for indices,signs in matches)
        relation_counts[p] = dict(total=len(matches),geometric=geometric,
                                  additional=len(matches)-geometric,primitive_cycles=leading_cycles(matches))
    assert (relation_counts[37]["total"],relation_counts[73]["total"])==(24,6)
    assert (16**3+16**7-1)%37 == 0 and (16**3+16**7-1)%73 != 0
    # A composite divisor supplies the same centered chronological transport.
    composite = 35
    assert (16**PERIOD-1)%composite==0
    composite_y=[(b-a)%composite for a,b in zip(wind,wind[PERIOD:])]
    assert anchored(composite,composite_y,carries[:PERIOD])==carries
    assert (16**PERIOD-1)%19==0 and 9%19==(-10)%19
    rows=[]
    for b in (128,255,512,1024):
        rows.append({"shell":b,"off_diagonal_unordered_equal_observation_blocks":
                     {str(p):{str(n):collisions(ys[p],b,n) for n in (1,2,3,5,9)} for p in MODULI}})
    ratios = {}
    for k in (1,8,64,256,512,1024):
        zero=16**(9*k)
        a=kernel_count(37,k)-zero
        b=kernel_count(73,k)-zero
        ratios[k]=(10**6*a)//b
        lead = (15**3 * 16**6)**k
        remainder_ceiling = 31**9 * (14*15*16**7)**k
        assert 0<=a-24*lead<=remainder_ceiling
        assert 0<=b-6*lead<=remainder_ceiling

    print(json.dumps({"source_carries":len(carries),"carry_range":[min(carries),max(carries)],
                      "prime_reconstructions":2,"composite_reconstruction":composite,"three_unit_relations":relation_counts,
                      "iid_excess_collision_ratio_37_over_73_floor_millionths":ratios,
                      "small_binary_direct_pair_control":small_alphabet_control(),
                      "source_samples":rows},indent=2))


if __name__=="__main__":
    main()

"""Second derivation of the 1,520 occupation rows via packed polynomials."""
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path


def audit():
    receipt = json.loads(Path(__file__).with_name("occupation.json").read_text())
    radix = 1 << 456  # total count below 2^450
    powers = [3**i for i in range(451)]
    low = [0]*71
    mass = F()
    rows = []
    for d in range(71,451):
        p = d-3
        by_slot = {}
        for q in range(1,9):
            events = []
            upper = q << p
            if upper > 1 << 70:
                poly = radix
                degree = 0
                for j in range(2,p+1):
                    while ((upper >> j)+1)*powers[degree] <= 1 << 70:
                        degree += 1
                    poly += poly << 456
                    poly = (poly >> (456*degree)) << (456*degree)
                packed = poly.to_bytes(57*(p+1),"little")
                for k in range(1,p+1):
                    num = int.from_bytes(packed[57*k:57*k+57],"little")
                    if num:
                        # First a>=0 for which q*3^k+(3/2)^k < 2^a.
                        a = ((q << k)+1)*powers[k]
                        events.append((a.bit_length()-k,num))
            by_slot[q] = events
        for w in (5,6,7,8):
            a_prev, high, changes = 0,0,{}
            for q in range(1,w+1):
                eligible = q
                weight = eligible-eligible//3
                if weight == a_prev:
                    continue
                a_prev = weight
                for a,v in by_slot[w-q+1]:
                    changes[a] = changes.get(a,0)+v
                    high += v
            best = (high,-1)
            for a in sorted(changes):
                if a >= d:
                    break
                high -= changes[a]
                best = min(best,(sum(low[:a+1])+high,a))
            value = p+best[0]
            rows.append((d,w,value,best[1]))
            mass += value*(F(1,(w-1)<<p)-F(1,w<<p))
        low.append(value)
    assert mass == F(*receipt["initial"])
    assert sha256(json.dumps(rows).encode()).hexdigest() == receipt["layers_sha256"]
    rest = F()
    for i in range(1,6):
        r = F(1,32)
        u = F(5,4)**5/F(3,2)**3
        v = F(27,32)
        rest += u**90/(1-u)+(1+F(1,2**i))*v**90/(1-v)
        rest += F(5,2**i)*r**90*(90-89*r)/(1-r)**2
    assert rest < F(*receipt["tail"])
    assert mass+rest < F(7,20)
    # Upper Taylor sum: successive ratios starting after the linear term <= t/2.
    t = (F(7,20)+F(1,2**70))/3
    assert 1+t/(1-t/2) < F(9,8)
    return dict(rows=len(rows),layers_sha256=receipt["layers_sha256"],strict_tail=True)


if __name__ == "__main__":
    print(json.dumps(audit(),indent=2))
